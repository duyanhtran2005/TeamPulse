"""
WORKFLOW ĐỒ ÁN TƯ DUY THIẾT KẾ – mô phỏng người dùng bằng LLM (GroqCloud/OpenRouter)
==================================================================================
chay.bat all              # chạy TẤT CẢ từ A→Z (dừng khi hết quota → mai chạy lại là làm tiếp)

Từng bước:
chay.bat models           # xem model free đang có
chay.bat kiemtra          # thử từng model trong MODELS (.env): model nào trả JSON được
chay.bat personas         # 1a. tạo người dùng mô phỏng
chay.bat survey           # 1b. điền khảo sát          → output/1_thau_cam/khao_sat.csv
chay.bat interview        # 1c. phỏng vấn sâu          → output/1_thau_cam/phong_van/
chay.bat analyze          # 2.  xác định vấn đề        → output/2_xac_dinh_van_de/
chay.bat ideate           # 3.  lên ý tưởng            → output/3_len_y_tuong/
chay.bat concept          # 4.  góp ý concept (tuỳ chọn)→ output/4_nguyen_mau/
chay.bat test --vong 1    # 5a. test prototype V1      → output/5_thu_nghiem/
chay.bat test --vong 2    # 5b. test prototype V2
chay.bat report           # 6.  báo cáo Word + dàn ý slide → output/
chay.bat gform            # script tạo Google Form khảo sát + form test
chay.bat analyze --thuc-te   # phân tích dữ liệu thật trong data/thuc_te/
chay.bat compare             # so sánh mô phỏng vs thật

Tuỳ chọn: --mock (chạy thử không cần key, ra output_mock/) · --n 5 (chạy ít) · --lam-lai (bỏ kết quả cũ của bước đó)
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from sim import analyze, compare, concept, gform, ideate, interview, personas, report, survey, usability  # noqa: E402
from sim.llm import HetQuota, LLMClient, load_env  # noqa: E402
from sim.paths import Paths  # noqa: E402
from sim.util import load_yaml  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

LENH = ["all", "models", "kiemtra", "personas", "survey", "interview", "analyze", "ideate", "concept", "test", "report",
        "gform", "compare"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lenh", choices=LENH)
    ap.add_argument("--mock", action="store_true", help="chạy thử, không gọi API")
    ap.add_argument("--n", type=int, default=None, help="số lượng (ghi đè config)")
    ap.add_argument("--vong", type=int, default=1, choices=[1, 2], help="vòng test: 1 hoặc 2")
    ap.add_argument("--thuc-te", action="store_true", help="analyze trên dữ liệu thật")
    ap.add_argument("--khong-llm", action="store_true", help="analyze chỉ thống kê")
    ap.add_argument("--lam-lai", action="store_true", help="chạy lại bước LLM dù đã có kết quả")
    ap.add_argument("--config", default="config.yaml")
    a = ap.parse_args()

    load_env(ROOT)
    cfg = load_yaml(ROOT / a.config)
    form = load_yaml(ROOT / "form.yaml")
    guide = load_yaml(ROOT / "interview_guide.yaml")
    plan = load_yaml(ROOT / "test_plan.yaml")
    out = ROOT / ("output_mock" if a.mock else "output")
    P_ = Paths(out)
    real_dir = ROOT / "data" / "thuc_te"

    if a.lenh == "gform":
        f = out / "tao_google_form.gs"
        f.write_text(gform.build(form, plan), encoding="utf-8")
        print(f"✅ Đã tạo {f}\n   script.google.com → Dự án mới → dán toàn bộ → chọn hàm taoFormKhaoSat hoặc "
              "taoFormTest → Chạy → cấp quyền → xem link trong 'Nhật ký thực thi'.")
        return
    if a.lenh == "compare":
        compare.run(form, [P_.survey_csv], sorted(real_dir.glob("*.csv")), out / "so_sanh_mo_phong_vs_thuc_te.md",
                    out / "bieu_do_so_sanh")
        return

    needs_llm = not (a.lenh == "analyze" and a.khong_llm)
    client = LLMClient(cfg, out, mock=a.mock) if needs_llm else None

    if a.lenh == "models":
        if a.mock:
            print("(mock) không gọi API")
            return
        available = client.list_free_models(use_cache=False)
        label = "model GroqCloud" if client.provider == "groq" else "model miễn phí OpenRouter"
        print(f"\n{len(available)} {label} hiện có:")
        for m in sorted(available, key=lambda m: -m["context"]):
            print(f" {'★' if m['id'] in client.models else ' '} {m['id']:<60} ctx={m['context']}")
        print(f"\n★ = đang dùng. Đã dùng hôm nay: {client.used_today()}/{client.limit_day} request.")
        return

    if a.lenh == "kiemtra":
        print(f"\n🔎 Thử {len(client.models)} model (mỗi model 1 request)…")
        try:
            res = client.probe()
        except HetQuota as e:
            print(f"⏸️  {e}")
            return
        print()
        for m, st, t, note in res:
            print(f" {st:<7} {m:<55} {t:>4}  {note}")
        ok = [m for m, st, *_ in res if st.startswith("✅")]
        print("\n👉 Dán dòng này vào file .env để chỉ dùng model chạy được:")
        print("MODELS=" + ",".join(ok) if ok else "   (không model nào dùng được - chạy `chay.bat models` để chọn model khác)")
        print(f"\nℹ️  Request hôm nay: {client.used_today()}/{client.limit_day}")
        return

    L = a.lenh
    try:
        if L in ("personas", "all"):
            personas.run(cfg, client, P_, n=a.n)
        if L in ("survey", "all"):
            survey.run(cfg, form, client, P_, n=a.n)
        if L in ("interview", "all"):
            interview.run(cfg, guide, client, P_, n=a.n)
        if L in ("analyze", "all"):
            if a.thuc_te:
                analyze.run(cfg, form, client, P_, sorted(real_dir.glob("*.csv")),
                            analyze.interviews_from_folder(real_dir / "phong_van"), out_dir=P_.real,
                            use_llm=not a.khong_llm, redo=a.lam_lai)
            else:
                analyze.run(cfg, form, client, P_, [P_.survey_csv],
                            analyze.interviews_from_jsonl(interview.load(P_)),
                            use_llm=not a.khong_llm, redo=a.lam_lai)
        if L in ("ideate", "all"):
            ideate.run(cfg, client, P_, redo=a.lam_lai, concept=(ROOT / "concept.md").read_text(encoding="utf-8"))
        if L == "concept":
            concept.run(cfg, (ROOT / "concept.md").read_text(encoding="utf-8"), client, P_, n=a.n)
        if L == "test":
            usability.run(cfg, plan, client, P_, vong=a.vong, n=a.n, redo=a.lam_lai)
        if L == "all":
            usability.run(cfg, plan, client, P_, vong=1, n=a.n)
            usability.run(cfg, plan, client, P_, vong=2, n=a.n)
        if L in ("report", "all"):
            report.run(cfg, form, guide, plan, client, P_, ROOT, redo=a.lam_lai)
    except HetQuota as e:
        print(f"\n⏸️  {e}\n   Mọi kết quả đã được lưu. Mai chạy lại ĐÚNG lệnh này để làm tiếp "
              "(hoặc nạp $10 credit rồi đặt gioi_han_ngay: 1000 trong config.yaml).")
        sys.exit(2)
    if client and not a.mock:
        print(f"\nℹ️  Request hôm nay: {client.used_today()}/{client.limit_day}")
    print(f"📁 Kết quả trong: {out}")


if __name__ == "__main__":
    main()
