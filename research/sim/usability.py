"""Bước 5: THỬ NGHIỆM prototype (usability test) - mỗi người làm 3 nhiệm vụ, nói to suy nghĩ,
chấm SUS 10 câu, góp ý theo Feedback Capture Grid. Chạy 2 vòng V1 → V2 để thể hiện tính lặp."""
import json
import random
import re
import statistics as st

from . import personas as P
from .util import append_jsonl, md_table, read_jsonl, require, write_csv

SUS = [
    "Tôi nghĩ tôi sẽ muốn dùng sản phẩm này thường xuyên.",
    "Tôi thấy sản phẩm phức tạp không cần thiết.",
    "Tôi thấy sản phẩm dễ sử dụng.",
    "Tôi nghĩ tôi cần người kỹ thuật hỗ trợ mới dùng được.",
    "Các chức năng được kết hợp với nhau hợp lý.",
    "Tôi thấy sản phẩm có quá nhiều chỗ không nhất quán.",
    "Tôi nghĩ hầu hết mọi người sẽ học dùng sản phẩm này rất nhanh.",
    "Tôi thấy sản phẩm rất rườm rà, khó thao tác.",
    "Tôi thấy tự tin khi dùng sản phẩm.",
    "Tôi phải học nhiều thứ trước khi dùng được sản phẩm.",
]
KQ = ["Hoàn thành", "Hoàn thành nhưng cần gợi ý", "Không hoàn thành"]
GRID = ["thich", "can_cai_thien", "cau_hoi", "y_tuong_moi"]
FOREIGN_SCRIPT_RE = re.compile(
    r"[\u0E00-\u0E7F\u1100-\u11FF\u3130-\u318F\uAC00-\uD7AF\u4E00-\u9FFF\u0400-\u04FF]+"
)


def _clean_text(value):
    return " ".join(FOREIGN_SCRIPT_RE.sub(" ", str(value or "")).split())


def sus_score(ans):
    s = 0
    for i, a in enumerate(ans):
        s += (a - 1) if i % 2 == 0 else (5 - a)
    return s * 2.5


def sus_grade(x):
    if x >= 80.3:
        return "A (xuất sắc)"
    if x >= 68:
        return "B-C (trên trung bình)"
    if x >= 51:
        return "D (dưới trung bình)"
    return "F (kém)"


def _prompt(plan, v):
    ver = plan["phien_ban"][v]
    screens = "\n".join(f"- {s}" for s in plan["man_hinh"])
    tasks = "\n".join(f"- {t['id']}: {t['ten']}" for t in plan["nhiem_vu"])
    sus = "\n".join(f"{i + 1}. {q}" for i, q in enumerate(SUS))
    return (
        f"Bạn được mời test thử prototype app '{plan['ten_san_pham']}' trên điện thoại, lần đầu tiên nhìn thấy nó.\n"
        f"Phiên bản: {ver['ten']}\n{ver['mo_ta']}\n\nCác màn hình:\n{screens}\n\n"
        f"Người điều phối giao lần lượt các nhiệm vụ (không giải thích cách làm):\n{tasks}\n\n"
        "Hãy hình dung thật cụ thể từng bước bạn bấm. Người thật hay bấm nhầm, tìm không ra nút nằm trong menu, "
        "hỏi lại, và thường KHÔNG chấm điểm tuyệt đối. Phản ứng đúng tính cách và thái độ công nghệ của bạn.\n\n"
        f"Sau đó chấm bộ SUS (1 = Rất không đồng ý ... 5 = Rất đồng ý):\n{sus}\n\n"
        "Trả về JSON:\n"
        '{"nhiem_vu": [{"id": "NV1", "ket_qua": "Hoàn thành"|"Hoàn thành nhưng cần gợi ý"|"Không hoàn thành", '
        '"thoi_gian_giay": số, "cho_vuong": "...", "noi_to": "câu nói to khi làm"}], '
        '"sus": [10 số 1-5], "thich": [...], "can_cai_thien": [...], "cau_hoi": [...], "y_tuong_moi": [...], '
        '"muc_do_muon_dung": 1-5, "nhan_xet": "1-2 câu"}')


def _validate(plan):
    ids = [t["id"] for t in plan["nhiem_vu"]]

    def f(o):
        if not isinstance(o, dict):
            raise ValueError("không phải object")
        tasks = {t.get("id"): t for t in o.get("nhiem_vu", []) if isinstance(t, dict)}
        if not set(ids).issubset(tasks):
            raise ValueError("thiếu nhiệm vụ")
        clean_t = []
        for i in ids:
            t = tasks[i]
            kq = next((k for k in KQ if str(t.get("ket_qua", "")).strip().lower().startswith(k.lower()[:12])), None)
            if not kq:
                kq = "Không hoàn thành" if "không" in str(t.get("ket_qua", "")).lower() else "Hoàn thành"
            try:
                sec = max(5, min(600, int(float(t.get("thoi_gian_giay", 60)))))
            except Exception:
                sec = 60
            clean_t.append({"id": i, "ket_qua": kq, "thoi_gian_giay": sec,
                            "cho_vuong": _clean_text(t.get("cho_vuong", "")), "noi_to": _clean_text(t.get("noi_to", ""))})
        try:
            sus = [min(5, max(1, int(round(float(x))))) for x in o.get("sus", [])]
        except Exception:
            raise ValueError("SUS sai")
        if len(sus) != 10:
            raise ValueError("SUS phải đủ 10 câu")
        grid = {k: [_clean_text(x) for x in (o.get(k) if isinstance(o.get(k), list) else [o.get(k)]) if x] for k in GRID}
        try:
            mm = min(5, max(1, int(round(float(o.get("muc_do_muon_dung", 3))))))
        except Exception:
            mm = 3
        return {"nhiem_vu": clean_t, "sus": sus, **grid, "muc_do_muon_dung": mm, "nhan_xet": _clean_text(o.get("nhan_xet", ""))}
    return f


def _mock(plan, v, seed):
    rng = random.Random(seed * 10 + v)

    def f():
        good = 0.55 if v == 1 else 0.8
        return json.dumps({
            "nhiem_vu": [{"id": t["id"], "ket_qua": rng.choices(KQ, [good, (1 - good) * 0.6, (1 - good) * 0.4])[0],
                          "thoi_gian_giay": rng.randint(25, 200 if v == 1 else 120), "cho_vuong": "[mock] tìm nút",
                          "noi_to": "[mock] Ủa bấm đâu ta?"} for t in plan["nhiem_vu"]],
            "sus": [rng.randint(2, 4) if i % 2 else rng.randint(3, 5 if v == 2 else 4) for i in range(10)],
            "thich": ["[mock] Không bêu tên"], "can_cai_thien": ["[mock] Menu khó tìm"], "cau_hoi": ["[mock] GV có xem không?"],
            "y_tuong_moi": ["[mock] Nhắc qua Zalo"], "muc_do_muon_dung": rng.randint(2, 5), "nhan_xet": "[mock] Ổn"},
            ensure_ascii=False)
    return f


SUM_SYS = "Bạn là UX researcher. Tổng hợp kết quả usability test trung thực, ngắn gọn, tiếng Việt. Chỉ trả về JSON."


def _validate_summary(n):
    def f(obj):
        obj = require(van_de_chinh=list, ket_luan=str)(obj)
        issues = obj["van_de_chinh"]
        if not 3 <= len(issues) <= 5 or any(not isinstance(x, dict) for x in issues):
            raise ValueError("van_de_chinh phải có 3-5 object")
        for issue in issues:
            missing = [k for k in ("van_de", "so_nguoi", "muc_do", "de_xuat") if issue.get(k) in (None, "")]
            if missing:
                raise ValueError(f"vấn đề thiếu {missing}")
            try:
                count = int(issue["so_nguoi"])
            except Exception:
                raise ValueError("so_nguoi phải là số")
            if not 1 <= count <= n:
                raise ValueError(f"so_nguoi phải trong 1..{n}")
            issue["so_nguoi"] = count
            for key in ("van_de", "muc_do", "de_xuat"):
                issue[key] = _clean_text(issue[key])
        obj["diem_tot"] = [_clean_text(x) for x in obj.get("diem_tot", []) if x]
        obj["ket_luan"] = _clean_text(obj["ket_luan"])
        feedback = obj.get("feedback_sach")
        if not isinstance(feedback, dict) or any(not isinstance(feedback.get(k), list) for k in GRID):
            raise ValueError("feedback_sach phải đủ 4 danh sách")
        obj["feedback_sach"] = {k: [_clean_text(x) for x in feedback[k] if x][:12] for k in GRID}
        quotes = obj.get("trich_dan_sach")
        if not isinstance(quotes, list) or any(not isinstance(x, dict) for x in quotes):
            raise ValueError("trich_dan_sach phải là danh sách object")
        obj["trich_dan_sach"] = [{"id": _clean_text(x.get("id")), "nhiem_vu": _clean_text(x.get("nhiem_vu")),
                                   "noi_to": _clean_text(x.get("noi_to"))} for x in quotes if x.get("noi_to")][:8]
        return obj
    return f


def _summary_prompt(rows, plan, v):
    lines = []
    for r in rows:
        for t in r["nhiem_vu"]:
            lines.append(f"[{r['id']} {t['id']} {t['ket_qua']}, {t['thoi_gian_giay']}s] vướng: {t['cho_vuong']} | nói: {t['noi_to']}")
        lines.append(f"[{r['id']}] cần cải thiện: {'; '.join(r['can_cai_thien'])} | nhận xét: {r['nhan_xet']}")
    return (f"Kết quả test {plan['phien_ban'][v]['ten']} của '{plan['ten_san_pham']}':\n" + "\n".join(lines) +
            '\n\nChỉ tổng hợp và sửa câu chữ sang tiếng Việt tự nhiên; không được đổi mã người, trạng thái, thời gian, SUS hay số liệu. '
            'Nếu lời nói mâu thuẫn trạng thái nhiệm vụ thì nêu thành hạn chế dữ liệu trong kết luận. '
            'Trả về JSON: {"van_de_chinh": [{"van_de", "so_nguoi", "muc_do": "Cao"|"Trung bình"|"Thấp", "de_xuat"}] (3-5 mục, '
            'sắp theo mức độ), "diem_tot": [3 điều người dùng thích nhất], "ket_luan": "2-3 câu", '
            '"feedback_sach": {"thich": [...], "can_cai_thien": [...], "cau_hoi": [...], "y_tuong_moi": [...]}, '
            '"trich_dan_sach": [{"id": "SV...", "nhiem_vu": "NV...", "noi_to": "câu tiếng Việt đã làm sạch"}]}')


def _mock_summary():
    return json.dumps({"van_de_chinh": [
                       {"van_de": "[mock] Khó tìm Bảng đóng góp trong menu", "so_nguoi": 6, "muc_do": "Cao",
                        "de_xuat": "[mock] Đưa ra thanh tab"},
                       {"van_de": "[mock] Chưa rõ bước gửi duyệt", "so_nguoi": 4, "muc_do": "Trung bình",
                        "de_xuat": "[mock] Thêm hướng dẫn ngắn"},
                       {"van_de": "[mock] Nhãn trạng thái khó hiểu", "so_nguoi": 3, "muc_do": "Thấp",
                        "de_xuat": "[mock] Đổi nhãn rõ nghĩa"}],
                       "diem_tot": ["[mock] Không bêu tên"], "ket_luan": "[mock] Concept được đón nhận, điều hướng cần sửa.",
                       "feedback_sach": {k: [f"[mock] {k}"] for k in GRID},
                       "trich_dan_sach": [{"id": "SV001", "nhiem_vu": "NV1", "noi_to": "[mock] Bấm ở đâu?"}]},
                      ensure_ascii=False)


def run(cfg, plan, client, P_, vong=1, n=None, redo=False, log=print):
    personas = P.load(P_)
    if not personas:
        raise SystemExit("❌ Chưa có persona. Chạy: chay.bat personas")
    v = int(vong)
    if v not in plan["phien_ban"]:
        raise SystemExit(f"❌ test_plan.yaml chưa có phien_ban {v}")
    n = min(n or cfg["so_luong"].get("thu_nghiem", 10), len(personas))
    pool = personas[2:] + personas[:2]
    chosen = pool[::max(1, len(pool) // n)][:n]
    path = P_.test_jsonl(v)
    done = {r["id"]: r for r in read_jsonl(path)}
    todo = [p for p in chosen if p["id"] not in done]
    log(f"🧪 Test V{v}: đã có {len(done)}, cần thêm {len(todo)}")
    try:
        for p in todo:
            res, model = client.ask_json(
                [{"role": "system", "content": P.roleplay_system(cfg, p)}, {"role": "user", "content": _prompt(plan, v)}],
                validate=_validate(plan), mock=_mock(plan, v, int(p["id"][-3:])), max_tokens=3000)
            rec = {"id": p["id"], "vai_tro": p.get("vai_tro_nhom", ""), "nam": p.get("nam_hoc", ""), "model": model, **res}
            append_jsonl(path, rec)
            done[p["id"]] = rec
            log(f"   ✓ {p['id']} SUS={sus_score(res['sus']):.1f} ({model})")
    finally:
        rows = list(done.values())
        if rows:
            export(rows, plan, P_, v)
    sj = P_.test_json(v)
    if rows and (redo or not sj.exists() or json.loads(sj.read_text(encoding="utf-8")).get("n") != len(rows)):
        log("🧠 Tổng hợp vấn đề chính (1 request)…")
        s, _ = client.ask_json([{"role": "system", "content": SUM_SYS},
                                {"role": "user", "content": _summary_prompt(rows, plan, v)}],
                               mock=_mock_summary, temperature=0.3, max_tokens=6000,
                               validate=_validate_summary(len(rows)))
        summ = {**metrics(rows, plan), **s, "da_kiem_dinh_llm": True}
        sj.write_text(json.dumps(summ, ensure_ascii=False, indent=2), encoding="utf-8")
    write_md(plan, P_, v)
    charts(plan, P_)
    log(f"✅ Kết quả test V{v} → {P_.test_md(v)}")


def metrics(rows, plan):
    m = {"n": len(rows), "nhiem_vu": {}}
    for t in plan["nhiem_vu"]:
        rs = [x for r in rows for x in r["nhiem_vu"] if x["id"] == t["id"]]
        m["nhiem_vu"][t["id"]] = {
            "ten": t["ten"],
            "hoan_thanh": sum(x["ket_qua"] == KQ[0] for x in rs),
            "can_goi_y": sum(x["ket_qua"] == KQ[1] for x in rs),
            "that_bai": sum(x["ket_qua"] == KQ[2] for x in rs),
            "thoi_gian_tb": st.mean([x["thoi_gian_giay"] for x in rs]) if rs else 0}
    scores = [sus_score(r["sus"]) for r in rows]
    m["sus_tb"] = st.mean(scores)
    m["sus_min"], m["sus_max"] = min(scores), max(scores)
    m["muon_dung_tb"] = st.mean([r["muc_do_muon_dung"] for r in rows])
    m["ty_le_thanh_cong"] = sum(v["hoan_thanh"] + v["can_goi_y"] for v in m["nhiem_vu"].values()) / (len(rows) * len(plan["nhiem_vu"]))
    m["ty_le_tu_hoan_thanh"] = sum(v["hoan_thanh"] for v in m["nhiem_vu"].values()) / (len(rows) * len(plan["nhiem_vu"]))
    return m


def export(rows, plan, P_, v):
    head = ["Mã", "Năm", "Vai trò"] + [f"{t['id']} kết quả" for t in plan["nhiem_vu"]] + \
           [f"{t['id']} thời gian (s)" for t in plan["nhiem_vu"]] + [f"SUS{i + 1}" for i in range(10)] + \
           ["Điểm SUS", "Muốn dùng (1-5)", "Thích", "Cần cải thiện", "Câu hỏi", "Ý tưởng mới", "Nhận xét"]
    data = []
    for r in rows:
        tk = {t["id"]: t for t in r["nhiem_vu"]}
        data.append([r["id"], r.get("nam", ""), r.get("vai_tro", "")] +
                    [tk[t["id"]]["ket_qua"] for t in plan["nhiem_vu"]] + [tk[t["id"]]["thoi_gian_giay"] for t in plan["nhiem_vu"]] +
                    r["sus"] + [sus_score(r["sus"]), r["muc_do_muon_dung"]] + [" • ".join(r[k]) for k in GRID] + [r["nhan_xet"]])
    write_csv(P_.test_csv(v), head, data)


def load_summary(P_, v):
    f = P_.test_json(v)
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def prepare_report(plan, client, P_, log=print):
    """Tự làm sạch phần chữ của test trước khi ráp báo cáo; giữ nguyên toàn bộ số liệu gốc."""
    for v in (1, 2):
        rows = read_jsonl(P_.test_jsonl(v))
        old = load_summary(P_, v) or {}
        if not rows or old.get("da_kiem_dinh_llm"):
            continue
        log(f"🧹 Kiểm định và làm sạch kết quả test V{v} (1 request)…")
        issues = [x for x in old.get("van_de_chinh", []) if isinstance(x, dict)]
        fields = [(x, k) for x in issues for k in ("van_de", "de_xuat")]
        texts = [str(x.get(k, "")) for x, k in fields]
        texts += list(old.get("diem_tot", [])) + [str(old.get("ket_luan", ""))]
        def valid(o):
            if not isinstance(o, dict) or not isinstance(o.get("texts"), list) or len(o["texts"]) != len(texts):
                raise ValueError(f"cần đúng {len(texts)} câu")
            if any(not isinstance(s, str) or not s.strip() for s in o["texts"]):
                raise ValueError("câu rỗng hoặc sai kiểu")
            return o
        answer, model = client.ask_json(
            [{"role": "system", "content": "Biên tập tiếng Việt tự nhiên. Chỉ trả JSON hợp lệ."},
             {"role": "user", "content": "Sửa lỗi chính tả và từ tiếng Anh lạc chỗ trong từng câu. Giữ nguyên ý, thứ tự và số câu. "
              "Không thêm số liệu hay nhận định mới. Trả về JSON có duy nhất mảng texts.\n" +
              json.dumps(texts, ensure_ascii=False)}],
            mock=lambda: json.dumps({"texts": texts}, ensure_ascii=False),
            temperature=0.1, max_tokens=5000, validate=valid)
        cleaned = answer["texts"]
        for (issue, key), value in zip(fields, cleaned):
            issue[key] = value
        p = len(fields)
        old["diem_tot"] = cleaned[p:-1]
        old["ket_luan"] = cleaned[-1]
        summary = {**old, **metrics(rows, plan), "van_de_chinh": issues,
                   "da_kiem_dinh_llm": True, "model_kiem_dinh": model}
        P_.test_json(v).write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
        write_md(plan, P_, v)
    charts(plan, P_)


def write_md(plan, P_, v):
    rows = read_jsonl(P_.test_jsonl(v))
    s = load_summary(P_, v) or metrics(rows, plan)
    ver = plan["phien_ban"][v]
    md = [f"# Kết quả thử nghiệm {ver['ten']}", "", f"- Số người test: **{s['n']}**",
          f"- Tỉ lệ hoàn thành nhiệm vụ (kể cả cần gợi ý): **{100 * s['ty_le_thanh_cong']:.0f}%**",
          f"- Điểm SUS trung bình: **{s['sus_tb']:.1f}/100** → {sus_grade(s['sus_tb'])} (thấp nhất {s['sus_min']:.0f}, cao nhất {s['sus_max']:.0f})",
          f"- Mức độ muốn dùng: **{s['muon_dung_tb']:.1f}/5**", "", "## Kết quả theo nhiệm vụ",
          md_table(["Nhiệm vụ", "Hoàn thành", "Cần gợi ý", "Thất bại", "Thời gian TB"],
                   [[f"{k}: {x['ten']}", x["hoan_thanh"], x["can_goi_y"], x["that_bai"], f"{x['thoi_gian_tb']:.0f}s"]
                    for k, x in s["nhiem_vu"].items()]), "", f"![nhiệm vụ](bieu_do_test_v{v}.png)", ""]
    if s.get("van_de_chinh"):
        md += ["## Vấn đề chính & đề xuất", md_table(["Vấn đề", "Số người", "Mức độ", "Đề xuất"],
                                                     [[x.get("van_de", ""), x.get("so_nguoi", ""), x.get("muc_do", ""), x.get("de_xuat", "")]
                                                      for x in s["van_de_chinh"] if isinstance(x, dict)]), ""]
    if s.get("diem_tot"):
        md += ["## Điểm người dùng thích"] + [f"- {x}" for x in s["diem_tot"]] + [""]
    grid = s.get("feedback_sach") or {k: [x for r in rows for x in r[k]] for k in GRID}
    md += ["## Feedback Capture Grid", "| ➕ Thích | Δ Cần cải thiện |", "|---|---|",
           f"| {'<br>'.join('• ' + x for x in grid['thich'][:12])} | {'<br>'.join('• ' + x for x in grid['can_cai_thien'][:12])} |",
           "", "| ❓ Câu hỏi | 💡 Ý tưởng mới |", "|---|---|",
           f"| {'<br>'.join('• ' + x for x in grid['cau_hoi'][:12])} | {'<br>'.join('• ' + x for x in grid['y_tuong_moi'][:12])} |", ""]
    quotes = s.get("trich_dan_sach") or [
        {"id": r["id"], "nhiem_vu": t["id"], "noi_to": t["noi_to"]}
        for r in rows[:8] for t in r["nhiem_vu"][:1] if t["noi_to"]]
    md += ["## Trích lời 'nói to' khi làm nhiệm vụ"] + \
          [f"- {x['id']} ({x['nhiem_vu']}): “{x['noi_to']}”" for x in quotes]
    if s.get("ket_luan"):
        md += ["", "## Kết luận", s["ket_luan"]]
    P_.test_md(v).write_text("\n".join(md), encoding="utf-8")


def charts(plan, P_):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return
    sums = {v: load_summary(P_, v) for v in (1, 2)}
    for v, s in sums.items():
        if not s:
            continue
        ids = list(s["nhiem_vu"].keys())
        a = [s["nhiem_vu"][i]["hoan_thanh"] for i in ids]
        b = [s["nhiem_vu"][i]["can_goi_y"] for i in ids]
        c = [s["nhiem_vu"][i]["that_bai"] for i in ids]
        fig, ax = plt.subplots(figsize=(7, 3.4))
        ax.bar(ids, a, color="#2E9E5B", label=KQ[0])
        ax.bar(ids, b, bottom=a, color="#F2B33D", label=KQ[1])
        ax.bar(ids, c, bottom=[x + y for x, y in zip(a, b)], color="#D64545", label=KQ[2])
        ax.set_ylabel("Số người")
        ax.set_title(f"Kết quả nhiệm vụ – {plan['phien_ban'][v]['ten']}", fontsize=10)
        ax.legend(fontsize=8, loc="lower right")
        ax.spines[["top", "right"]].set_visible(False)
        fig.tight_layout()
        fig.savefig(P_.b5 / f"bieu_do_test_v{v}.png", dpi=150)
        plt.close("all")
    if sums[1] and sums[2]:
        fig, axes = plt.subplots(1, 3, figsize=(11, 3.4))
        pairs = [("Điểm SUS (0-100)", "sus_tb", 100), ("Tỉ lệ hoàn thành (%)", "ty_le_thanh_cong", 1),
                 ("Muốn dùng (1-5)", "muon_dung_tb", 5)]
        for ax, (t, k, scale) in zip(axes, pairs):
            vals = [sums[1][k] * (100 if scale == 1 else 1), sums[2][k] * (100 if scale == 1 else 1)]
            bars = ax.bar(["V1", "V2"], vals, color=["#9AA5B1", "#3B6FB6"])
            ax.bar_label(bars, fmt="%.1f", fontsize=9)
            ax.set_title(t, fontsize=10)
            ax.spines[["top", "right"]].set_visible(False)
        fig.suptitle("So sánh V1 → V2", fontweight="bold")
        fig.tight_layout()
        fig.savefig(P_.b5 / "so_sanh_v1_v2.png", dpi=150)
        plt.close("all")
