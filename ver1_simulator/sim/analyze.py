"""Bước 1c + 2: thống kê khảo sát (biểu đồ) và XÁC ĐỊNH VẤN ĐỀ theo slide Buổi 3:
Affinity -> Observation/Finding/Insight -> Pain point/Need -> POV -> HMW,
kèm Empathy Map, Persona đại diện, Journey Map, POEMS, tóm tắt phỏng vấn."""
import json
import re
import statistics as st
import textwrap
from collections import Counter
from pathlib import Path

from .util import has_keys, match_option, md_table, norm, read_csv, require

BLUE = "#3B6FB6"
FOREIGN_SCRIPT_RE = re.compile(
    r"[\u0E00-\u0E7F\u1100-\u11FF\u3130-\u318F\uAC00-\uD7AF\u4E00-\u9FFF\u0400-\u04FF]+"
)


# ====================== đọc CSV ======================
def map_columns(form, header):
    m = {}
    for q in form["cau_hoi"]:
        nq = norm(q["tieu_de"])
        for h in header:
            nh = norm(h)
            if nh == nq or (len(nq) > 12 and (nh.startswith(nq) or (nq.startswith(nh) and len(nh) > 12))):
                m[q["id"]] = h
                break
    return m


def parse_cell(q, cell):
    cell = (cell or "").strip()
    t = q["loai"]
    if t == "scale":
        try:
            return int(float(cell.split()[0]))
        except Exception:
            return None
    if t == "single":
        return match_option(cell, q["lua_chon"]) if cell else None
    if t == "multi":
        nc = norm(cell)
        return [o for o in q["lua_chon"] if o in cell or (norm(o) and norm(o) in nc)]
    return cell


def load_responses(form, csv_paths):
    rows, missing = [], set()
    qmap = {q["id"]: q for q in form["cau_hoi"]}
    for p in csv_paths:
        p = Path(p)
        if not p.exists():
            continue
        data = read_csv(p)
        if not data:
            continue
        cmap = map_columns(form, list(data[0].keys()))
        missing |= set(qmap) - set(cmap)
        for i, r in enumerate(data):
            rid = r.get("Mã") or f"{p.stem}-{i + 1}"
            rows.append({"id": rid, "answers": {qid: parse_cell(qmap[qid], r.get(col)) for qid, col in cmap.items()}})
    return rows, missing


def stats(form, rows):
    res = {}
    for q in form["cau_hoi"]:
        vals = [r["answers"].get(q["id"]) for r in rows if q["id"] in r["answers"]]
        if q["loai"] == "scale":
            v = [x for x in vals if isinstance(x, int)]
            dist = Counter(v)
            res[q["id"]] = {"n": len(v), "mean": st.mean(v) if v else None,
                            "sd": st.pstdev(v) if len(v) > 1 else 0,
                            "dist": {k: dist.get(k, 0) for k in range(q["min"], q["max"] + 1)}}
        elif q["loai"] in ("single", "multi"):
            v = [x for x in vals if x]
            c = Counter()
            for x in v:
                c.update(x if isinstance(x, list) else [x])
            res[q["id"]] = {"n": len(v), "dist": {o: c.get(o, 0) for o in q["lua_chon"]}}
        else:
            res[q["id"]] = {"n": sum(1 for x in vals if x), "texts": [x for x in vals if x]}
    return res


# ====================== biểu đồ ======================
def _plt():
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        return plt
    except ImportError:
        return None


def charts(form, S, folder, color=BLUE):
    plt = _plt()
    if not plt:
        return {}
    folder.mkdir(parents=True, exist_ok=True)
    files = {}
    for q in form["cau_hoi"]:
        s = S.get(q["id"])
        if not s or q["loai"] == "text" or not s["n"]:
            continue
        labels = list(s["dist"].keys())
        vals = [100 * s["dist"][k] / s["n"] for k in labels]
        if q["loai"] == "scale":
            fig, ax = plt.subplots(figsize=(6, 3.2))
            bars = ax.bar([str(k) for k in labels], vals, color=color)
            ax.set_ylabel("% người trả lời")
            ax.set_xlabel(f"{q['min']} = {q['nhan_min']}   …   {q['max']} = {q['nhan_max']}")
        else:
            fig, ax = plt.subplots(figsize=(7, 0.45 * len(labels) + 1.4))
            bars = ax.barh(labels[::-1], vals[::-1], color=color)
            ax.set_xlabel("% người trả lời" + (" (chọn nhiều)" if q["loai"] == "multi" else ""))
        ax.bar_label(bars, fmt="%.0f%%", fontsize=8, padding=2)
        ax.set_title("\n".join(textwrap.wrap(q["tieu_de"], 70)) + f"  (n={s['n']})", fontsize=9)
        ax.spines[["top", "right"]].set_visible(False)
        fig.tight_layout()
        f = folder / f"{q['id']}.png"
        fig.savefig(f, dpi=150)
        plt.close("all")
        files[q["id"]] = f
    return files


def empathy_png(em, title, path):
    plt = _plt()
    if not plt or not em:
        return None
    fig, axes = plt.subplots(2, 2, figsize=(10, 7))
    boxes = [("NÓI (Says)", em.get("noi", [])), ("NGHĨ (Thinks)", em.get("nghi", [])),
             ("LÀM (Does)", em.get("lam", [])), ("CẢM THẤY (Feels)", em.get("cam_thay", []))]
    colors = ["#E8F0FB", "#FDF1E3", "#E9F6EC", "#FBE9EE"]
    for ax, (h, items), c in zip(axes.flat, boxes, colors):
        ax.set_facecolor(c)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(h, fontsize=12, fontweight="bold", loc="left")
        txt = "\n".join("• " + "\n   ".join(textwrap.wrap(str(i), 48)) for i in items[:5])
        ax.text(0.03, 0.95, txt, va="top", ha="left", fontsize=8.5, transform=ax.transAxes)
    fig.suptitle(f"Empathy Map – {title}", fontsize=13, fontweight="bold")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close("all")
    return path


def journey_png(stages, title, path):
    plt = _plt()
    if not plt or not stages:
        return None
    n = len(stages)
    xs = list(range(n))
    ys = []
    for s in stages:
        try:
            ys.append(max(-2, min(2, float(s.get("cam_xuc", 0)))))
        except Exception:
            ys.append(0)
    fig, ax = plt.subplots(figsize=(11, 5.2))
    ax.axhline(0, color="#999", lw=0.8, ls="--")
    ax.plot(xs, ys, "-o", color=BLUE, lw=2.5, ms=9)
    for x, y, s in zip(xs, ys, stages):
        ax.annotate("\n".join(textwrap.wrap(str(s.get("diem_dau") or s.get("suy_nghi", "")), 26)),
                    (x, y), textcoords="offset points", xytext=(0, -38 if y >= 0 else 14),
                    ha="center", fontsize=7.5, color="#333")
    ax.set_xticks(xs, ["\n".join(textwrap.wrap(str(s.get("giai_doan", "")), 16)) for s in stages], fontsize=9)
    ax.set_yticks([-2, -1, 0, 1, 2], ["Rất tệ", "Tệ", "Bình thường", "Tốt", "Rất tốt"])
    ax.set_ylim(-3, 3)
    ax.set_title(f"Journey Map cảm xúc – {title}", fontsize=12, fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close("all")
    return path


# ====================== khảo sát → md ======================
def survey_report(form, S, imgs, n_rows, md_path):
    md = [f"# Kết quả khảo sát (n = {n_rows})", ""]
    for q in form["cau_hoi"]:
        s = S[q["id"]]
        md.append(f"## {q['id']}. {q['tieu_de']}  (n={s['n']})")
        if q["loai"] == "scale" and s["n"]:
            md.append(f"Trung bình **{s['mean']:.2f}** / {q['max']} (độ lệch chuẩn {s['sd']:.2f})")
            md.append(md_table(["Mức"] + list(s["dist"].keys()), [["Số người"] + list(s["dist"].values())]))
        elif q["loai"] in ("single", "multi") and s["n"]:
            md.append(md_table(["Lựa chọn", "Số người", "%"],
                               [[o, c, f"{100 * c / s['n']:.0f}%"] for o, c in
                                sorted(s["dist"].items(), key=lambda x: -x[1])]))
        elif q["loai"] == "text":
            md += [f"- {t}" for t in s["texts"][:10]]
        if q["id"] in imgs:
            md.append(f"\n![{q['id']}]({imgs[q['id']].relative_to(md_path.parent).as_posix()})")
        md.append("")
    md_path.write_text("\n".join(md), encoding="utf-8")


def key_numbers(form, S):
    """Các con số 'đắt' để đưa vào slide/báo cáo."""
    out = []
    for q in form["cau_hoi"]:
        s = S.get(q["id"])
        if not s or not s["n"]:
            continue
        if q["loai"] == "scale":
            hi = sum(v for k, v in s["dist"].items() if k >= q["max"] - 1)
            out.append(f"{100 * hi / s['n']:.0f}% chọn mức {q['max'] - 1}-{q['max']} ({q['nhan_max']}) cho câu "
                       f"\"{q['tieu_de']}\" (TB {s['mean']:.1f}/{q['max']})")
        elif q["loai"] in ("single", "multi"):
            o, c = max(s["dist"].items(), key=lambda x: x[1])
            out.append(f"{100 * c / s['n']:.0f}% chọn \"{o}\" ở câu \"{q['tieu_de']}\"")
    return out


# ====================== LLM: xác định vấn đề ======================
SYS = ("Bạn là UX researcher dạy Design Thinking (theo d.school Stanford). Phân tích dữ liệu định tính "
       "trung thực; mọi kết luận phải truy ngược được về trích dẫn và mã người. Viết tiếng Việt. Chỉ trả về JSON.")


def prompt_a(cfg, corpus, numbers, max_people=30):
    return (
        f"Đề tài: {cfg['de_tai']}\n\nSố liệu khảo sát nổi bật:\n- " + "\n- ".join(numbers) +
        f"\n\nDữ liệu định tính (mỗi dòng có mã người):\n{corpus}\n\n"
        "Thực hiện Capture -> Cluster -> Label -> Interpret và trả về JSON với các khoá:\n"
        f"chu_de: 4-6 cụm affinity [{{ten (mô tả điều đang xảy ra), so_nguoi, trich_dan: [2-3 câu nguyên văn kèm mã]}}]. "
        f"so_nguoi là số mã người duy nhất trong toàn bộ dữ liệu, phải từ 1 đến {max_people}; không tự ước lượng vượt mẫu.\n"
        "chuoi_dien_giai: 2 ví dụ [{observation, finding, insight}] (Observation=thấy gì, Finding=pattern gì, Insight=vì sao quan trọng)\n"
        "pain_points: [{loai: 'Chức năng'|'Cảm xúc'|'Bối cảnh', mo_ta}] 5-7 mục\n"
        "needs: 4-6 nhu cầu (động từ + mục tiêu, KHÔNG phải tính năng)\n"
        "insights: 3-4 [{cau, tension, bang_chung}]\n"
        "hieu_biet_top10: 10 hiểu biết quan trọng nhất (mỗi câu ngắn)\n"
        "nguyen_tac_thiet_ke: 3 nguyên tắc thiết kế suy ra\n"
        "pov: '[USER] cần [NEED] bởi vì [INSIGHT]' - không nhắc giải pháp/công nghệ\n"
        "kiem_tra_pov: {user_centered, evidence_based, specific, open, actionable} mỗi mục 1 câu giải thích đạt\n"
        "hmw: đúng 3 câu 'Làm thế nào để chúng ta có thể ...'\n"
        "hmw_chon: {so: 1-3, ly_do}\n")


def prompt_b(cfg, corpus, interview_ids=None):
    ids = ", ".join(interview_ids or [])
    return (
        f"Đề tài: {cfg['de_tai']}\n\nDữ liệu phỏng vấn + khảo sát:\n{corpus}\n\n"
        "Trả về JSON với các khoá:\n"
        "empathy_map: {noi: [4-5 câu nói nguyên văn], nghi: [...], lam: [...], cam_thay: [...]}\n"
        "personas: 2 persona đại diện cho 2 nhóm người dùng khác nhau "
        "[{ten, tuoi, nam_nganh, trich_dan, tieu_su (2-3 câu), muc_tieu: [3], kho_khan: [3], hanh_vi: [3], cong_cu: [..], dong_co}]\n"
        "journey_map: 5-6 giai đoạn của một đồ án nhóm điển hình "
        "[{giai_doan, hanh_dong, suy_nghi, cam_xuc: số từ -2 (rất tệ) đến 2 (rất tốt), diem_dau, co_hoi}]\n"
        "poems: {people, objects, environment, messages, services} mỗi mục 1-2 câu (khung quan sát POEMS)\n"
        "stakeholders: [{ten, vai_tro, moi_quan_tam}] 4-6 bên liên quan\n"
        f"tom_tat_phong_van: đúng một mục cho MỖI mã phỏng vấn sau: {ids}. "
        "Dạng [{ma, tom_tat (1 câu), trich_dan (câu đắt nhất)}]; không được bỏ sót hoặc thêm mã.\n"
        "Chỉ viết tiếng Việt; không chép các mảnh ký tự Thái, Hàn, Trung hoặc Cyrillic bị lẫn trong dữ liệu nguồn.\n")


def _mock_a():
    return json.dumps({
        "chu_de": [{"ten": "[mock] Im lặng làm thay để giữ hoà khí", "so_nguoi": 7, "trich_dan": ["SV004: thôi làm luôn cho nhanh"]},
                   {"ten": "[mock] Không ai biết ai đang làm tới đâu", "so_nguoi": 5, "trich_dan": ["SV010: hỏi hoài không ai rep"]}],
        "chuoi_dien_giai": [{"observation": "[mock] 6/10 người kể từng làm thay bạn", "finding": "[mock] Làm thay là phản ứng mặc định",
                             "insight": "[mock] SV đặt quan hệ bạn bè lên trên sự công bằng"}],
        "pain_points": [{"loai": "Cảm xúc", "mo_ta": "[mock] Bực nhưng không dám nói"}, {"loai": "Chức năng", "mo_ta": "[mock] Không theo dõi được tiến độ"}],
        "needs": ["[mock] Được ghi nhận công sức mà không phải đối đầu bạn bè"],
        "insights": [{"cau": "[mock] SV coi trọng quan hệ hơn điểm công bằng", "tension": "muốn công bằng >< sợ mất lòng", "bang_chung": "SV004, SV010"}],
        "hieu_biet_top10": [f"[mock] Hiểu biết {i}" for i in range(1, 11)],
        "nguyen_tac_thiet_ke": ["[mock] Không bêu tên", "[mock] Không cài thêm app", "[mock] Bằng chứng tự động"],
        "pov": "[mock] Sinh viên hay gánh việc cần được ghi nhận đóng góp bởi vì nói thẳng làm mất lòng bạn.",
        "kiem_tra_pov": {"user_centered": "[mock] ok", "evidence_based": "[mock] ok", "specific": "[mock] ok", "open": "[mock] ok", "actionable": "[mock] ok"},
        "hmw": ["[mock] Làm thế nào để chúng ta có thể ghi nhận đóng góp mà không ai bị bêu tên?",
                "[mock] Làm thế nào để chúng ta có thể giúp nhóm biết ai đang làm gì?",
                "[mock] Làm thế nào để chúng ta có thể giúp SV nói ra mà không mất lòng?"],
        "hmw_chon": {"so": 1, "ly_do": "[mock] chạm đúng tension"}}, ensure_ascii=False)


def _mock_b():
    return json.dumps({
        "empathy_map": {"noi": ["[mock] Thôi làm luôn cho nhanh"], "nghi": ["[mock] Nói ra thì mất lòng"],
                        "lam": ["[mock] Thức khuya làm phần của bạn"], "cam_thay": ["[mock] Bực bội, bất công"]},
        "personas": [{"ten": "[mock] Minh Khoa", "tuoi": 21, "nam_nganh": "Năm 3 KTPM", "trich_dan": "Thôi để tui làm",
                      "tieu_su": "[mock] Hay gánh việc.", "muc_tieu": ["Điểm A"], "kho_khan": ["Bạn lặn"], "hanh_vi": ["Làm khuya"],
                      "cong_cu": ["Zalo", "Drive"], "dong_co": "Học bổng"},
                     {"ten": "[mock] Thu Vy", "tuoi": 20, "nam_nganh": "Năm 2 HTTT", "trich_dan": "Em đi làm thêm", "tieu_su": "[mock]",
                      "muc_tieu": ["Qua môn"], "kho_khan": ["Không có thời gian"], "hanh_vi": ["Trả lời trễ"], "cong_cu": ["Zalo"], "dong_co": "Kiếm tiền"}],
        "journey_map": [{"giai_doan": g, "hanh_dong": "[mock]", "suy_nghi": "[mock]", "cam_xuc": e, "diem_dau": f"[mock] điểm đau {g}", "co_hoi": "[mock]"}
                        for g, e in [("Nhận đề & lập nhóm", 1), ("Chia việc", 0), ("Thực hiện", -1), ("Sát deadline", -2), ("Nộp & chấm điểm", -1)]],
        "poems": {k: "[mock]" for k in ["people", "objects", "environment", "messages", "services"]},
        "stakeholders": [{"ten": "Sinh viên", "vai_tro": "Người dùng chính", "moi_quan_tam": "[mock]"}],
        "tom_tat_phong_van": [{"ma": "SV001", "tom_tat": "[mock] tóm tắt", "trich_dan": "[mock] câu đắt"}]}, ensure_ascii=False)


def _clean_corpus_text(text):
    """Bỏ mảnh chữ ngoài hệ Latin do model nhập vai vô tình trộn ngôn ngữ."""
    return " ".join(FOREIGN_SCRIPT_RE.sub(" ", str(text or "")).split())


def _clip_balanced(text, limit):
    """Giữ cả đầu và cuối thay vì cắt mất hoàn toàn ý ở cuối cuộc phỏng vấn."""
    if len(text) <= limit:
        return text
    marker = "\n[… lược bớt phần giữa để cân bằng dung lượng …]\n"
    side = max(1, (limit - len(marker)) // 2)
    return text[:side] + marker + text[-side:]


def build_corpus(form, rows, interviews, limit=40000):
    survey_parts = []
    text_qs = [q for q in form["cau_hoi"] if q["loai"] == "text"]
    for r in rows:
        for q in text_qs:
            v = r["answers"].get(q["id"])
            if v:
                survey_parts.append(f"[{r['id']} | khảo sát] {_clean_corpus_text(v)}")

    # Chừa tối đa 1/4 dung lượng cho câu mở khảo sát; phần còn lại chia đều cho
    # từng phỏng vấn để các mã ở cuối danh sách không bị cắt mất hoàn toàn.
    survey_blob = _clip_balanced("\n".join(survey_parts), min(10000, limit // 4))
    fixed = len(survey_blob) + 2
    per_interview = max(1000, (limit - fixed) // max(1, len(interviews)) - 80)
    interview_parts = []
    for code, text in interviews:
        clean = _clean_corpus_text(text)
        interview_parts.append(f"[{code} | phỏng vấn]\n{_clip_balanced(clean, per_interview)}")
    return (survey_blob + "\n" + "\n".join(interview_parts)).strip()


def validate_define_a(obj, max_people):
    obj = require(chu_de=list, pain_points=list, needs=list, insights=list, pov=str, hmw=list)(obj)
    if len(obj["hmw"]) != 3:
        raise ValueError(f"hmw phải đúng 3 câu, nhận {len(obj['hmw'])}")
    for theme in obj["chu_de"]:
        count = theme.get("so_nguoi") if isinstance(theme, dict) else None
        if not isinstance(count, int) or not 1 <= count <= max_people:
            raise ValueError(f"so_nguoi phải trong 1..{max_people}")
    if FOREIGN_SCRIPT_RE.search(json.dumps(obj, ensure_ascii=False)):
        raise ValueError("còn ký tự Thái/Hàn/Trung/Cyrillic")
    return obj


def validate_define_b(obj, expected_ids=None):
    obj = require(empathy_map=dict, personas=list, journey_map=list)(obj)
    if len(obj["personas"]) != 2:
        raise ValueError(f"personas phải đúng 2, nhận {len(obj['personas'])}")
    if not 5 <= len(obj["journey_map"]) <= 6:
        raise ValueError(f"journey_map phải có 5-6 giai đoạn, nhận {len(obj['journey_map'])}")
    if FOREIGN_SCRIPT_RE.search(json.dumps(obj, ensure_ascii=False)):
        raise ValueError("còn ký tự Thái/Hàn/Trung/Cyrillic")
    if expected_ids:
        summaries = obj.get("tom_tat_phong_van")
        if not isinstance(summaries, list):
            raise ValueError("thiếu tom_tat_phong_van")
        actual = [str(x.get("ma", "")) for x in summaries if isinstance(x, dict)]
        if len(actual) != len(set(actual)):
            raise ValueError("tom_tat_phong_van có mã trùng")
        missing = [x for x in expected_ids if x not in actual]
        extra = [x for x in actual if x not in expected_ids]
        if missing or extra:
            raise ValueError(f"tóm tắt sai danh sách; thiếu={missing}, thừa={extra}")
    return obj


def interviews_from_jsonl(recs):
    return [(r["id"], "\n".join(t["noi"] for t in r["hoi_thoai"] if t["ai"] == "SV")) for r in recs]


def interviews_from_folder(folder):
    out = []
    if folder and Path(folder).exists():
        for f in sorted(Path(folder).glob("*")):
            if f.suffix.lower() in (".md", ".txt"):
                out.append((f.stem, f.read_text(encoding="utf-8", errors="ignore")))
    return out


def run(cfg, form, client, P_, csv_paths, interviews, out_dir=None, use_llm=True, redo=False, log=print):
    """csv_paths: CSV khảo sát; interviews: [(mã, lời SV)]. out_dir=None -> ghi vào thư mục bước 1/2."""
    rows, missing = load_responses(form, csv_paths)
    if not rows:
        raise SystemExit(f"❌ Không có dữ liệu khảo sát ở: {', '.join(map(str, csv_paths))}")
    if missing:
        log(f"⚠️ Không khớp được cột cho câu: {sorted(missing)} - kiểm tra tiêu đề câu hỏi giống form.yaml")
    b1 = Path(out_dir) if out_dir else P_.b1
    b2 = Path(out_dir) if out_dir else P_.b2
    b1.mkdir(parents=True, exist_ok=True)
    S = stats(form, rows)
    imgs = charts(form, S, b1 / "bieu_do")
    survey_report(form, S, imgs, len(rows), b1 / "ket_qua_khao_sat.md")
    numbers = key_numbers(form, S)
    log(f"📊 Thống kê {len(rows)} phiếu → {b1 / 'ket_qua_khao_sat.md'}")
    djson = b2 / "xac_dinh.json"
    if not use_llm:
        return S, None
    if djson.exists() and not redo and not has_keys(djson, "pov", "hmw", "empathy_map", "personas"):
        log("⚠️  Kết quả Xác định vấn đề lần trước bị thiếu/hỏng → chạy lại")
        redo = True
    if djson.exists() and not redo:
        log("↪️  Đã có kết quả Xác định vấn đề (thêm --lam-lai để chạy lại)")
        d = json.loads(djson.read_text(encoding="utf-8"))
    else:
        corpus = build_corpus(form, rows, interviews)
        log(f"🧠 Xác định vấn đề (2 request, {len(corpus)} ký tự)…")
        interview_ids = [code for code, _ in interviews]
        a, m1 = client.ask_json([{"role": "system", "content": SYS},
                                 {"role": "user", "content": prompt_a(cfg, corpus, numbers, len(rows))}],
                                mock=_mock_a, temperature=0.3, max_tokens=9000,
                                validate=lambda o: validate_define_a(o, len(rows)))
        b, m2 = client.ask_json([{"role": "system", "content": SYS},
                                 {"role": "user", "content": prompt_b(cfg, corpus, interview_ids)}],
                                mock=_mock_b, temperature=0.4, max_tokens=9000,
                                validate=lambda o: validate_define_b(
                                    o, None if getattr(client, "mock", False) else interview_ids))
        d = {**a, **b, "so_lieu_noi_bat": numbers, "n_khao_sat": len(rows), "n_phong_van": len(interviews),
             "models": [m1, m2]}
        djson.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    pname = (d.get("personas") or [{}])[0].get("ten", "Người dùng")
    empathy_png(d.get("empathy_map"), pname, b2 / "empathy_map.png")
    journey_png(d.get("journey_map"), pname, b2 / "journey_map.png")
    write_define_md(d, b2 / "xac_dinh_van_de.md")
    if not out_dir:
        write_interview_report(d, P_)
    log(f"✅ Xác định vấn đề → {b2 / 'xac_dinh_van_de.md'}")
    return S, d


def write_interview_report(d, P_):
    rows = d.get("tom_tat_phong_van") or []
    md = ["# Báo cáo tổng hợp phỏng vấn", "",
          f"- Số người phỏng vấn: **{d.get('n_phong_van', len(rows))}** · Hình thức: phỏng vấn sâu ~20 phút, kịch bản 6 phần",
          "", md_table(["Mã", "Tóm tắt", "Trích dẫn đắt nhất"],
                       [[r.get("ma", ""), r.get("tom_tat", ""), "“" + str(r.get("trich_dan", "")) + "”"] for r in rows]),
          "", "## Chủ đề nổi bật từ khảo sát và phỏng vấn"]
    for c in d.get("chu_de", []):
        md.append(f"- **{c.get('ten', '')}** ({c.get('so_nguoi', '?')} mã người trong toàn bộ dữ liệu mô phỏng)")
    P_.interview_report.write_text("\n".join(md), encoding="utf-8")


def write_define_md(d, path):
    md = ["# Xác định vấn đề", "", "## Số liệu khảo sát nổi bật"] + [f"- {x}" for x in d.get("so_lieu_noi_bat", [])]
    md += ["", "## Affinity map (cụm chủ đề)"]
    for c in d.get("chu_de", []):
        md.append(f"- **{c.get('ten', '')}** ({c.get('so_nguoi', '?')} người)")
        md += [f"  - “{t}”" for t in c.get("trich_dan", [])]
    md += ["", "## Observation → Finding → Insight",
           md_table(["Observation", "Finding", "Insight"],
                    [[x.get("observation", ""), x.get("finding", ""), x.get("insight", "")] for x in d.get("chuoi_dien_giai", [])])]
    md += ["", "## Pain points", md_table(["Loại", "Mô tả"], [[p.get("loai", ""), p.get("mo_ta", "")] for p in d.get("pain_points", [])])]
    md += ["", "## Needs"] + [f"- {x}" for x in d.get("needs", [])]
    md += ["", "## Insights"] + [f"- **{i.get('cau', '')}** — tension: {i.get('tension', '')} · bằng chứng: {i.get('bang_chung', '')}"
                                 for i in d.get("insights", [])]
    md += ["", "## 10 hiểu biết quan trọng nhất"] + [f"{k + 1}. {x}" for k, x in enumerate(d.get("hieu_biet_top10", []))]
    md += ["", "## Nguyên tắc thiết kế"] + [f"- {x}" for x in d.get("nguyen_tac_thiet_ke", [])]
    md += ["", "## POV (Problem Statement)", f"> {d.get('pov', '')}", ""]
    k = d.get("kiem_tra_pov") or {}
    md += [md_table(["Phép kiểm tra", "Đánh giá"], [[a, b] for a, b in k.items()]), ""]
    md += ["## How Might We"] + [f"{i + 1}. {h}" for i, h in enumerate(d.get("hmw", []))]
    hc = d.get("hmw_chon") or {}
    md += [f"\n**Chọn HMW số {hc.get('so', 1)}** — {hc.get('ly_do', '')}", ""]
    em = d.get("empathy_map") or {}
    md += ["## Empathy Map", "![empathy](empathy_map.png)", "",
           md_table(["Nói", "Nghĩ", "Làm", "Cảm thấy"],
                    [[(em.get(k) or [""] * 5)[i] if i < len(em.get(k) or []) else "" for k in ("noi", "nghi", "lam", "cam_thay")]
                     for i in range(max([len(em.get(k) or []) for k in ("noi", "nghi", "lam", "cam_thay")] + [0]))])]
    for p in d.get("personas", []):
        md += ["", f"## Persona: {p.get('ten', '')} ({p.get('tuoi', '')} tuổi, {p.get('nam_nganh', '')})",
               f"> “{p.get('trich_dan', '')}”", "", p.get("tieu_su", ""), "",
               f"- **Mục tiêu:** {'; '.join(map(str, p.get('muc_tieu', [])))}",
               f"- **Khó khăn:** {'; '.join(map(str, p.get('kho_khan', [])))}",
               f"- **Hành vi:** {'; '.join(map(str, p.get('hanh_vi', [])))}",
               f"- **Công cụ:** {', '.join(map(str, p.get('cong_cu', [])))}",
               f"- **Động cơ:** {p.get('dong_co', '')}"]
    md += ["", "## Journey Map", "![journey](journey_map.png)", "",
           md_table(["Giai đoạn", "Hành động", "Suy nghĩ", "Cảm xúc", "Điểm đau", "Cơ hội"],
                    [[s.get("giai_doan", ""), s.get("hanh_dong", ""), s.get("suy_nghi", ""), s.get("cam_xuc", ""),
                      s.get("diem_dau", ""), s.get("co_hoi", "")] for s in d.get("journey_map", [])])]
    po = d.get("poems") or {}
    md += ["", "## Quan sát POEMS", md_table(["Thành phần", "Ghi nhận"], [[k.capitalize(), v] for k, v in po.items()])]
    md += ["", "## Bên liên quan (Stakeholders)",
           md_table(["Bên liên quan", "Vai trò", "Mối quan tâm"],
                    [[s.get("ten", ""), s.get("vai_tro", ""), s.get("moi_quan_tam", "")] for s in d.get("stakeholders", [])])]
    path.write_text("\n".join(md), encoding="utf-8")
