"""Tiện ích chung: đọc/ghi file, bốc ngẫu nhiên theo trọng số, chuẩn hoá chuỗi."""
import csv
import json
import re
import unicodedata
from pathlib import Path

import yaml


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def read_jsonl(path):
    path = Path(path)
    if not path.exists():
        return []
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    return rows


def append_jsonl(path, obj):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


def write_csv(path, header, rows):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    # utf-8-sig để Excel trên Windows mở không lỗi font tiếng Việt
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def weighted_choice(rng, dist):
    keys = list(dist.keys())
    weights = [float(dist[k]) for k in keys]
    return rng.choices(keys, weights=weights, k=1)[0]


def norm(s):
    """Chuẩn hoá để so khớp: bỏ dấu, thường, gọn khoảng trắng."""
    s = unicodedata.normalize("NFD", str(s or ""))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("đ", "d").replace("Đ", "D").lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return s.strip()


def match_option(value, options):
    """Khớp câu trả lời của LLM với 1 lựa chọn trong form. Trả về lựa chọn gốc hoặc None."""
    if value is None:
        return None
    v = str(value).strip()
    # Cho phép trả lời bằng chữ cái A/B/C...
    if len(v) <= 2 and v[:1].isalpha():
        idx = ord(v[0].upper()) - ord("A")
        if 0 <= idx < len(options) and (len(v) == 1 or v[1] in ").:"):
            return options[idx]
    nv = norm(v)
    for o in options:
        if norm(o) == nv:
            return o
    for o in options:
        no = norm(o)
        if no and (nv.startswith(no) or (no.startswith(nv) and len(nv) >= 3)):
            return o
    for o in options:
        no = norm(o)
        if no and (no in nv or (len(nv) >= 4 and nv in no)):
            return o
    return None


def md_table(header, rows):
    out = ["| " + " | ".join(str(h) for h in header) + " |",
           "|" + "|".join("---" for _ in header) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c).replace("|", "/").replace("\n", " ") for c in r) + " |")
    return "\n".join(out)


def require(**spec):
    """Tạo hàm validate: require(pov=str, hmw=list) -> mỗi khoá phải có, đúng kiểu, không rỗng.
    Chặn trường hợp model trả về một mẩu JSON lạc đề (vd chỉ 1 object con)."""
    def f(o):
        if not isinstance(o, dict):
            raise ValueError("không phải object")
        miss = [k for k, t in spec.items() if not isinstance(o.get(k), t) or not o.get(k)]
        if miss:
            raise ValueError(f"thiếu {miss}")
        return o
    return f


def has_keys(path, *keys):
    """File JSON kết quả có đủ khoá chưa (để tự chạy lại nếu lần trước bị hỏng)."""
    import json as _j
    try:
        o = _j.loads(Path(path).read_text(encoding="utf-8"))
        return all(o.get(k) for k in keys)
    except Exception:
        return False
