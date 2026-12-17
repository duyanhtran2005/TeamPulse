"""Nơi lưu mọi file kết quả, xếp theo 5 bước Tư duy thiết kế."""
from pathlib import Path


class Paths:
    def __init__(self, out):
        self.out = Path(out)
        self.data = self.out / "_du_lieu_tho"          # jsonl nội bộ (để chạy tiếp khi dừng giữa chừng)
        self.b1 = self.out / "1_thau_cam"
        self.b2 = self.out / "2_xac_dinh_van_de"
        self.b3 = self.out / "3_len_y_tuong"
        self.b4 = self.out / "4_nguyen_mau"
        self.b5 = self.out / "5_thu_nghiem"
        self.real = self.out / "thuc_te"
        for d in (self.data, self.b1, self.b2, self.b3, self.b4, self.b5):
            d.mkdir(parents=True, exist_ok=True)

        # 1. Thấu cảm
        self.personas_jsonl = self.data / "personas.jsonl"
        self.survey_jsonl = self.data / "khao_sat.jsonl"
        self.interviews_jsonl = self.data / "phong_van.jsonl"
        self.personas_csv = self.b1 / "danh_sach_nguoi_tham_gia.csv"
        self.survey_csv = self.b1 / "khao_sat.csv"
        self.interviews_dir = self.b1 / "phong_van"
        self.survey_charts = self.b1 / "bieu_do"
        self.survey_md = self.b1 / "ket_qua_khao_sat.md"
        self.interview_report = self.b1 / "bao_cao_phong_van.md"

        # 2. Xác định vấn đề
        self.define_json = self.b2 / "xac_dinh.json"
        self.define_md = self.b2 / "xac_dinh_van_de.md"
        self.empathy_png = self.b2 / "empathy_map.png"
        self.journey_png = self.b2 / "journey_map.png"

        # 3. Lên ý tưởng
        self.ideate_json = self.b3 / "y_tuong.json"
        self.ideate_md = self.b3 / "len_y_tuong.md"
        self.matrix_png = self.b3 / "ma_tran_y_tuong.png"

        # 4. Nguyên mẫu
        self.concept_jsonl = self.data / "gop_y_concept.jsonl"
        self.concept_md = self.b4 / "gop_y_concept.md"
        self.concept_csv = self.b4 / "gop_y_concept.csv"

        # 5. Thử nghiệm
        self.report_docx = self.out / "BaoCao_TuDuyThietKe.docx"
        self.slide_md = self.out / "DanY_Slide_10phut.md"
        self.prose_json = self.data / "van_ban_bao_cao.json"

    def test_jsonl(self, v):
        return self.data / f"test_v{v}.jsonl"

    def test_csv(self, v):
        return self.b5 / f"ket_qua_test_v{v}.csv"

    def test_md(self, v):
        return self.b5 / f"ket_qua_test_v{v}.md"

    def test_json(self, v):
        return self.b5 / f"tong_hop_test_v{v}.json"
