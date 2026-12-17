"""Bước cuối: gom toàn bộ kết quả 5 bước thành BÁO CÁO WORD (.docx) + DÀN Ý SLIDE 10 phút."""
import json
from pathlib import Path

from . import interview as I
from . import personas as P
from . import usability as U
from .analyze import key_numbers, load_responses, stats
from .util import has_keys, read_jsonl, require

PROSE_SYS = "Bạn viết báo cáo thí nghiệm Tư duy thiết kế mô phỏng bằng LLM bằng tiếng Việt rõ ràng. Mọi persona, khảo sát, phỏng vấn và lượt test đều là mô phỏng; không được viết như đã thu thập từ người thật. Chỉ trả về JSON."


def _load(p):
    return json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else {}


def _prose_prompt(cfg, d, idea, t1, t2):
    g = idea.get("giai_phap", {})
    return (
        f"Đề tài: {cfg['de_tai']}\nBối cảnh: {cfg['boi_canh']}\n"
        f"Số liệu: {'; '.join(d.get('so_lieu_noi_bat', [])[:6])}\nPOV: {d.get('pov', '')}\n"
        f"Insights: {'; '.join(i.get('cau', '') for i in d.get('insights', []))}\n"
        f"Giải pháp: {g.get('ten', '')} - {g.get('mo_ta', '')}\n"
        f"Test V1: SUS {t1.get('sus_tb', 0):.1f}, hoàn thành {100 * t1.get('ty_le_thanh_cong', 0):.0f}% | "
        f"Test V2: SUS {t2.get('sus_tb', 0):.1f}, hoàn thành {100 * t2.get('ty_le_thanh_cong', 0):.0f}%\n\n"
        "Đây là dữ liệu mô phỏng bằng LLM, không đo trải nghiệm của người dùng thật. Nêu giới hạn này trong kết luận.\n"
        "Viết JSON:\n"
        "gioi_thieu: {boi_canh (2 đoạn), ly_do_chon (1 đoạn), muc_tieu: [4], pham_vi (1 đoạn), phuong_phap (1 đoạn về quy trình 5 bước d.school)}\n"
        "ket_luan: {ket_qua (1 đoạn), bai_hoc: [4], han_che: [3], huong_phat_trien: [3]}\n"
        "slide_ghi_chu: 12 đoạn lời nói cho 12 slide (mỗi đoạn 2-4 câu, giọng thuyết trình tự nhiên)\n")


def _mock_prose():
    return json.dumps({"gioi_thieu": {"boi_canh": "[mock] Bối cảnh đoạn 1.\n\n[mock] Bối cảnh đoạn 2.", "ly_do_chon": "[mock] Lý do.",
                                      "muc_tieu": ["[mock] Mục tiêu 1", "[mock] Mục tiêu 2"], "pham_vi": "[mock] Phạm vi.",
                                      "phuong_phap": "[mock] Quy trình 5 bước."},
                       "ket_luan": {"ket_qua": "[mock] Kết quả.", "bai_hoc": ["[mock] Bài học"], "han_che": ["[mock] Hạn chế"],
                                    "huong_phat_trien": ["[mock] Hướng phát triển"]},
                       "slide_ghi_chu": [f"[mock] Lời nói slide {i}" for i in range(1, 13)]}, ensure_ascii=False)


# ---------------------------------------------------------------- docx helpers
class Doc:
    def __init__(self):
        from docx import Document
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        from docx.oxml.ns import qn
        from docx.shared import Cm, Pt, RGBColor
        self.Pt, self.Cm, self.RGB, self.ALIGN, self.qn = Pt, Cm, RGBColor, WD_ALIGN_PARAGRAPH, qn
        self.d = Document()
        sec = self.d.sections[0]
        sec.page_height, sec.page_width = Cm(29.7), Cm(21)
        sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin = Cm(2), Cm(2), Cm(3), Cm(2)
        for name in ["Normal", "Heading 1", "Heading 2", "Heading 3", "Title", "Caption", "List Bullet", "List Number"]:
            st = self.d.styles[name]
            st.font.name = "Times New Roman"
            st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        self.d.styles["Normal"].font.size = Pt(13)
        self.d.styles["Normal"].paragraph_format.line_spacing = 1.3
        self.d.styles["Normal"].paragraph_format.space_after = Pt(4)
        for name, size in [("Heading 1", 16), ("Heading 2", 14), ("Heading 3", 13)]:
            st = self.d.styles[name]
            st.font.size = Pt(size)
            st.font.bold = True
            st.font.color.rgb = RGBColor(0x1F, 0x3A, 0x68)
        self.fig = {}
        self.tab = {}
        self.chap = 0
        self._page_numbers()

    def _page_numbers(self):
        from docx.oxml import OxmlElement
        p = self.d.sections[0].footer.paragraphs[0]
        p.alignment = self.ALIGN.CENTER
        run = p.add_run()
        for tag, text in (("begin", None), (None, "PAGE"), ("end", None)):
            if tag:
                el = OxmlElement("w:fldChar")
                el.set(self.qn("w:fldCharType"), tag)
            else:
                el = OxmlElement("w:instrText")
                el.set(self.qn("xml:space"), "preserve")
                el.text = text
            run._r.append(el)

    def toc(self):
        from docx.oxml import OxmlElement
        self.d.add_paragraph("MỤC LỤC").runs[0].bold = True
        p = self.d.add_paragraph()
        r = p.add_run()
        for tag, text in (("begin", None), (None, 'TOC \\o "1-2" \\h \\z \\u'), ("separate", None), ("end", None)):
            if tag:
                el = OxmlElement("w:fldChar")
                el.set(self.qn("w:fldCharType"), tag)
            else:
                el = OxmlElement("w:instrText")
                el.set(self.qn("xml:space"), "preserve")
                el.text = text
            r._r.append(el)
            if tag == "separate":
                t = OxmlElement("w:t")
                t.text = "(Mở bằng Word → bấm chuột phải vào đây → Update Field để hiện mục lục)"
                r._r.append(t)
        self.page_break()

    def page_break(self):
        from docx.enum.text import WD_BREAK
        self.d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def center(self, text, size=13, bold=False, space=4):
        p = self.d.add_paragraph()
        p.alignment = self.ALIGN.CENTER
        r = p.add_run(text)
        r.font.size = self.Pt(size)
        r.bold = bold
        p.paragraph_format.space_after = self.Pt(space)
        return p

    def h1(self, text):
        self.chap += 1
        self.fig[self.chap] = 0
        self.tab[self.chap] = 0
        self.d.add_heading(f"CHƯƠNG {self.chap}. {text.upper()}", 1)

    def h1_plain(self, text):
        self.d.add_heading(text.upper(), 1)

    def h2(self, text):
        self.d.add_heading(text, 2)

    def h3(self, text):
        self.d.add_heading(text, 3)

    def p(self, text, italic=False, bold_prefix=None):
        for chunk in str(text or "").split("\n\n"):
            para = self.d.add_paragraph()
            para.alignment = self.ALIGN.JUSTIFY
            if bold_prefix:
                para.add_run(bold_prefix).bold = True
                bold_prefix = None
            r = para.add_run(chunk.strip())
            r.italic = italic

    def quote(self, text):
        para = self.d.add_paragraph()
        para.paragraph_format.left_indent = self.Cm(1)
        r = para.add_run(f"“{text}”")
        r.italic = True

    def bullets(self, items, numbered=False):
        k = 0
        for it in items or []:
            if not it:
                continue
            if numbered:
                k += 1
                para = self.d.add_paragraph(f"{k}. {it}")
                para.paragraph_format.left_indent = self.Cm(0.9)
                para.paragraph_format.first_line_indent = self.Cm(-0.6)
            else:
                self.d.add_paragraph(str(it), style="List Bullet")

    def table(self, header, rows, caption=None, widths=None):
        from docx.oxml import OxmlElement
        rows = [list(map(lambda x: "" if x is None else str(x), r)) for r in rows]
        if not rows:
            return
        if caption:
            self.tab[self.chap] = self.tab.get(self.chap, 0) + 1
            c = self.d.add_paragraph(f"Bảng {self.chap}.{self.tab[self.chap]}. {caption}", style="Caption")
            c.alignment = self.ALIGN.CENTER
        t = self.d.add_table(rows=1, cols=len(header))
        t.style = "Table Grid"
        for i, h in enumerate(header):
            cell = t.rows[0].cells[i]
            cell.text = ""
            run = cell.paragraphs[0].add_run(str(h))
            run.bold = True
            run.font.size = self.Pt(11)
            shd = OxmlElement("w:shd")
            shd.set(self.qn("w:val"), "clear")
            shd.set(self.qn("w:fill"), "D9E2F3")
            cell._tc.get_or_add_tcPr().append(shd)
        for r in rows:
            cells = t.add_row().cells
            for i, v in enumerate(r[:len(header)]):
                cells[i].text = ""
                run = cells[i].paragraphs[0].add_run(v)
                run.font.size = self.Pt(11)
        if widths:
            for row in t.rows:
                for i, w in enumerate(widths):
                    row.cells[i].width = self.Cm(w)
        self.d.add_paragraph()

    def image(self, path, caption, width_cm=15.5):
        path = Path(path)
        if not path.exists():
            self.p(f"[Chèn hình: {caption}]", italic=True)
            return
        self.d.add_picture(str(path), width=self.Cm(width_cm))
        self.d.paragraphs[-1].alignment = self.ALIGN.CENTER
        self.fig[self.chap] = self.fig.get(self.chap, 0) + 1
        c = self.d.add_paragraph(f"Hình {self.chap}.{self.fig[self.chap]}. {caption}", style="Caption")
        c.alignment = self.ALIGN.CENTER

    def save(self, path):
        self.d.save(str(path))


# ---------------------------------------------------------------- build
def run(cfg, form, guide, plan, client, P_, root, redo=False, log=print):
    d = _load(P_.define_json)
    idea = _load(P_.ideate_json)
    if not d or not idea:
        raise SystemExit("❌ Cần chạy analyze và ideate trước (chay.bat all).")
    U.prepare_report(plan, client, P_, log=log)
    t1, t2 = U.load_summary(P_, 1) or {}, U.load_summary(P_, 2) or {}
    if P_.prose_json.exists() and not redo and has_keys(P_.prose_json, "gioi_thieu", "ket_luan"):
        prose = _load(P_.prose_json)
    else:
        log("✍️  Viết phần mở đầu/kết luận + lời thuyết trình (1 request)…")
        prose, _ = client.ask_json([{"role": "system", "content": PROSE_SYS},
                                    {"role": "user", "content": _prose_prompt(cfg, d, idea, t1, t2)}],
                                   mock=_mock_prose, temperature=0.6, max_tokens=8000,
                                   validate=require(gioi_thieu=dict, ket_luan=dict))
        P_.prose_json.write_text(json.dumps(prose, ensure_ascii=False, indent=2), encoding="utf-8")
    build_docx(cfg, form, guide, plan, P_, root, d, idea, t1, t2, prose)
    build_slides(cfg, P_, d, idea, t1, t2, prose)
    log(f"✅ Báo cáo Word → {P_.report_docx}\n✅ Dàn ý slide → {P_.slide_md}")


def build_docx(cfg, form, guide, plan, P_, root, d, idea, t1, t2, prose):
    sv = cfg.get("sinh_vien", {})
    g = idea.get("giai_phap", {})
    gt = prose.get("gioi_thieu", {})
    kl = prose.get("ket_luan", {})
    personas = {p["id"]: p for p in P.load(P_)}
    rows, _ = load_responses(form, [P_.survey_csv])
    S = stats(form, rows) if rows else {}
    doc = Doc()

    # ---- bìa
    for line, size, bold in [("ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH", 13, False),
                             ("TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN", 13, True),
                             ("KHOA KHOA HỌC VÀ KỸ THUẬT THÔNG TIN", 13, True)]:
        doc.center(line, size, bold, 2)
    for _ in range(5):
        doc.center("")
    doc.center("BÁO CÁO ĐỒ ÁN MÔN HỌC", 16, True)
    doc.center("TƯ DUY THIẾT KẾ", 20, True, 18)
    doc.center(f"{g.get('ten', '')}: {g.get('slogan', '')}".strip(": "), 15, True)
    doc.center(f"Đề tài: {cfg['de_tai']}", 13, False, 30)
    for _ in range(3):
        doc.center("")
    doc.center(f"Giảng viên hướng dẫn: {sv.get('giang_vien', 'ThS. Huỳnh Văn Tín')}", 13)
    doc.center(f"Sinh viên thực hiện: {sv.get('ho_ten', '[Họ và tên]')} – MSSV: {sv.get('mssv', '[MSSV]')}", 13)
    doc.center(f"Lớp: {sv.get('lop', '[Mã lớp]')}", 13)
    for _ in range(6):
        doc.center("")
    doc.center(sv.get("noi_thang", "TP. Hồ Chí Minh, tháng 10 năm 2026"), 13, True)
    doc.page_break()
    doc.toc()

    # ---- Chương 1
    doc.h1("Giới thiệu")
    doc.h2("1.1. Bối cảnh")
    doc.p(gt.get("boi_canh", cfg["boi_canh"]))
    doc.h2("1.2. Lý do chọn đề tài")
    doc.p(gt.get("ly_do_chon", ""))
    doc.h2("1.3. Mục tiêu")
    doc.bullets(gt.get("muc_tieu", []))
    doc.h2("1.4. Phạm vi")
    doc.p(gt.get("pham_vi", ""))
    doc.h2("1.5. Phương pháp: quy trình Tư duy thiết kế")
    doc.p(gt.get("phuong_phap", ""))
    doc.p("Dữ liệu thấu cảm và thử nghiệm trong báo cáo này được mô phỏng bằng mô hình ngôn ngữ để luyện tập quy trình. Các persona, phiếu khảo sát, cuộc phỏng vấn và lượt thử nghiệm không đại diện cho người tham gia thật.")
    doc.table(["Bước", "Công cụ sử dụng", "Đầu ra"], [
        ["1. Thấu cảm", "Khảo sát và phỏng vấn mô phỏng, POEMS", f"{d.get('n_khao_sat', 0)} phiếu và {d.get('n_phong_van', 0)} cuộc phỏng vấn mô phỏng"],
        ["2. Xác định vấn đề", "Affinity map, Empathy map, Persona, Journey map, SAM/SPICE", "Insight, POV, 3 câu HMW"],
        ["3. Lên ý tưởng", "Brainstorm, đảo ngược vấn đề, SCAMPER, tương đồng, dot voting", f"{len(idea.get('brainstorm', []))} ý tưởng → 1 giải pháp"],
        ["4. Tạo nguyên mẫu", "Paper/wireframe (V1), mockup bấm được (V2)", "Prototype 5 màn hình"],
        ["5. Thử nghiệm", "Test mô phỏng 3 nhiệm vụ, SUS, Feedback Capture Grid", f"{t1.get('n', 0)} + {t2.get('n', 0)} lượt test mô phỏng"]],
        "Tóm tắt quy trình thực hiện")

    # ---- Chương 2
    doc.h1("Thấu cảm")
    doc.h2("2.1. Phương pháp thu thập dữ liệu")
    doc.p(f"Mô phỏng {d.get('n_khao_sat', 0)} phiếu khảo sát và {d.get('n_phong_van', 0)} cuộc phỏng vấn sâu theo persona sinh viên "
          f"theo kịch bản 6 phần (Giới thiệu – Bắt đầu – Tạo tham khảo – Tham quan tổng quát – Suy ngẫm – Kết thúc). "
          f"Mục tiêu phỏng vấn: {guide.get('muc_tieu', '')}")
    ivs = I.load(P_)
    doc.table(["Mã", "Năm", "Ngành", "Vai trò trong nhóm", "Hoàn cảnh"],
              [[r["id"], personas.get(r["id"], {}).get("nam_hoc", ""), personas.get(r["id"], {}).get("nganh", ""),
                personas.get(r["id"], {}).get("vai_tro_nhom", ""), personas.get(r["id"], {}).get("hoan_canh", "")] for r in ivs],
              "Danh sách người tham gia phỏng vấn")
    doc.h2("2.2. Kết quả khảo sát")
    doc.bullets(key_numbers(form, S)[:6] if S else d.get("so_lieu_noi_bat", []))
    picked = [q for q in form["cau_hoi"] if q["loai"] in ("scale", "multi")][:5]
    for q in picked:
        doc.image(P_.survey_charts / f"{q['id']}.png", q["tieu_de"], 13)
    doc.h2("2.3. Kết quả phỏng vấn")
    doc.table(["Mã", "Tóm tắt", "Trích dẫn"], [[r.get("ma", ""), r.get("tom_tat", ""), r.get("trich_dan", "")]
                                               for r in d.get("tom_tat_phong_van", [])], "Tóm tắt các cuộc phỏng vấn")
    doc.h2("2.4. Quan sát theo khung POEMS")
    po = d.get("poems", {})
    doc.table(["Thành phần", "Ghi nhận"], [[k.capitalize(), v] for k, v in po.items()], "Kết quả quan sát POEMS")
    doc.h2("2.5. Các bên liên quan")
    doc.table(["Bên liên quan", "Vai trò", "Mối quan tâm"],
              [[s.get("ten", ""), s.get("vai_tro", ""), s.get("moi_quan_tam", "")] for s in d.get("stakeholders", [])], "Bản đồ bên liên quan")
    doc.h2("2.6. Empathy Map")
    doc.image(P_.empathy_png, "Empathy Map của người dùng đại diện")
    doc.h2("2.7. Persona")
    for p in d.get("personas", []):
        doc.h3(f"{p.get('ten', '')} – {p.get('nam_nganh', '')}, {p.get('tuoi', '')} tuổi")
        doc.quote(p.get("trich_dan", ""))
        doc.p(p.get("tieu_su", ""))
        doc.table(["Mục tiêu", "Khó khăn", "Hành vi"],
                  [[a, b, c] for a, b, c in zip(*(list(p.get(k, [])) + [""] * (3 - len(p.get(k, []))) for k in ("muc_tieu", "kho_khan", "hanh_vi")))])
        doc.p(f"{', '.join(map(str, p.get('cong_cu', [])))}. Động cơ: {p.get('dong_co', '')}", bold_prefix="Công cụ: ")
    doc.h2("2.8. Journey Map")
    doc.image(P_.journey_png, "Hành trình cảm xúc khi làm đồ án nhóm")
    doc.table(["Giai đoạn", "Hành động", "Điểm đau", "Cơ hội"],
              [[s.get("giai_doan", ""), s.get("hanh_dong", ""), s.get("diem_dau", ""), s.get("co_hoi", "")] for s in d.get("journey_map", [])],
              "Journey Map chi tiết")

    # ---- Chương 3
    doc.h1("Xác định vấn đề")
    doc.h2("3.1. Tổng hợp dữ liệu bằng Affinity Map")
    for c in d.get("chu_de", []):
        doc.p(f" ({c.get('so_nguoi', '?')} người)", bold_prefix=c.get("ten", ""))
        for t in c.get("trich_dan", [])[:2]:
            doc.quote(t)
    doc.h2("3.2. Từ Observation đến Insight")
    doc.table(["Observation", "Finding", "Insight"],
              [[x.get("observation", ""), x.get("finding", ""), x.get("insight", "")] for x in d.get("chuoi_dien_giai", [])],
              "Chuỗi diễn giải dữ liệu")
    doc.h2("3.3. Pain points và Needs")
    doc.table(["Loại", "Pain point"], [[x.get("loai", ""), x.get("mo_ta", "")] for x in d.get("pain_points", [])], "Các điểm đau")
    doc.p("Nhu cầu của người dùng:")
    doc.bullets(d.get("needs", []))
    doc.h2("3.4. Insights")
    doc.table(["Insight", "Mâu thuẫn (tension)", "Bằng chứng"],
              [[i.get("cau", ""), i.get("tension", ""), i.get("bang_chung", "")] for i in d.get("insights", [])], "Các insight chính")
    doc.p("10 hiểu biết quan trọng nhất:")
    doc.bullets(d.get("hieu_biet_top10", []), numbered=True)
    doc.p("Nguyên tắc thiết kế rút ra:")
    doc.bullets(d.get("nguyen_tac_thiet_ke", []))
    doc.h2("3.5. Tuyên bố vấn đề (POV)")
    doc.quote(d.get("pov", ""))
    doc.table(["Phép kiểm tra", "Đánh giá"], [[k, v] for k, v in (d.get("kiem_tra_pov") or {}).items()], "Kiểm tra POV theo 5 tiêu chí")
    doc.h2("3.6. Câu hỏi How Might We")
    doc.bullets(d.get("hmw", []), numbered=True)
    hc = d.get("hmw_chon") or {}
    doc.p(f"HMW số {hc.get('so', 1)}. {hc.get('ly_do', '')}", bold_prefix="Câu hỏi được chọn: ")

    # ---- Chương 4
    doc.h1("Lên ý tưởng")
    doc.h2("4.1. Brainstorm")
    doc.p(f"Áp dụng luật brainstorm (số lượng trước, không phán xét), thu được {len(idea.get('brainstorm', []))} ý tưởng, "
          "được phân cụm theo Hôm nay – Ngày mai – Tương lai.")
    groups = {}
    for it in idea.get("brainstorm", []):
        groups.setdefault(it.get("nhom", "Khác"), []).append(it.get("y_tuong", ""))
    doc.table(["Nhóm", "Ý tưởng tiêu biểu"], [[k, "; ".join(v[:6])] for k, v in groups.items()], "Phân cụm ý tưởng")
    doc.h2("4.2. Ý tưởng 'ngớ ngẩn' và kỹ thuật đảo ngược vấn đề")
    doc.table(["Ý tưởng ngớ ngẩn", "Ý hay rút ra"], [[x.get("y_tuong", ""), x.get("dao_nguoc_thanh", "")] for x in idea.get("y_tuong_ngo_ngan", [])])
    dn = idea.get("dao_nguoc_van_de", {})
    doc.p(dn.get("cau_hoi_dao_nguoc", ""), bold_prefix="Câu hỏi đảo ngược: ")
    doc.table(["Ý tiêu cực", "Đảo thành tích cực"], list(zip(dn.get("y_tieu_cuc", []), dn.get("dao_thanh_tich_cuc", []))))
    doc.h2("4.3. Phân biệt yêu cầu và ý tưởng")
    doc.bullets(idea.get("yeu_cau", []), numbered=True)
    doc.p("Ba ý tưởng cụ thể đáp ứng các yêu cầu:")
    doc.bullets(idea.get("y_tuong_cu_the", []))
    doc.h2("4.4. SCAMPER")
    doc.table(["Kỹ thuật", "Câu hỏi", "Ý tưởng"], [[x.get("chu", ""), x.get("cau_hoi", ""), x.get("y_tuong", "")] for x in idea.get("scamper", [])],
              "Áp dụng SCAMPER")
    doc.h2("4.5. Cảm hứng từ sự tương đồng")
    doc.table(["Lĩnh vực", "Họ làm gì", "Áp dụng"], [[x.get("linh_vuc", ""), x.get("ho_lam_gi", ""), x.get("ap_dung", "")] for x in idea.get("tuong_dong", [])])
    doc.h2("4.6. Đánh giá và lựa chọn ý tưởng")
    doc.table(["Ý tưởng", "Mong muốn", "Khả thi", "Bền vững", "Phiếu"],
              [[x.get("y_tuong", ""), x.get("mong_muon", ""), x.get("kha_thi", ""), x.get("ben_vung", ""), x.get("phieu_dot_voting", "")]
               for x in idea.get("danh_gia", [])], "Chấm điểm và dot voting")
    doc.image(P_.matrix_png, "Ma trận Mong muốn – Khả thi", 13)
    doc.p(idea.get("ly_do_chon", ""), bold_prefix="Lý do chọn: ")
    doc.h2(f"4.7. Giải pháp: {g.get('ten', '')}")
    doc.p(g.get("mo_ta", ""))
    doc.table(["Tính năng", "Mô tả", "Giải quyết"], [[t.get("ten", ""), t.get("mo_ta", ""), t.get("giai_quyet", "")] for t in g.get("tinh_nang", [])],
              "Tính năng chính")
    doc.p(g.get("khac_biet", ""), bold_prefix="Điểm khác biệt: ")
    bt = idea.get("bang_thong_tin", {})
    doc.table(["Vấn đề", "Phương châm", "Giải pháp", "Lợi ích"],
              [[bt.get("van_de", ""), bt.get("phuong_cham", ""), bt.get("giai_phap", ""), bt.get("loi_ich", "")]], "Bảng thông tin ý tưởng")
    doc.h2("4.8. Storyboard")
    sb = root / "prototype" / "anh" / "storyboard.png"
    doc.image(sb if sb.exists() else P_.b3 / "storyboard.png", "Storyboard 6 khung", 15.5)
    doc.table(["Khung", "Cảnh", "Lời thoại", "Cảm xúc"],
              [[x.get("khung", ""), x.get("canh", ""), x.get("loi_thoai", ""), x.get("cam_xuc", "")] for x in idea.get("storyboard", [])],
              "Kịch bản storyboard")

    # ---- Chương 5
    doc.h1("Tạo nguyên mẫu")
    doc.h2("5.1. Lựa chọn dạng nguyên mẫu")
    doc.p("Theo nguyên tắc Quick – Cheap – Focused, nguyên mẫu đi từ low-fidelity (wireframe đen trắng, V1) để kiểm tra luồng "
          "thao tác, lên mid/high-fidelity (mockup bấm được, V2) để kiểm tra trải nghiệm hoàn chỉnh. Mỗi phiên bản trả lời một câu "
          "hỏi: V1 – 'Người dùng có đi hết luồng không?'; V2 – 'Trải nghiệm có đủ rõ ràng và đáng dùng không?'.")
    doc.table(["Màn hình", "Mô tả"], [[s.split(":")[0], ":".join(s.split(":")[1:]).strip()] for s in plan["man_hinh"]], "Các màn hình của nguyên mẫu")
    anh = root / "prototype" / "anh"
    for v in (1, 2):
        ver = plan["phien_ban"][v]
        doc.h2(f"5.{v + 1}. {ver['ten']}")
        doc.p(ver["mo_ta"])
        ov = anh / f"v{v}_tong_quan.png"
        if ov.exists():
            doc.image(ov, f"{ver['ten']} – tổng quan các màn hình", 16.5)
        else:
            doc.p("[Chèn ảnh chụp các màn hình của phiên bản này]", italic=True)
    if P_.concept_csv.exists():
        doc.h2("5.4. Góp ý nhanh trên concept")
        doc.p("Trước khi dựng prototype, concept được đưa cho người dùng góp ý theo Feedback Capture Grid (xem phụ lục kết quả).")

    # ---- Chương 6
    doc.h1("Thử nghiệm")
    doc.h2("6.1. Kế hoạch thử nghiệm")
    doc.p("Các lượt thử nghiệm V1 và V2 được LLM nhập vai người dùng theo cùng một kế hoạch nhiệm vụ. Điểm SUS và thời gian dưới đây là chỉ số trong mô phỏng, không phải kết quả đo từ người dùng thật.")
    doc.p("Mỗi người tham gia làm 3 nhiệm vụ trên prototype mà không được hướng dẫn, nói to suy nghĩ (think-aloud), sau đó trả lời "
          "bảng SUS 10 câu (System Usability Scale) và góp ý theo Feedback Capture Grid. Thử nghiệm đi theo cặp: một người điều phối, "
          "một người quan sát ghi chép.")
    doc.table(["Mã", "Nhiệm vụ", "Đường đi đúng"], [[t["id"], t["ten"], t["duong_dung"]] for t in plan["nhiem_vu"]], "Các nhiệm vụ thử nghiệm")
    for v, s in ((1, t1), (2, t2)):
        if not s:
            continue
        doc.h2(f"6.{v + 1}. Kết quả {plan['phien_ban'][v]['ten']}")
        doc.p(f"{s['n']} người tham gia; tỉ lệ hoàn thành {100 * s['ty_le_thanh_cong']:.0f}%; SUS trung bình {s['sus_tb']:.1f}/100 "
              f"({U.sus_grade(s['sus_tb'])}); mức độ muốn dùng {s['muon_dung_tb']:.1f}/5.")
        doc.table(["Nhiệm vụ", "Hoàn thành", "Cần gợi ý", "Thất bại", "Thời gian TB"],
                  [[k, x["hoan_thanh"], x["can_goi_y"], x["that_bai"], f"{x['thoi_gian_tb']:.0f} giây"] for k, x in s["nhiem_vu"].items()],
                  f"Kết quả nhiệm vụ – V{v}")
        doc.image(P_.b5 / f"bieu_do_test_v{v}.png", f"Kết quả nhiệm vụ – V{v}", 13)
        if s.get("van_de_chinh"):
            doc.table(["Vấn đề", "Số người", "Mức độ", "Đề xuất"],
                      [[x.get("van_de", ""), x.get("so_nguoi", ""), x.get("muc_do", ""), x.get("de_xuat", "")] for x in s["van_de_chinh"]],
                      f"Vấn đề phát hiện ở V{v}")
        if v == 1:
            doc.h3("Các thay đổi từ V1 sang V2")
            doc.bullets(plan["phien_ban"].get(2, {}).get("thay_doi_so_voi_v1", []))
    if t1 and t2:
        doc.h2("6.4. So sánh V1 và V2")
        doc.table(["Chỉ số", "V1", "V2", "Thay đổi"], [
            ["Điểm SUS", f"{t1['sus_tb']:.1f}", f"{t2['sus_tb']:.1f}", f"{t2['sus_tb'] - t1['sus_tb']:+.1f}"],
            ["Tỉ lệ hoàn thành", f"{100 * t1['ty_le_thanh_cong']:.0f}%", f"{100 * t2['ty_le_thanh_cong']:.0f}%",
             f"{100 * (t2['ty_le_thanh_cong'] - t1['ty_le_thanh_cong']):+.0f} điểm %"],
            ["Muốn dùng (1-5)", f"{t1['muon_dung_tb']:.1f}", f"{t2['muon_dung_tb']:.1f}", f"{t2['muon_dung_tb'] - t1['muon_dung_tb']:+.1f}"]],
            "So sánh hai vòng thử nghiệm")
        doc.image(P_.b5 / "so_sanh_v1_v2.png", "So sánh V1 → V2", 16)
    last = 2 if t2 else 1
    rows_t = read_jsonl(P_.test_jsonl(last))
    if rows_t:
        doc.h2("6.5. Feedback Capture Grid")
        grid = (t2 if last == 2 else t1).get("feedback_sach") or \
               {k: [x for r in rows_t for x in r.get(k, [])] for k in U.GRID}
        doc.table(["➕ Thích", "Δ Cần cải thiện"], [["\n".join("• " + x for x in grid["thich"][:6]),
                                                    "\n".join("• " + x for x in grid["can_cai_thien"][:6])]])
        doc.table(["❓ Câu hỏi", "💡 Ý tưởng mới"], [["\n".join("• " + x for x in grid["cau_hoi"][:6]),
                                                    "\n".join("• " + x for x in grid["y_tuong_moi"][:6])]], "Feedback Capture Grid")

    # ---- Chương 7
    doc.h1("Tính khả thi và mô hình kinh doanh")
    doc.h2("7.1. Khả thi công nghệ")
    doc.bullets(g.get("cong_nghe", []))
    doc.h2("7.2. Mô hình kinh doanh")
    names = {"khach_hang": "Khách hàng", "gia_tri": "Giá trị đề xuất", "kenh": "Kênh", "doanh_thu": "Doanh thu",
             "chi_phi": "Chi phí", "doi_tac": "Đối tác"}
    doc.table(["Thành phần", "Nội dung"], [[names.get(k, k), v] for k, v in (g.get("mo_hinh_kinh_doanh") or {}).items()], "Mô hình kinh doanh")
    doc.h2("7.3. Rủi ro và giảm thiểu")
    doc.table(["Rủi ro", "Giảm thiểu"], [[x.get("rui_ro", ""), x.get("giam_thieu", "")] for x in g.get("rui_ro", [])])

    # ---- Chương 8
    doc.h1("Kết luận")
    doc.h2("8.1. Kết quả đạt được")
    doc.p(kl.get("ket_qua", ""))
    doc.h2("8.2. Bài học")
    doc.bullets(kl.get("bai_hoc", []))
    doc.h2("8.3. Hạn chế")
    doc.p("Mô phỏng không thay thế phỏng vấn hoặc quan sát thao tác của sinh viên thật. Điểm SUS mô phỏng chỉ dùng để kiểm tra tính nhất quán của quy trình, không dùng để kết luận sản phẩm đã đạt khả dụng.")
    doc.bullets(kl.get("han_che", []))
    doc.h2("8.4. Hướng phát triển")
    doc.bullets(kl.get("huong_phat_trien", []))

    doc.page_break()
    doc.h1_plain("Tài liệu tham khảo")
    doc.bullets(["Eli Woolery. Design Thinking Handbook. InVision.",
                 "Huỳnh Văn Tín. Bài giảng Tư duy thiết kế (Chương 0–1, Buổi 2–5), Trường ĐH Công nghệ Thông tin, ĐHQG-HCM, 2026.",
                 "Hasso Plattner Institute of Design at Stanford (d.school). An Introduction to Design Thinking – Process Guide.",
                 "Tim Brown. Change by Design. HarperBusiness, 2009.",
                 "John Brooke. SUS: A 'quick and dirty' usability scale. Usability Evaluation in Industry, 1996."], numbered=True)
    doc.page_break()
    doc.h1_plain("Phụ lục")
    doc.h2("Phụ lục A. Kịch bản phỏng vấn")
    for sec in guide["phan"]:
        doc.p(sec["ten"], bold_prefix="")
        doc.bullets(sec["cau_hoi"])
    doc.h2("Phụ lục B. Bảng câu hỏi khảo sát")
    doc.bullets([f"{q['tieu_de']}" + (f" ({' / '.join(q['lua_chon'])})" if q.get("lua_chon") else
                                      f" (thang {q['min']}–{q['max']})" if q["loai"] == "scale" else " (tự luận)")
                 for q in form["cau_hoi"]], numbered=True)
    doc.h2("Phụ lục C. Bảng SUS")
    doc.bullets(U.SUS, numbered=True)
    doc.save(P_.report_docx)


def build_slides(cfg, P_, d, idea, t1, t2, prose):
    g = idea.get("giai_phap", {})
    notes = prose.get("slide_ghi_chu", []) + [""] * 12
    quote = ""
    for c in d.get("chu_de", []):
        if c.get("trich_dan"):
            quote = c["trich_dan"][0]
            break
    slides = [
        ("Mở đầu bằng câu chuyện", [f"“{quote}”", f"Đề tài: {cfg['de_tai']}"], "—", "0:30"),
        ("Vấn đề", d.get("so_lieu_noi_bat", [])[:3], "1_thau_cam/bieu_do/q6.png", "0:45"),
        ("Quy trình 5 bước mô phỏng", ["Thấu cảm → Xác định → Ý tưởng → Nguyên mẫu → Thử nghiệm",
                              f"{d.get('n_khao_sat', 0)} phiếu khảo sát · {d.get('n_phong_van', 0)} phỏng vấn · "
                              f"{t1.get('n', 0) + t2.get('n', 0)} lượt test · tất cả mô phỏng bằng LLM"], "—", "0:30"),
        ("Thấu cảm", [c.get("ten", "") for c in d.get("chu_de", [])[:4]], "2_xac_dinh_van_de/empathy_map.png", "0:45"),
        ("Persona & Journey", [f"{p.get('ten', '')}: {p.get('trich_dan', '')}" for p in d.get("personas", [])],
         "2_xac_dinh_van_de/journey_map.png", "0:45"),
        ("Insight → POV → HMW", [(d.get("insights") or [{}])[0].get("cau", ""), "POV: " + d.get("pov", ""),
                                 "HMW: " + (d.get("hmw") or [""])[int((d.get("hmw_chon") or {}).get("so", 1) or 1) - 1]], "—", "1:00"),
        ("Lên ý tưởng", [f"{len(idea.get('brainstorm', []))} ý tưởng → SCAMPER → dot voting → 1 giải pháp",
                         idea.get("ly_do_chon", "")], "3_len_y_tuong/ma_tran_y_tuong.png", "0:45"),
        ("Storyboard", [f"{x.get('khung')}. {x.get('canh', '')}" for x in idea.get("storyboard", [])], "prototype/anh/storyboard.png", "0:30"),
        (f"Demo {g.get('ten', '')}", [t.get("ten", "") for t in g.get("tinh_nang", [])], "Video quay prototype 60–90 giây", "1:30"),
        ("Kết quả thử nghiệm", [f"SUS: {t1.get('sus_tb', 0):.0f} → {t2.get('sus_tb', 0):.0f}",
                                f"Hoàn thành: {100 * t1.get('ty_le_thanh_cong', 0):.0f}% → {100 * t2.get('ty_le_thanh_cong', 0):.0f}%",
                                "Thay đổi chính V1 → V2"], "5_thu_nghiem/so_sanh_v1_v2.png", "1:30"),
        ("Khả thi & kinh doanh", [", ".join(g.get("cong_nghe", [])[:4]),
                                  str((g.get("mo_hinh_kinh_doanh") or {}).get("doanh_thu", ""))], "—", "0:45"),
        ("Bài học & cảm ơn", (prose.get("ket_luan") or {}).get("bai_hoc", [])[:3], "—", "0:30"),
    ]
    md = ["# Dàn ý slide thuyết trình 10 phút", "",
          "> Làm slide trên Canva/Google Slides/PowerPoint theo dàn ý này. Mỗi slide ít chữ, 1 hình lớn.", ""]
    for i, (title, pts, img, tm) in enumerate(slides):
        md += [f"## Slide {i + 1}: {title}  ⏱ {tm}"] + [f"- {x}" for x in pts if x] + \
              [f"- 🖼 Hình: `{img}`", "", f"🗣 **Lời nói:** {notes[i]}", ""]
    P_.slide_md.write_text("\n".join(md), encoding="utf-8")
