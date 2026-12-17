"""Bước 5: persona đọc concept.md và phản hồi theo Feedback Capture Grid (slide Buổi 5):
Thích / Cần cải thiện / Câu hỏi / Ý tưởng mới + mức độ muốn dùng.
Dùng để "test nháp" trước khi mang prototype đi test người thật."""
import json
import random
import statistics as st

from . import personas as P
from .util import append_jsonl, md_table, read_jsonl, write_csv

KEYS = ["thich", "can_cai_thien", "cau_hoi", "y_tuong_moi", "ly_do"]


def _validate(o):
    if not isinstance(o, dict):
        raise ValueError("không phải object")
    try:
        score = int(round(float(o.get("muc_do_muon_dung"))))
    except Exception:
        raise ValueError("thiếu muc_do_muon_dung")
    clean = {k: (o.get(k) if isinstance(o.get(k), list) else [str(o.get(k) or "")]) for k in KEYS[:4]}
    clean = {k: [str(x).strip() for x in v if str(x).strip()] for k, v in clean.items()}
    clean["muc_do_muon_dung"] = min(5, max(1, score))
    clean["ly_do"] = str(o.get("ly_do", "")).strip()
    return clean


def _mock(seed):
    rng = random.Random(seed)

    def f():
        return json.dumps({
            "thich": ["[mock] Không bêu tên trong group"], "can_cai_thien": ["[mock] Sợ AI đọc tin nhắn"],
            "cau_hoi": ["[mock] Giảng viên có xem được không?"], "y_tuong_moi": ["[mock] Thêm nút xin gia hạn"],
            "muc_do_muon_dung": rng.randint(1, 5), "ly_do": "[mock] Tùy nhóm có chịu dùng không."},
            ensure_ascii=False)
    return f


def run(cfg, concept_text, client, P_, n=None, log=print):
    personas = P.load(P_)
    if not personas:
        raise SystemExit("❌ Chưa có persona. Chạy: chay.bat personas")
    n = min(n or cfg["so_luong"]["danh_gia_concept"], len(personas))
    chosen = personas[1::max(1, len(personas) // n)][:n] or personas[:n]
    path = P_.concept_jsonl
    done = {r["id"]: r for r in read_jsonl(path)}
    todo = [p for p in chosen if p["id"] not in done]
    log(f"🧪 Đánh giá concept: đã có {len(done)}, cần thêm {len(todo)}")
    try:
        _loop(cfg, concept_text, client, todo, done, path, log)
    finally:
        report(list(done.values()), P_)
    return done


def _loop(cfg, concept_text, client, todo, done, path, log):
    for p in todo:
        user = (
            "Một nhóm sinh viên đưa bạn xem ý tưởng sản phẩm dưới đây và xin góp ý thật lòng.\n\n"
            f"{concept_text}\n\n"
            "Phản hồi đúng như bạn nghĩ (được phép chê, nghi ngờ, thờ ơ). Mỗi mục 1-3 ý ngắn.\n"
            'Chỉ trả về JSON: {"thich": [...], "can_cai_thien": [...], "cau_hoi": [...], '
            '"y_tuong_moi": [...], "muc_do_muon_dung": 1-5, "ly_do": "..."}')
        fb, model = client.ask_json(
            [{"role": "system", "content": P.roleplay_system(cfg, p)}, {"role": "user", "content": user}],
            validate=_validate, mock=_mock(int(p["id"][-3:])))
        rec = {"id": p["id"], "ten": p["ten"], "vai_tro": p.get("vai_tro_nhom", ""), "model": model,
               **fb}
        append_jsonl(path, rec)
        done[p["id"]] = rec
        log(f"   ✓ {p['id']} muốn dùng {fb['muc_do_muon_dung']}/5 ({model})")


def report(rows, P_):
    if not rows:
        return
    scores = [r["muc_do_muon_dung"] for r in rows]
    write_csv(P_.concept_csv,
              ["Mã", "Tên", "Vai trò", "Muốn dùng (1-5)", "Thích", "Cần cải thiện", "Câu hỏi", "Ý tưởng mới",
               "Lý do"],
              [[r["id"], r["ten"], r["vai_tro"], r["muc_do_muon_dung"], " • ".join(r["thich"]),
                " • ".join(r["can_cai_thien"]), " • ".join(r["cau_hoi"]), " • ".join(r["y_tuong_moi"]),
                r["ly_do"]] for r in rows])
    grid = {k: [x for r in rows for x in r[k]] for k in KEYS[:4]}
    md = ["# Góp ý concept – Feedback Capture Grid", "",
          f"- Số persona: **{len(rows)}**",
          f"- Mức độ muốn dùng trung bình: **{st.mean(scores):.2f}/5** "
          f"(≥4 điểm: {sum(s >= 4 for s in scores)}/{len(rows)})", "",
          "| ➕ Thích | Δ Cần cải thiện |", "|---|---|",
          f"| {'<br>'.join('• ' + x for x in grid['thich'])} | {'<br>'.join('• ' + x for x in grid['can_cai_thien'])} |",
          "", "| ❓ Câu hỏi | 💡 Ý tưởng mới |", "|---|---|",
          f"| {'<br>'.join('• ' + x for x in grid['cau_hoi'])} | {'<br>'.join('• ' + x for x in grid['y_tuong_moi'])} |",
          "", "## Theo từng người", "",
          md_table(["Mã", "Vai trò", "Điểm", "Lý do"],
                   [[r["id"], r["vai_tro"], r["muc_do_muon_dung"], r["ly_do"]] for r in rows])]
    P_.concept_md.write_text("\n".join(md), encoding="utf-8")
