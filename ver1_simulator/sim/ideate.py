"""Bước 3: LÊN Ý TƯỞNG theo slide Buổi 4 - Brainstorm 30 ý, đảo ngược vấn đề, ý tưởng 'ngớ ngẩn',
Yêu cầu vs Ý tưởng, SCAMPER, cảm hứng tương đồng, ma trận + dot voting, giải pháp chốt,
bảng thông tin ý tưởng, storyboard 6 khung, mô hình kinh doanh."""
import json
import re
import textwrap

from .util import has_keys, md_table, require

SYS = ("Bạn là người điều phối workshop Design Thinking giàu kinh nghiệm. Tuân thủ luật brainstorm: số lượng "
       "trước, không phán xét, khuyến khích ý tưởng 'hoang dã'. Ý tưởng phải CỤ THỂ (không phải yêu cầu chung chung "
       "như 'thân thiện', 'rẻ'). Viết tiếng Việt. Chỉ trả về JSON.")

FOREIGN_SCRIPT_RE = re.compile(
    r"[\u0E00-\u0E7F\u1100-\u11FF\u3130-\u318F\uAC00-\uD7AF\u4E00-\u9FFF\u0400-\u04FF]+"
)


def _dict_list(obj, key, exact=None):
    value = obj.get(key)
    if not isinstance(value, list) or any(not isinstance(x, dict) for x in value):
        raise ValueError(f"{key} phải là danh sách object")
    if exact is not None and len(value) != exact:
        raise ValueError(f"{key} phải đúng {exact} mục, nhận {len(value)}")
    return value


def validate_ideate_a(obj):
    obj = require(brainstorm=list, yeu_cau=list, scamper=list, danh_gia=list)(obj)
    _dict_list(obj, "brainstorm", 30)
    _dict_list(obj, "scamper", 7)
    _dict_list(obj, "danh_gia", 8)
    if FOREIGN_SCRIPT_RE.search(json.dumps(obj, ensure_ascii=False)):
        raise ValueError("còn ký tự Thái/Hàn/Trung/Cyrillic")
    return obj


def validate_ideate_b(obj):
    obj = require(giai_phap=dict, bang_thong_tin=dict, storyboard=list)(obj)
    frames = _dict_list(obj, "storyboard", 6)
    for i, frame in enumerate(frames, 1):
        missing = [k for k in ("khung", "canh", "loi_thoai", "cam_xuc") if not frame.get(k)]
        if missing:
            raise ValueError(f"storyboard khung {i} thiếu {missing}")
    if str(obj["giai_phap"].get("ten", "")).strip().lower() != "teampulse":
        raise ValueError("giải pháp cuối phải là TeamPulse")
    if FOREIGN_SCRIPT_RE.search(json.dumps(obj, ensure_ascii=False)):
        raise ValueError("còn ký tự Thái/Hàn/Trung/Cyrillic")
    return obj


def _ctx(cfg, d):
    hc = (d.get("hmw_chon") or {}).get("so", 1)
    hmws = d.get("hmw") or [""]
    return (f"Đề tài: {cfg['de_tai']}\nPOV: {d.get('pov', '')}\n"
            f"HMW đã chọn: {hmws[min(len(hmws), int(hc or 1)) - 1]}\n"
            f"Insights: " + "; ".join(i.get("cau", "") for i in d.get("insights", [])) +
            "\nNguyên tắc thiết kế: " + "; ".join(d.get("nguyen_tac_thiet_ke", [])) +
            "\nPersona: " + "; ".join(f"{p.get('ten')} - {p.get('tieu_su', '')}" for p in d.get("personas", [])))


def prompt_a(cfg, d):
    return (_ctx(cfg, d) + "\n\nTrả về JSON:\n"
            "brainstorm: 30 ý tưởng [{y_tuong (1 câu cụ thể), nhom}] - nhom thuộc: 'Hôm nay'|'Ngày mai'|'Tương lai'\n"
            "y_tuong_ngo_ngan: 2 [{y_tuong, dao_nguoc_thanh (ý hay rút ra)}]\n"
            "dao_nguoc_van_de: {cau_hoi_dao_nguoc, y_tieu_cuc: [3], dao_thanh_tich_cuc: [3]}\n"
            "yeu_cau: 10 yêu cầu sản phẩm phải đáp ứng (KHÔNG phải ý tưởng)\n"
            "y_tuong_cu_the: 3 ý tưởng cụ thể đáp ứng các yêu cầu trên\n"
            "scamper: 7 [{chu: 'S - Thay thế'|'C - Kết hợp'|'A - Thích ứng'|'M - Điều chỉnh'|'P - Dùng vào việc khác'|'E - Loại bỏ'|'R - Sắp xếp lại', cau_hoi, y_tuong}]\n"
            "tuong_dong: 2 [{linh_vuc, ho_lam_gi, ap_dung}] (Analogous Inspiration)\n"
            "danh_gia: 8 ý tốt nhất [{y_tuong, mong_muon: 1-5, kha_thi: 1-5, ben_vung: 1-5, phieu_dot_voting: 0-10}]\n"
            "Chỉ viết tiếng Việt; không trộn ký tự hoặc từ Thái, Hàn, Trung, Nga vào nội dung.\n")


def prompt_b(cfg, d, a, concept=""):
    top = sorted(a.get("danh_gia", []), key=lambda x: -(_num(x.get("mong_muon")) + _num(x.get("kha_thi"))
                                                           + _num(x.get("ben_vung")) + _num(x.get("phieu_dot_voting")) / 2))[:3]
    return (_ctx(cfg, d) + "\n\n3 ý tưởng được bình chọn cao nhất:\n" + json.dumps(top, ensure_ascii=False) +
            ("\n\nCONCEPT ĐÃ ĐƯỢC DUYỆT (giải pháp cuối PHẢI là concept này, giữ nguyên tên và các nguyên tắc 'cố ý KHÔNG làm'; "
             "dùng kết quả brainstorm để bổ sung chi tiết):\n" + concept if concept else "") +
            "\n\nKết hợp/chọn thành MỘT giải pháp cuối (sản phẩm/dịch vụ CNTT, làm prototype bằng Figma được). Trả về JSON:\n"
            "giai_phap: {ten, slogan, mo_ta (3-4 câu), tinh_nang: 4-6 [{ten, mo_ta, giai_quyet (pain point nào)}], "
            "khac_biet (so với Trello/Notion/Zalo), cong_nghe: [4-6 công nghệ cụ thể], "
            "mo_hinh_kinh_doanh: {khach_hang, gia_tri, kenh, doanh_thu, chi_phi, doi_tac}, rui_ro: [{rui_ro, giam_thieu}] 3}\n"
            "bang_thong_tin: {van_de, phuong_cham, giai_phap, loi_ich}\n"
            "storyboard: 6 khung [{khung: 1-6, canh, loi_thoai, cam_xuc}] theo bối cảnh → vấn đề → giải pháp → kết quả\n"
            "ly_do_chon: 2-3 câu\n"
            "Chỉ viết tiếng Việt; storyboard phải đúng 6 object và mỗi object đủ khung, canh, loi_thoai, cam_xuc.\n")


def _num(x):
    try:
        return float(x)
    except Exception:
        return 0.0


def _mock_a():
    return json.dumps({
        "brainstorm": [{"y_tuong": f"[mock] Ý tưởng {i}", "nhom": ["Hôm nay", "Ngày mai", "Tương lai"][i % 3]} for i in range(1, 31)],
        "y_tuong_ngo_ngan": [{"y_tuong": "[mock] Phạt người lười hát karaoke", "dao_nguoc_thanh": "[mock] Thử thách vui thay vì bêu tên"}],
        "dao_nguoc_van_de": {"cau_hoi_dao_nguoc": "[mock] Làm sao để nhóm bất công nhất?", "y_tieu_cuc": ["[mock] Không ai biết ai làm gì"],
                             "dao_thanh_tich_cuc": ["[mock] Ai cũng thấy tiến độ"]},
        "yeu_cau": [f"[mock] Yêu cầu {i}" for i in range(1, 11)],
        "y_tuong_cu_the": ["[mock] Bot Zalo tách việc từ biên bản", "[mock] Bảng sức khỏe nhóm", "[mock] Bảng đóng góp cuối kỳ"],
        "scamper": [{"chu": c, "cau_hoi": "[mock]", "y_tuong": "[mock]"} for c in
                    ["S - Thay thế", "C - Kết hợp", "A - Thích ứng", "M - Điều chỉnh", "P - Dùng vào việc khác", "E - Loại bỏ", "R - Sắp xếp lại"]],
        "tuong_dong": [{"linh_vuc": "[mock] Pit stop F1", "ho_lam_gi": "[mock] Mỗi người 1 việc rõ", "ap_dung": "[mock] Thẻ việc rõ người"}],
        "danh_gia": [{"y_tuong": f"[mock] Ý tưởng {i}", "mong_muon": 5 - i % 3, "kha_thi": 3 + i % 3, "ben_vung": 3, "phieu_dot_voting": 8 - i}
                     for i in range(1, 9)]}, ensure_ascii=False)


def _mock_b():
    return json.dumps({
        "giai_phap": {"ten": "TeamPulse", "slogan": "[mock] Nhóm khỏe, điểm công bằng", "mo_ta": "[mock] Mô tả giải pháp.",
                      "tinh_nang": [{"ten": "[mock] AI tách việc", "mo_ta": "[mock]", "giai_quyet": "[mock]"}],
                      "khac_biet": "[mock]", "cong_nghe": ["[mock] Zalo Mini App", "[mock] LLM API"],
                      "mo_hinh_kinh_doanh": {k: "[mock]" for k in ["khach_hang", "gia_tri", "kenh", "doanh_thu", "chi_phi", "doi_tac"]},
                      "rui_ro": [{"rui_ro": "[mock] Riêng tư", "giam_thieu": "[mock] Chỉ đọc khi được dán vào"}]},
        "bang_thong_tin": {"van_de": "[mock]", "phuong_cham": "[mock]", "giai_phap": "[mock]", "loi_ich": "[mock]"},
        "storyboard": [{"khung": i, "canh": f"[mock] Cảnh {i}", "loi_thoai": "[mock]", "cam_xuc": "[mock]"} for i in range(1, 7)],
        "ly_do_chon": "[mock] Vì khả thi và đúng insight."}, ensure_ascii=False)


def matrix_png(items, path):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return None
    if not items:
        return None
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.axhline(3, color="#bbb", ls="--")
    ax.axvline(3, color="#bbb", ls="--")
    for k, it in enumerate(items):
        x, y = _num(it.get("mong_muon")), _num(it.get("kha_thi"))
        x += (k % 3 - 1) * 0.06
        y += (k % 2) * 0.06
        s = 120 + 60 * _num(it.get("phieu_dot_voting"))
        ax.scatter(x, y, s=s, alpha=0.6, color="#3B6FB6")
        ax.annotate("\n".join(textwrap.wrap(str(it.get("y_tuong", "")), 28)), (x, y), fontsize=7,
                    xytext=(6, 6), textcoords="offset points")
    ax.set_xlim(0.5, 5.8)
    ax.set_ylim(0.5, 5.8)
    ax.set_xlabel("Mong muốn của người dùng (Desirability) →")
    ax.set_ylabel("Khả thi kỹ thuật (Feasibility) →")
    ax.set_title("Ma trận chọn ý tưởng (kích thước = số phiếu dot voting)", fontsize=11)
    ax.text(5.7, 5.7, "ƯU TIÊN", ha="right", va="top", fontsize=10, color="#2a7", fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close("all")
    return path


def storyboard_png(frames, name, path):
    """Storyboard dạng khung chữ (thay bằng bản vẽ tay/Canva nếu muốn đẹp hơn)."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.patches import FancyBboxPatch
    except ImportError:
        return None
    if not frames:
        return None
    frames = [f for f in frames if isinstance(f, dict)][:6]
    fig, axes = plt.subplots(2, 3, figsize=(12, 7.2))
    for ax, f in zip(axes.flat, frames):
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")
        ax.add_patch(FancyBboxPatch((0.02, 0.02), 0.96, 0.96, boxstyle="round,pad=0.01,rounding_size=0.03",
                                    fc="#F7F9FC", ec="#3B6FB6", lw=1.5))
        ax.text(0.07, 0.9, f"{f.get('khung', '')}", fontsize=18, fontweight="bold", color="#3B6FB6", va="top")
        ax.text(0.2, 0.88, "\n".join(textwrap.wrap(str(f.get("canh", "")), 34)[:5]), fontsize=9, va="top")
        ax.text(0.07, 0.42, "\n".join(textwrap.wrap("“" + str(f.get("loi_thoai", "")) + "”", 40)[:4]),
                fontsize=8.5, style="italic", va="top", color="#333")
        ax.text(0.07, 0.1, "Cảm xúc: " + str(f.get("cam_xuc", "")), fontsize=8.5, color="#B5523B")
    for ax in list(axes.flat)[len(frames):]:
        ax.axis("off")
    fig.suptitle(f"Storyboard – {name}", fontsize=13, fontweight="bold")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close("all")
    return path


def run(cfg, client, P_, redo=False, log=print, concept=""):
    if not P_.define_json.exists():
        raise SystemExit("❌ Chưa có kết quả Xác định vấn đề. Chạy: chay.bat analyze")
    d = json.loads(P_.define_json.read_text(encoding="utf-8"))
    if P_.ideate_json.exists() and not redo:
        try:
            old = json.loads(P_.ideate_json.read_text(encoding="utf-8"))
            validate_ideate_a(old)
            validate_ideate_b(old)
        except (OSError, json.JSONDecodeError, ValueError):
            log("⚠️  Kết quả Lên ý tưởng lần trước bị thiếu/hỏng → chạy lại")
            redo = True
    if P_.ideate_json.exists() and not redo:
        log("↪️  Đã có kết quả Lên ý tưởng (thêm --lam-lai để chạy lại)")
        r = json.loads(P_.ideate_json.read_text(encoding="utf-8"))
    else:
        log("💡 Lên ý tưởng (2 request)…")
        a, m1 = client.ask_json([{"role": "system", "content": SYS}, {"role": "user", "content": prompt_a(cfg, d)}],
                                mock=_mock_a, temperature=1.0, max_tokens=9000,
                                validate=validate_ideate_a)
        b, m2 = client.ask_json([{"role": "system", "content": SYS}, {"role": "user", "content": prompt_b(cfg, d, a, concept)}],
                                mock=_mock_b, temperature=0.6, max_tokens=9000,
                                validate=validate_ideate_b)
        r = {**a, **b, "models": [m1, m2]}
        P_.ideate_json.write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
    matrix_png(r.get("danh_gia", []), P_.matrix_png)
    storyboard_png(r.get("storyboard", []), (r.get("giai_phap") or {}).get("ten", ""), P_.b3 / "storyboard.png")
    write_md(r, P_)
    log(f"✅ Lên ý tưởng → {P_.ideate_md}")
    return r


def write_md(r, P_):
    g = r.get("giai_phap") or {}
    md = ["# Lên ý tưởng", "", f"## 1. Brainstorm ({len(r.get('brainstorm', []))} ý tưởng)"]
    groups = {}
    for it in (x for x in r.get("brainstorm", []) if isinstance(x, dict)):
        groups.setdefault(it.get("nhom", "Khác"), []).append(it.get("y_tuong", ""))
    for k, v in groups.items():
        md += [f"**{k}**"] + [f"- {x}" for x in v]
    md += ["", "## 2. Ý tưởng 'ngớ ngẩn' → đảo thành ý hay",
           md_table(["Ý tưởng ngớ ngẩn", "Rút ra"], [[x.get("y_tuong", ""), x.get("dao_nguoc_thanh", "")] for x in r.get("y_tuong_ngo_ngan", [])])]
    dn = r.get("dao_nguoc_van_de") or {}
    md += ["", "## 3. Kỹ thuật đảo ngược vấn đề", f"**Câu hỏi đảo ngược:** {dn.get('cau_hoi_dao_nguoc', '')}",
           md_table(["Ý tiêu cực", "Đảo thành tích cực"], list(zip(dn.get("y_tieu_cuc", []), dn.get("dao_thanh_tich_cuc", []))))]
    md += ["", "## 4. Yêu cầu vs Ý tưởng", "**10 yêu cầu:**"] + [f"{i + 1}. {x}" for i, x in enumerate(r.get("yeu_cau", []))]
    md += ["", "**3 ý tưởng cụ thể:**"] + [f"- {x}" for x in r.get("y_tuong_cu_the", [])]
    md += ["", "## 5. SCAMPER", md_table(["Chữ", "Câu hỏi", "Ý tưởng"],
                                         [[x.get("chu", ""), x.get("cau_hoi", ""), x.get("y_tuong", "")] for x in r.get("scamper", [])])]
    md += ["", "## 6. Cảm hứng từ sự tương đồng", md_table(["Lĩnh vực", "Họ làm gì", "Áp dụng"],
                                                           [[x.get("linh_vuc", ""), x.get("ho_lam_gi", ""), x.get("ap_dung", "")] for x in r.get("tuong_dong", [])])]
    md += ["", "## 7. Đánh giá & Dot voting", md_table(["Ý tưởng", "Mong muốn", "Khả thi", "Bền vững", "Phiếu"],
                                                       [[x.get("y_tuong", ""), x.get("mong_muon", ""), x.get("kha_thi", ""), x.get("ben_vung", ""),
                                                         x.get("phieu_dot_voting", "")] for x in r.get("danh_gia", [])]),
           "", "![ma trận](ma_tran_y_tuong.png)"]
    md += ["", f"## 8. Giải pháp chốt: {g.get('ten', '')} – “{g.get('slogan', '')}”", g.get("mo_ta", ""), "",
           f"**Lý do chọn:** {r.get('ly_do_chon', '')}", "",
           md_table(["Tính năng", "Mô tả", "Giải quyết"], [[t.get("ten", ""), t.get("mo_ta", ""), t.get("giai_quyet", "")] for t in g.get("tinh_nang", [])]),
           "", f"**Khác biệt:** {g.get('khac_biet', '')}", f"**Công nghệ:** {', '.join(g.get('cong_nghe', []))}"]
    mh = g.get("mo_hinh_kinh_doanh") or {}
    md += ["", "### Mô hình kinh doanh", md_table(["Thành phần", "Nội dung"], [[k, v] for k, v in mh.items()])]
    md += ["", "### Rủi ro", md_table(["Rủi ro", "Giảm thiểu"], [[x.get("rui_ro", ""), x.get("giam_thieu", "")] for x in g.get("rui_ro", [])])]
    bt = r.get("bang_thong_tin") or {}
    md += ["", "## 9. Bảng thông tin ý tưởng", md_table(["Vấn đề", "Phương châm", "Giải pháp", "Lợi ích"],
                                                       [[bt.get("van_de", ""), bt.get("phuong_cham", ""), bt.get("giai_phap", ""), bt.get("loi_ich", "")]])]
    md += ["", "## 10. Storyboard 6 khung", md_table(["Khung", "Cảnh", "Lời thoại", "Cảm xúc"],
                                                    [[x.get("khung", ""), x.get("canh", ""), x.get("loi_thoai", ""), x.get("cam_xuc", "")] for x in r.get("storyboard", []) if isinstance(x, dict)])]
    P_.ideate_md.write_text("\n".join(md), encoding="utf-8")
