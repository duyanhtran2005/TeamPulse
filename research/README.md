# Workflow đồ án Tư duy thiết kế – mô phỏng người dùng bằng LLM miễn phí (OpenRouter)

> Lộ trình cá nhân để tự chạy thử toàn bộ pipeline: [`LO_TRINH_CA_NHAN_A_Z.md`](LO_TRINH_CA_NHAN_A_Z.md).

> Hướng dẫn đầy đủ cho người dùng: xem **HUONG_DAN.md**. File này mô tả phần kỹ thuật.

## Luồng

```
config.yaml ─┐
form.yaml ───┼─► personas ─► survey ─► interview ─► analyze ─► ideate ─► test v1 ─► test v2 ─► report
guide.yaml ──┤    (30 SV)   (CSV)     (10 .md)    (POV/HMW,   (30 ý,    (SUS,      (V2 sau     (.docx +
test_plan ───┘                                    Empathy,    SCAMPER,   Feedback   cải tiến)   dàn ý slide)
                                                  Persona,    ma trận,   Grid)
                                                  Journey)    storyboard)
```

`chay.bat all` chạy toàn bộ luồng. Mỗi bước lưu kết quả ngay, nên chạy lại là **làm tiếp** chứ không làm lại từ đầu.

| Lệnh | Lượt gọi LLM |
|---|---|
| personas (30 người, 5 người/lượt) | 6 |
| survey | 30 |
| interview | 10 |
| analyze | 2 |
| ideate | 2 |
| test v1 + v2 (10 người × 2 + 2 tổng hợp) | 22 |
| report | 1 |
| **all** | **khoảng 73 lượt** (+ vài lượt thử lại) |
| concept (tuỳ chọn) | 10 |

**Quota free của OpenRouter:**
- Khoảng 20 lượt/phút và 50 lượt/ngày.
- Nạp từ 10 USD credit thì lên 1.000 lượt/ngày.
- Hết quota thì công cụ tự dừng, giữ nguyên kết quả. Hôm sau chạy lại đúng lệnh cũ là làm tiếp.

## Tuỳ chọn

| Tuỳ chọn | Tác dụng |
|---|---|
| `--mock` | Chạy không cần key, dữ liệu giả, ghi vào `output_mock/` |
| `--n 5` | Giảm số lượng để chạy thử nhanh |
| `--lam-lai` | Chạy lại các bước analyze, ideate, test, report dù đã có kết quả |
| `--vong 1` hoặc `--vong 2` | Chọn vòng test |
| `analyze --thuc-te` | Phân tích dữ liệu thật trong `data/thuc_te/` |
| `compare` | So sánh dữ liệu mô phỏng với dữ liệu thật |

## Cấu trúc code

| Thành phần | Vai trò |
|---|---|
| `sim/llm.py` | Client OpenRouter: tự tìm model `:free`, xoay vòng 3–4 model, chờ khi bị 429, nhớ model lỗi trong ngày, đếm quota |
| `sim/personas.py` | Code bốc đặc điểm theo phân bố trong config, LLM viết thêm chi tiết; prompt nhập vai "người thật" |
| `sim/survey.py`, `interview.py`, `usability.py`, `concept.py` | Các bước nhập vai |
| `sim/analyze.py`, `ideate.py` | Tổng hợp theo khung trong slide Buổi 3–4 và vẽ biểu đồ PNG |
| `sim/report.py` | Ráp báo cáo bằng python-docx: bìa, mục lục, 8 chương, phụ lục, đánh số hình/bảng |
| `sim/gform.py` | Sinh Google Apps Script tạo form khảo sát và form test |
| `prototype/index.html` | Prototype TeamPulse bấm được |

**Các chế độ xem prototype:**
- `?v=1`: V1 wireframe.
- `?v=2`: V2 mockup.
- `?xem=tat_ca`: xem tất cả màn hình cạnh nhau.
- `?man=M3`: chỉ hiện 1 màn hình, dùng để chụp ảnh.
