# TeamPulse – Hướng dẫn sử dụng bộ tài liệu bàn giao

**Đề tài:** Minh bạch đóng góp và chia việc trong đồ án nhóm của sinh viên  
**Sản phẩm:** TeamPulse – *“Công sức tự lên tiếng – không ai phải 'tố' ai.”*

Thư mục này chứa toàn bộ tài liệu, dữ liệu, hình ảnh và nguyên mẫu của đồ án **TeamPulse** theo quy trình 5 bước Design Thinking. Thành viên nhóm dùng file này làm bản đồ tra cứu nhanh để biết cần mở file nào, đọc mục nào và nộp lại sản phẩm gì.

---

## 1. Cấu trúc thư mục

```text
BAN GIAO/
├── README.md                          # File này: hướng dẫn sử dụng thư mục & phân công tài liệu
├── PROJECT.md                         # Nội dung tổng hợp 5 bước, 30 phiếu khảo sát & 10 biên bản phỏng vấn
├── SPEC.md                            # Đặc tả hoạt động, máy trạng thái, xử lý ngoại lệ & riêng tư
├── form.yaml                          # Cấu trúc 13 câu hỏi khảo sát
├── interview_guide.yaml               # Kịch bản phỏng vấn sâu 6 phần
├── test_plan.yaml                     # Kịch bản thử nghiệm prototype (M1–M5, NV1–NV3)
└── output/
    ├── 1_thau_cam/
    │   ├── khao_sat.csv               # Bảng dữ liệu khảo sát 30 sinh viên
    │   └── bieu_do/                   # 11 biểu đồ khảo sát (q1.png – q11.png)
    ├── 2_xac_dinh_van_de/
    │   ├── empathy_map.png            # Sơ đồ Empathy Map
    │   └── journey_map.png            # Sơ đồ Journey Map
    ├── 3_len_y_tuong/
    │   ├── ma_tran_y_tuong.png        # Ma trận Mong muốn × Khả thi
    │   └── storyboard.png             # Storyboard 6 khung
    ├── 4_prototype/
    │   ├── index.html                 # Prototype bấm được (V1 wireframe & V2 mockup)
    │   └── anh/                       # 12 ảnh chụp màn hình V1 & V2 (M1–M5 và tổng quan)
    └── 5_thu_nghiem/
        ├── ket_qua_test_v1.csv        # Kết quả thử nghiệm chi tiết V1 (10 người)
        ├── ket_qua_test_v2.csv        # Kết quả thử nghiệm chi tiết V2 (10 người)
        ├── bieu_do_test_v1.png        # Biểu đồ thử nghiệm V1
        ├── bieu_do_test_v2.png        # Biểu đồ thử nghiệm V2
        └── so_sanh_v1_v2.png          # Biểu đồ so sánh SUS V1 vs V2
```

---

## 2. Hướng dẫn theo từng vai trò trong nhóm

Lịch hoàn thiện từ **27/11 đến 01/12/2026**. Mọi đầu ra tải lên thư mục chung và cập nhật trạng thái/link trên bảng phân công của nhóm.

| Thành viên | Nhiệm vụ chính | File & mục cần mở | Sản phẩm bàn giao cho Duy | Hạn nộp |
|---|---|---|---|---|
| **Khánh** | Rà số liệu, câu trích & dựng trọn bộ slide (11–12 trang) | • [PROJECT.md](PROJECT.md) (Mục 1, 3, 4, 6, 7, 8, 11, 12)<br>• [khao_sat.csv](output/1_thau_cam/khao_sat.csv), [ket_qua_test_v1.csv](output/5_thu_nghiem/ket_qua_test_v1.csv), [ket_qua_test_v2.csv](output/5_thu_nghiem/ket_qua_test_v2.csv)<br>• Ảnh biểu đồ `output/` & ảnh `M1–M5` từ Khoa | Bảng đối chiếu số liệu/câu trích + Bộ slide 11–12 trang (`.pptx`/Slides/Canva) bám *Tuyến kể chuyện 9 câu hỏi* + bản sửa sau tập thử | **28/11**, **30/11** & **01/12** |
| **Khoa** | Chốt prototype trên công cụ thiết kế (Figma/Penpot/Canva) | • [output/4_prototype/index.html](output/4_prototype/index.html) & `output/4_prototype/anh/`<br>• [test_plan.yaml](test_plan.yaml) (5 màn hình M1–M5, NV1–NV3)<br>• [PROJECT.md](PROJECT.md#prototype) (Mục 10) & [SPEC.md](SPEC.md) (Mục 1–4, 6) | Link prototype bấm thử + bộ ảnh màn hình `M1–M5` (`.png`) | **29/11** |
| **Tiên** | Viết Phần 1 báo cáo (Mở đầu, Bước 1–2) & gom kịch bản nói 10 phút | • [PROJECT.md](PROJECT.md) (Mục 1–8: Khảo sát, Phỏng vấn, Xác định vấn đề)<br>• Ảnh `output/1_thau_cam/bieu_do/` & `output/2_xac_dinh_van_de/`<br>• Slide của Khánh & [SPEC.md](SPEC.md) (Mục 17) | Bản thảo Phần 1 báo cáo (`.docx`/Google Docs) + Kịch bản lời nói 10 phút cho cả 6 người & bấm giờ tập thử | **29/11** & **01/12** |
| **Trang** | Viết Phần 2 báo cáo (Bước 3–5, Kết luận), ráp & xuất Word/PDF cuối | • [PROJECT.md](PROJECT.md) (Mục 9–12: Lên ý tưởng, Nguyên mẫu, Thử nghiệm)<br>• [SPEC.md](SPEC.md) (Mục 1–4 & 17)<br>• Ảnh `output/3_len_y_tuong/`, `output/4_prototype/anh/` (từ Khoa), `output/5_thu_nghiem/` | Bản thảo Phần 2 báo cáo → Ráp phần Tiên & Trang, sửa góp ý & xuất bản cuối (`.docx` + `.pdf`) | **29/11** & **01/12** |
| **Dũng** | Kiểm tra luồng, quay video demo & chuẩn bị phản biện | • [output/4_prototype/index.html](output/4_prototype/index.html) (hoặc link Figma của Khoa sau 29/11)<br>• [test_plan.yaml](test_plan.yaml) (NV1–NV3)<br>• [SPEC.md](SPEC.md) (đặc biệt Mục 8, 11, 13, 17 để đón câu hỏi khó) | Biên bản kiểm tra luồng + video demo `.mp4` (60–90 giây) + bộ câu hỏi phản biện | **30/11** |
| **Duy** | Nhóm trưởng, duyệt và chốt bộ nộp | • Toàn bộ thư mục `BAN GIAO/` + sản phẩm của 5 thành viên | Nội dung chốt & thư mục nộp cuối cùng | **27/11** & **01/12** |

---

## 3. Cách mở nhanh Prototype HTML

Mở trực tiếp [output/4_prototype/index.html](output/4_prototype/index.html) bằng trình duyệt (Chrome/Edge). Có thể thêm tham số vào cuối đường dẫn để chuyển chế độ:

- `?v=1` — Xem bản **V1 wireframe** (đen trắng, menu hamburger).
- `?v=2` — Xem bản **V2 mockup** (có màu, thanh điều hướng dưới, nút rõ hơn).
- `?xem=tat_ca` — Xem cùng lúc cả 5 màn hình M1–M5.
- `?man=M3` — Chỉ hiện 1 màn hình bất kỳ (`M1` đến `M5`) để chụp ảnh.

---

## 4. Lưu ý nhanh khi sử dụng tài liệu

1. **Cách đọc [PROJECT.md](PROJECT.md) và [SPEC.md](SPEC.md) cho đỡ mất thời gian:**
   - Cần viết báo cáo / dựng slide theo 5 bước → đọc [PROJECT.md](PROJECT.md) (có mục lục bấm nhảy thẳng tới từng phần, đủ 30 phiếu khảo sát và 10 biên bản phỏng vấn).
   - Cần giải thích quy tắc hoạt động, tính tiến độ, file chung, riêng tư hoặc chuẩn bị trả lời phản biện → tra cứu trong [SPEC.md](SPEC.md) (Mục 1–4 & 17 là phần cốt lõi; Mục 10–11 & 16 là phần kỹ thuật tra cứu khi cần).
2. **Phối hợp hạn nộp sát ngày (29/11 – 30/11):**
   - **Tiên** (Phần 1) và **Trang** (Phần 2) viết song song báo cáo; Trang ghép trước ảnh sẵn trong `output/4_prototype/anh/`, sau đó chỉ thay bộ ảnh `M1–M5` mới của **Khoa** vào ngày 29/11.
   - **Dũng** dùng link prototype mới của **Khoa** để quay demo; nếu cần kiểm tra luồng sớm từ 28/11 thì có thể chạy thử trước trên [output/4_prototype/index.html](output/4_prototype/index.html).
   - **Thuyết trình 10 phút:** Cả 6 thành viên đều lên trình bày phần mình phụ trách (nhóm tự phân bổ chi tiết lượt nói khi tập dượt cùng **Tiên**).
3. **Thống nhất thuật ngữ & phạm vi khi trình bày:**
   - Nhấn mạnh nguyên tắc cốt lõi của TeamPulse: **Hoạt động file/GitHub ≠ Hoàn thành** — nhiệm vụ chỉ cộng vào tiến độ sau khi người phụ trách gửi duyệt và thành viên khác xác nhận.
   - Không nói quá phạm vi MVP (TeamPulse chỉ đọc metadata *ai sửa file nào, lúc nào*, không đọc nội dung file hay tin nhắn nhóm, không xếp hạng thành viên).
