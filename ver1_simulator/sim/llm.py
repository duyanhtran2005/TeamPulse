"""Client LLM dùng API tương thích OpenAI (GroqCloud hoặc OpenRouter)."""
import datetime as dt
import json
import os
import re
import time
from pathlib import Path

import requests


class HetQuota(Exception):
    """Hết lượt free trong ngày -> dừng êm, mai chạy tiếp (kết quả cũ được giữ)."""


def load_env(root):
    p = Path(root) / ".env"
    if not p.exists():
        return
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def _close_truncated(chunk):
    """JSON bị cắt giữa chừng (hết max_tokens): bỏ phần dở dang cuối, đóng các ngoặc còn mở."""
    stack, in_str, esc, last_ok = [], False, False, 0
    for i, ch in enumerate(chunk):
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch in "{[":
            stack.append("}" if ch == "{" else "]")
        elif ch in "}]":
            if stack:
                stack.pop()
            last_ok = i + 1
        elif ch == ",":
            last_ok = i
    if not stack:
        return chunk
    cut = chunk[:last_ok].rstrip().rstrip(",")
    # tính lại ngoặc còn mở sau khi cắt
    stack, in_str, esc = [], False, False
    for ch in cut:
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch in "{[":
            stack.append("}" if ch == "{" else "]")
        elif ch in "}]" and stack:
            stack.pop()
    return cut + "".join(reversed(stack))


def _loads(t):
    t = t.replace("\u201c", '"').replace("\u201d", '"') if t.count('"') < 2 else t
    for cand in (t, re.sub(r",\s*([}\]])", r"\1", t)):
        try:
            return json.loads(cand, strict=False)
        except json.JSONDecodeError:
            continue
    return None


def json_candidates(text):
    """Mọi object/array JSON hoàn chỉnh trong câu trả lời, ưu tiên cái nằm SAU CÙNG và lớn nhất
    (model 'suy nghĩ' thường viết nháp nhiều lần, bản cuối là bản đúng)."""
    if not text:
        return []
    out = []
    first = extract_json(text)
    if first is not None:
        out.append(first)
    t = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    dec = json.JSONDecoder(strict=False)
    found = []
    for m in re.finditer(r'[\[{]\s*"', t):
        try:
            obj, end = dec.raw_decode(t, m.start())
        except json.JSONDecodeError:
            continue
        if isinstance(obj, (dict, list)) and obj:
            found.append((end, end - m.start(), obj))
    found.sort(key=lambda x: (-x[0], -x[1]))
    for _, _, obj in found[:25]:
        if obj not in out:
            out.append(obj)
    return out


def extract_json(text):
    """Bóc object/array JSON đầu tiên hợp lệ trong câu trả lời (bỏ <think>, ```json ..., sửa JSON bị cắt)."""
    if not text:
        return None
    t = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    t = re.sub(r"^.*?</think>", "", t, flags=re.S) if "</think>" in t else t
    cands = [m.group(1) for m in re.finditer(r"```(?:json|JSON)?\s*(.*?)```", t, re.S)]
    if "```" in t and not cands:                      # mở ``` mà không đóng (bị cắt)
        cands.append(t.split("```", 1)[1].lstrip("json").lstrip("JSON"))
    cands.append(t)
    for c in cands:
        c = c.strip()
        starts = [i for i in (c.find("{"), c.find("[")) if i != -1]
        if not starts:
            continue
        s0 = min(starts)
        closer = "}" if c[s0] == "{" else "]"
        e = c.rfind(closer)
        if e > s0:
            obj = _loads(c[s0:e + 1])
            if obj is not None:
                return obj
        obj = _loads(_close_truncated(c[s0:]))
        if obj is not None:
            return obj
    return None


class LLMClient:
    def __init__(self, cfg, out_dir, mock=False, log=print):
        self.mock = mock
        self.out = Path(out_dir)
        self.out.mkdir(parents=True, exist_ok=True)
        self.log = log
        requested = os.environ.get("LLM_PROVIDER", "auto").strip().lower()
        use_groq = requested == "groq" or (requested == "auto" and bool(os.environ.get("GROQ_API_KEY", "").strip()))
        self.provider = "groq" if use_groq else "openrouter"
        self.cfg = cfg.get(self.provider, cfg["openrouter"])
        default_base = "https://api.groq.com/openai/v1" if use_groq else "https://openrouter.ai/api/v1"
        self.base = self.cfg.get("base_url", default_base).rstrip("/")
        self.min_interval = 60.0 / max(1, int(self.cfg.get("rpm", 18)))
        self.limit_day = int(self.cfg.get("gioi_han_ngay", 50))
        self._last = 0.0
        self._rr = 0
        self.last_model = None
        suffix = "_groq" if use_groq else ""
        self.usage_file = self.out / f".usage{suffix}.json"
        self.dead_file = self.out / f".dead_models{suffix}.json"
        self.dead = self._load_dead()
        self.plain = set()            # model không nhận response_format/reasoning
        self.skip = set()             # model tạm bỏ trong lần chạy này (hay trả sai định dạng)
        self.fails = {}
        self.last_finish = None
        self.err_dir = self.out / "_loi_llm"
        key_name = "GROQ_API_KEY" if use_groq else "OPENROUTER_API_KEY"
        self.key = os.environ.get(key_name, "").strip()
        if mock:
            self.models = ["mock/model-a", "mock/model-b"]
            return
        if not self.key or "xxxx" in self.key:
            raise SystemExit(f"❌ Thiếu {key_name}. Tạo file .env (xem .env.example) "
                             "hoặc chạy với --mock để thử không cần key.")
        self.models = self.pick_models()
        self.log(f"🤖 Provider {self.provider}: {', '.join(self.models)}")

    # ---------------- model discovery ----------------
    def list_free_models(self, use_cache=True):
        cache = self.out / f".models_cache_{self.provider}.json"
        if use_cache and cache.exists() and time.time() - cache.stat().st_mtime < 6 * 3600:
            return json.loads(cache.read_text(encoding="utf-8"))
        headers = {"Authorization": f"Bearer {self.key}"} if self.provider == "groq" else {}
        r = requests.get(self.base + "/models", headers=headers, timeout=30)
        r.raise_for_status()
        free = []
        for m in r.json().get("data", []):
            mid = m.get("id", "")
            if self.provider == "groq":
                free.append({"id": mid, "context": m.get("context_window") or 0,
                             "name": m.get("name", mid)})
                continue
            p = m.get("pricing") or {}
            is_free = mid.endswith(":free") or (str(p.get("prompt")) in ("0", "0.0")
                                                and str(p.get("completion")) in ("0", "0.0"))
            arch = m.get("architecture") or {}
            outs = arch.get("output_modalities") or ["text"]
            if is_free and "text" in outs:
                free.append({"id": mid, "context": m.get("context_length") or 0,
                             "name": m.get("name", mid)})
        cache.write_text(json.dumps(free, ensure_ascii=False, indent=1), encoding="utf-8")
        return free

    def pick_models(self):
        env_name = "GROQ_MODELS" if self.provider == "groq" else "MODELS"
        env_models = [m for m in re.split(r"[,;\s]+", os.environ.get(env_name, "")) if m]
        if env_models:
            alive = [m for m in env_models if m not in self.dead]
            if not alive:
                raise SystemExit(f"❌ Mọi model trong {env_name} (.env) đều lỗi hôm nay. "
                                 "Chạy `chay.bat models` để xem lại.")
            return alive
        prefer = list(self.cfg.get("model_uu_tien") or [])
        n = int(self.cfg.get("so_model_xoay_vong", 4))
        if self.provider == "groq":
            return [m for m in prefer if m not in self.dead][:n]
        if not self.cfg.get("tu_dong_tim_model_free", True):
            return prefer[:n] or prefer
        try:
            free = self.list_free_models()
        except Exception as e:  # mạng lỗi -> dùng danh sách tay
            self.log(f"⚠️ Không lấy được danh sách model ({e}); dùng model_uu_tien.")
            return prefer[:n]
        ban = [b.lower() for b in self.cfg.get("loai_tru") or []]
        ok_ids = [m["id"] for m in sorted(free, key=lambda m: -m["context"])
                  if not any(b in m["id"].lower() for b in ban) and m["id"] not in self.dead]
        chosen = [m for m in prefer if m in ok_ids]
        chosen += [m for m in ok_ids if m not in chosen]
        if not chosen:
            raise SystemExit("❌ Không tìm thấy model free nào. Chạy `python run.py models` để kiểm tra.")
        return chosen[:n]

    def _load_dead(self):
        try:
            d = json.loads(self.dead_file.read_text(encoding="utf-8"))
            return set(d.get(dt.date.today().isoformat(), []))
        except Exception:
            return set()

    def _mark_dead(self, model):
        self.dead.add(model)
        if not self.mock:
            self.dead_file.write_text(json.dumps({dt.date.today().isoformat(): sorted(self.dead)}),
                                      encoding="utf-8")

    # ---------------- quota ----------------
    def _usage(self):
        try:
            return json.loads(self.usage_file.read_text(encoding="utf-8"))
        except Exception:
            return {}

    def used_today(self):
        return self._usage().get(dt.date.today().isoformat(), 0)

    def _count(self):
        u = self._usage()
        k = dt.date.today().isoformat()
        u[k] = u.get(k, 0) + 1
        self.usage_file.write_text(json.dumps(u), encoding="utf-8")

    def _throttle(self):
        wait = self.min_interval - (time.time() - self._last)
        if wait > 0:
            time.sleep(wait)
        self._last = time.time()

    # ---------------- chat ----------------
    def chat(self, messages, temperature=None, max_tokens=None, mock=None, json_mode=False):
        """Gửi chat; tự đổi model khi lỗi. Trả về text. mock: hàm trả text khi --mock."""
        if self.mock:
            self.last_model = self.models[self._rr % len(self.models)]
            self._rr += 1
            self.last_finish = "stop"
            return mock() if callable(mock) else (mock or "")
        temp = self.cfg.get("temperature", 0.9) if temperature is None else temperature
        mtok = max_tokens or int(self.cfg.get("max_tokens", 4000))
        effort = self.cfg.get("reasoning_effort", "low")
        alive = [m for m in self.models if m not in self.dead and m not in self.skip]
        if not alive and self.skip:
            self.skip.clear()
            alive = [m for m in self.models if m not in self.dead]
        if not alive:
            raise RuntimeError("Tất cả model đều lỗi/không còn. Chạy `chay.bat kiemtra` rồi sửa MODELS trong .env")
        order = alive[self._rr % len(alive):] + alive[:self._rr % len(alive)]
        self._rr += 1
        errors = []
        attempt = 0
        while attempt < len(order) * 2:
            model = order[attempt % len(order)]
            attempt += 1
            if model in self.dead:
                continue
            if self.used_today() >= self.limit_day:
                raise HetQuota(f"Đã dùng {self.used_today()}/{self.limit_day} request hôm nay.")
            self._throttle()
            self._count()
            body = {"model": model, "messages": messages, "temperature": temp}
            body["max_completion_tokens" if self.provider == "groq" else "max_tokens"] = mtok
            extras = model not in self.plain
            if extras:
                if json_mode and self.cfg.get("json_mode", True):
                    body["response_format"] = {"type": "json_object"}
                if effort:
                    if self.provider == "groq":
                        body["reasoning_effort"] = effort
                        body["reasoning_format"] = "hidden"
                    else:
                        body["reasoning"] = {"effort": effort, "exclude": True}
            t0 = time.time()
            try:
                headers = {"Authorization": f"Bearer {self.key}"}
                if self.provider == "openrouter":
                    headers.update({"HTTP-Referer": "https://github.com/tdtk-gia-lap-sv",
                                    "X-Title": "TDTK Gia lap SV"})
                r = requests.post(
                    self.base + "/chat/completions",
                    headers=headers,
                    json=body, timeout=240)
            except requests.RequestException as e:
                errors.append(f"{model}: {e}")
                self.log(f"   ⚠️ {model}: lỗi mạng/timeout → thử model khác")
                time.sleep(3)
                continue
            txt = r.text[:300]
            if r.status_code == 429:
                if "per-day" in txt or "per day" in txt:
                    raise HetQuota(f"{self.provider} báo hết quota trong ngày: " + txt)
                errors.append(f"{model}: 429")
                self.log(f"   ⏳ {model}: đang quá tải (429) → chờ rồi thử model khác")
                time.sleep(min(60, 8 * attempt))
                continue
            if r.status_code == 401:
                raise SystemExit("❌ API key sai (401). Kiểm tra file .env")
            if r.status_code == 402:
                raise SystemExit("❌ 402: tài khoản cần credit cho model này. Bỏ model khỏi MODELS.")
            if r.status_code in (400, 404, 422):
                if r.status_code != 404 and extras and ("response_format" in body or "reasoning" in body
                                                        or "reasoning_effort" in body):
                    self.plain.add(model)          # thử lại đúng model đó, bỏ tham số phụ
                    attempt -= 1
                    continue
                errors.append(f"{model}: {r.status_code} {txt}")
                self.log(f"   ❌ {model}: {r.status_code} → bỏ model này hôm nay")
                self._mark_dead(model)
                continue
            if r.status_code >= 500:
                errors.append(f"{model}: {r.status_code}")
                self.log(f"   ⚠️ {model}: lỗi máy chủ {r.status_code} → thử model khác")
                time.sleep(5)
                continue
            try:
                data = r.json()
                if "error" in data:
                    errors.append(f"{model}: {data['error']}")
                    self.log(f"   ⚠️ {model}: {str(data['error'])[:120]}")
                    continue
                ch = data["choices"][0]
                msg = ch.get("message") or {}
                text = msg.get("content") or ""
                if isinstance(text, list):
                    text = "".join(x.get("text", "") for x in text if isinstance(x, dict))
                self.last_finish = ch.get("finish_reason") or ch.get("native_finish_reason")
            except Exception as e:
                errors.append(f"{model}: parse {e}")
                continue
            if not text.strip():
                errors.append(f"{model}: rỗng (finish={self.last_finish})")
                self.log(f"   ⚠️ {model}: trả về rỗng (finish={self.last_finish}) → thử model khác")
                continue
            self.last_model = model
            self.last_secs = time.time() - t0
            return text
        raise RuntimeError("Không model nào trả lời được:\n  " + "\n  ".join(errors[-6:]))

    def _save_bad(self, text, reason):
        self.err_dir.mkdir(parents=True, exist_ok=True)
        f = self.err_dir / f"{time.strftime('%H%M%S')}{int(time.time() * 1000) % 1000:03d}_{(self.last_model or 'x').replace('/', '_').replace(':', '_')}.txt"
        f.write_text(f"# {reason} | finish={self.last_finish}\n\n{text}", encoding="utf-8")
        return f

    def ask_json(self, messages, validate=None, mock=None, retries=3, max_tokens=None, **kw):
        """Gọi chat và bóc JSON; validate(obj) trả obj đã làm sạch hoặc raise ValueError.
        Thất bại thì đổi sang model khác (xoay vòng) và tăng max_tokens nếu bị cắt."""
        last_err = None
        mtok = max_tokens or int(self.cfg.get("max_tokens", 4000))
        for _ in range(retries + 1):
            text = self.chat(messages, mock=mock, max_tokens=mtok, json_mode=True, **kw)
            cands = json_candidates(text)
            last_err = "không bóc được JSON" if not cands else None
            for obj in cands:
                try:
                    res = validate(obj) if validate else obj
                    self.fails.pop(self.last_model, None)
                    return res, self.last_model
                except ValueError as e:
                    last_err = last_err or f"JSON thiếu/sai trường: {e}"
            if not self.mock:
                f = self._save_bad(text, last_err)
                cut = self.last_finish == "length"
                m = self.last_model
                self.fails[m] = self.fails.get(m, 0) + 1
                self.log(f"   ⚠️ {m}: {last_err}{' (bị cắt do hết max_tokens)' if cut else ''}"
                         f" → thử model khác. Xem: {f.name}")
                if self.fails[m] >= 2 and len(self.models) > 1:
                    self.skip.add(m)
                    env_name = "GROQ_MODELS" if self.provider == "groq" else "MODELS"
                    self.log(f"   🚫 Tạm bỏ {m} trong lần chạy này (trả sai định dạng 2 lần). "
                             f"Nên xoá nó khỏi {env_name} trong .env")
                if cut:
                    mtok = min(16000, int(mtok * 1.7))
        raise RuntimeError(f"JSON không hợp lệ sau {retries + 1} lần: {last_err}. "
                           f"Xem câu trả lời gốc trong output/_loi_llm/, rồi chạy `chay.bat kiemtra` để chọn model hợp hơn.")

    # ---------------- kiểm tra model ----------------
    def probe(self):
        """Gửi 1 yêu cầu JSON nhỏ (tiếng Việt) tới từng model, báo model nào dùng được."""
        msgs = [{"role": "system", "content": "Chỉ trả về JSON hợp lệ."},
                {"role": "user", "content": 'Nhập vai một sinh viên năm 3 ngành CNTT. Trả về JSON: '
                                            '{"ten": "...", "cam_nghi_lam_nhom": "2 câu tiếng Việt", "diem": số 1-5}'}]
        res = []
        for m in list(self.models):
            saved = self.models
            self.models = [m]
            try:
                t0 = time.time()
                obj, _ = self.ask_json(msgs, retries=0, max_tokens=800,
                                       validate=lambda o: o if isinstance(o, dict) and o.get("cam_nghi_lam_nhom") else
                                       (_ for _ in ()).throw(ValueError("thiếu trường")))
                res.append((m, "✅ OK", f"{time.time() - t0:.0f}s", " ".join(str(obj.get("cam_nghi_lam_nhom")).split())[:70]))
            except HetQuota:
                raise
            except (RuntimeError, SystemExit) as e:
                res.append((m, "❌ LỖI", "", " ".join(str(e).split())[:90]))
            finally:
                self.models = saved
        return res


# Tên cũ để các script bên ngoài chưa cần đổi ngay.
OpenRouter = LLMClient
