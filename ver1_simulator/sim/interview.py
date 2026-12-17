"""Bước 1b: phỏng vấn sâu theo kịch bản interview_guide.yaml (6 phần, slide Buổi 2)."""
import json

from . import personas as P
from .util import append_jsonl, read_jsonl


def guide_text(guide):
    out = []
    for sec in guide["phan"]:
        out.append(sec["ten"])
        out += [f"  - {q}" for q in sec["cau_hoi"]]
    return "\n".join(out)


def _validate(obj):
    turns = obj.get("hoi_thoai") if isinstance(obj, dict) else obj
    if not isinstance(turns, list) or len(turns) < 6:
        raise ValueError("hội thoại quá ngắn")
    clean = []
    for t in turns:
        if isinstance(t, dict) and t.get("noi"):
            who = "PV" if str(t.get("ai", "")).upper().startswith("P") else "SV"
            clean.append({"ai": who, "noi": str(t["noi"]).strip()})
    if sum(1 for t in clean if t["ai"] == "SV") < 4:
        raise ValueError("ít lượt trả lời")
    return clean


def _mock(guide):
    def f():
        turns = []
        for sec in guide["phan"]:
            for q in sec["cau_hoi"]:
                turns += [{"ai": "PV", "noi": q}, {"ai": "SV", "noi": "[mock] Thì... cũng tùy nhóm á."},
                          {"ai": "PV", "noi": "[mock] Vì sao bạn nghĩ vậy?"},
                          {"ai": "SV", "noi": "[mock] Tại vì nói ra sợ mất lòng."}]
        return json.dumps({"hoi_thoai": turns}, ensure_ascii=False)
    return f


def chosen_personas(personas, n):
    step = max(1, len(personas) // max(1, n))
    return personas[::step][:n]


def run(cfg, guide, client, P_, n=None, log=print):
    personas = P.load(P_)
    if not personas:
        raise SystemExit("❌ Chưa có persona. Chạy: chay.bat personas")
    n = min(n or cfg["so_luong"]["phong_van"], len(personas))
    chosen = chosen_personas(personas, n)
    P_.interviews_dir.mkdir(parents=True, exist_ok=True)
    done = {r["id"]: r for r in read_jsonl(P_.interviews_jsonl)}
    todo = [p for p in chosen if p["id"] not in done]
    log(f"🎙️ Phỏng vấn: đã có {len(done)}, cần thêm {len(todo)}")
    gtxt = guide_text(guide)
    for p in todo:
        user = (
            f"Đây là buổi phỏng vấn sâu khoảng 20 phút về: {cfg['de_tai']}.\n"
            f"Mục tiêu người phỏng vấn: {guide['muc_tieu']}\n\nKịch bản:\n{gtxt}\n\n"
            "Hãy viết LẠI TOÀN BỘ cuộc trò chuyện: 'PV' là người phỏng vấn (sinh viên UIT, thân thiện, "
            "hỏi theo kịch bản và hỏi thêm 'tại sao/kể thêm' khi câu trả lời còn chung chung); "
            "'SV' là BẠN (nói đúng giọng, có ví dụ cụ thể, có chỗ ngập ngừng hoặc tự mâu thuẫn).\n"
            'Chỉ trả về JSON: {"hoi_thoai": [{"ai": "PV", "noi": "..."}, {"ai": "SV", "noi": "..."}]}'
        )
        turns, model = client.ask_json(
            [{"role": "system", "content": P.roleplay_system(cfg, p)}, {"role": "user", "content": user}],
            validate=_validate, mock=_mock(guide), max_tokens=4000)
        rec = {"id": p["id"], "ten": p["ten"], "model": model, "hoi_thoai": turns}
        append_jsonl(P_.interviews_jsonl, rec)
        done[p["id"]] = rec
        log(f"   ✓ {p['id']} {p['ten']} - {len(turns)} lượt ({model})")
    pmap = {p["id"]: p for p in personas}
    for r in done.values():
        write_md(P_.interviews_dir / f"{r['id']}.md", pmap.get(r["id"], {"ten": r.get("ten", "")}), r)
    return done


def write_md(path, p, rec):
    lines = [f"# Biên bản phỏng vấn {rec['id']}", "",
             f"- Người tham gia: {rec['id']} ({p.get('gioi_tinh', '')}, {p.get('nam_hoc', '')}, ngành {p.get('nganh', '')})",
             f"- Vai trò thường gặp trong nhóm: {p.get('vai_tro_nhom', '')}",
             "- Hình thức: phỏng vấn sâu ~20 phút, theo kịch bản 6 phần", ""]
    for t in rec["hoi_thoai"]:
        lines.append(f"**{t['ai']}:** {t['noi']}" if t["ai"] == "PV" else f"> **SV:** {t['noi']}")
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def load(P_):
    return read_jsonl(P_.interviews_jsonl)
