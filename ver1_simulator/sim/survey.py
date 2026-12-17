"""Bước 2: persona điền form khảo sát -> CSV cùng định dạng file Google Form xuất ra."""
import datetime as dt
import json
import random

from . import personas as P
from .util import append_jsonl, match_option, read_jsonl, write_csv


def form_text(form):
    lines = []
    for q in form["cau_hoi"]:
        t, qid = q["loai"], q["id"]
        if t == "scale":
            lines.append(f'[{qid}] (thang {q["min"]}-{q["max"]}; {q["min"]}={q["nhan_min"]}, '
                         f'{q["max"]}={q["nhan_max"]}) {q["tieu_de"]}')
        elif t in ("single", "multi"):
            kind = "chọn ĐÚNG 1" if t == "single" else "chọn 1 hoặc nhiều, trả về mảng"
            opts = " | ".join(q["lua_chon"])
            lines.append(f'[{qid}] ({kind}) {q["tieu_de"]}\n      Lựa chọn: {opts}')
        else:
            lines.append(f'[{qid}] (trả lời tự do) {q["tieu_de"]}')
    return "\n".join(lines)


def clean_answers(form, raw):
    """Kiểm tra & chuẩn hoá đáp án; raise ValueError nếu sai quá nhiều."""
    if isinstance(raw, dict) and isinstance(raw.get("answers"), dict):
        raw = raw["answers"]
    if not isinstance(raw, dict):
        raise ValueError("không phải object")
    out, bad = {}, []
    for q in form["cau_hoi"]:
        v = raw.get(q["id"])
        t = q["loai"]
        if t == "scale":
            try:
                x = int(round(float(str(v).split()[0])))
                out[q["id"]] = min(q["max"], max(q["min"], x))
            except Exception:
                out[q["id"]] = None
                bad.append(q["id"])
        elif t == "single":
            m = match_option(v[0] if isinstance(v, list) and v else v, q["lua_chon"])
            out[q["id"]] = m
            if m is None:
                bad.append(q["id"])
        elif t == "multi":
            vals = v if isinstance(v, list) else [s for s in str(v or "").replace(";", ",").split(",")]
            ms = []
            for x in vals:
                m = match_option(x, q["lua_chon"])
                if m and m not in ms:
                    ms.append(m)
            out[q["id"]] = ms
            if not ms:
                bad.append(q["id"])
        else:
            out[q["id"]] = "" if v is None else str(v).strip()
    if len(bad) > max(1, len(form["cau_hoi"]) // 4):
        raise ValueError(f"quá nhiều câu sai định dạng: {bad}")
    return out


def _mock(form, seed):
    rng = random.Random(seed)

    def f():
        ans = {}
        for q in form["cau_hoi"]:
            if q["loai"] == "scale":
                ans[q["id"]] = rng.randint(q["min"], q["max"])
            elif q["loai"] == "single":
                ans[q["id"]] = rng.choice(q["lua_chon"])
            elif q["loai"] == "multi":
                ans[q["id"]] = rng.sample(q["lua_chon"], rng.randint(1, min(3, len(q["lua_chon"]))))
            else:
                ans[q["id"]] = rng.choice(["[mock] Bạn cùng nhóm biến mất 2 tuần trước deadline.",
                                           "[mock] ko nhớ", "[mock] Muốn biết ai làm gì mà không phải hỏi."])
        return json.dumps({"answers": ans}, ensure_ascii=False)
    return f


def run(cfg, form, client, P_, n=None, log=print):
    personas = P.load(P_)
    if not personas:
        raise SystemExit("❌ Chưa có persona. Chạy: chay.bat personas")
    n = min(n or cfg["so_luong"]["khao_sat"], len(personas))
    path = P_.survey_jsonl
    done = {r["id"]: r for r in read_jsonl(path)}
    todo = [p for p in personas[:n] if p["id"] not in done]
    log(f"📝 Khảo sát: đã có {len(done)}, cần điền thêm {len(todo)}")
    try:
        _loop(cfg, form, client, todo, done, path, n, log)
    finally:
        export_csv(form, [done[p["id"]] for p in personas if p["id"] in done], P_.survey_csv)
    return done


def _loop(cfg, form, client, todo, done, path, n, log):
    ftxt = form_text(form)
    for i, p in enumerate(todo):
        user = (f"Bạn vừa thấy link khảo sát trong group lớp: \"{form['ten_form']}\".\n"
                f"Hãy tự điền như chính bạn sẽ điền thật.\n\n{ftxt}\n\n"
                "Với câu lựa chọn, chép NGUYÊN VĂN lựa chọn. Câu tự do: viết đúng giọng của bạn "
                "(có thể rất ngắn hoặc để trống nếu lười).\n"
                'Chỉ trả về JSON: {"answers": {"q1": ..., "q2": ...}}')
        ans, model = client.ask_json(
            [{"role": "system", "content": P.roleplay_system(cfg, p)}, {"role": "user", "content": user}],
            validate=lambda o: clean_answers(form, o), mock=_mock(form, int(p["id"][-3:])))
        rec = {"id": p["id"], "answers": ans, "model": model,
               "thoi_gian": dt.datetime.now().isoformat(timespec="seconds")}
        append_jsonl(path, rec)
        done[p["id"]] = rec
        log(f"   ✓ {p['id']} {p['ten']} ({model})  [{len(done)}/{n}]")


def export_csv(form, rows, path):
    header = ["Mã"] + [q["tieu_de"] for q in form["cau_hoi"]]
    data = []
    for r in rows:
        line = [r["id"]]
        for q in form["cau_hoi"]:
            v = r["answers"].get(q["id"])
            line.append(", ".join(v) if isinstance(v, list) else ("" if v is None else v))
        data.append(line)
    write_csv(path, header, data)
