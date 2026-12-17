# TeamPulse ver1 – checklist nội dung và tài nguyên

Phạm vi: chuẩn bị Markdown, dữ liệu và prototype để nhóm sử dụng. Báo cáo Word/PDF và slide do team thực hiện, không nằm trong checklist này. Dữ liệu nghiên cứu của ver1 là mô phỏng bằng LLM; `demo_khaosat.csv` là mẫu tham chiếu từ ver2 và không gộp vào số liệu ver1.

| Bước | Tài nguyên kiểm tra | Điều kiện đạt | Trạng thái 11/11 |
|---|---|---|---|
| 1. Thấu cảm | `output/1_thau_cam/khao_sat.csv`, `ket_qua_khao_sat.md`, `phong_van/`, `bao_cao_phong_van.md` | 30 phiếu, 10 biên bản; trích dẫn đúng nguồn; lời thoại dễ hiểu | **Đạt số lượng và đối chiếu câu trích; còn duyệt giọng nói**: 6/10 câu ban đầu không khớp; đã thay, nay 10/10 khớp biên bản hiển thị. Đã làm sạch lỗi ngôn ngữ rõ nhất, còn cần đọc duyệt giọng nói |
| 2. Xác định vấn đề | `output/2_xac_dinh_van_de/xac_dinh_van_de.md`, `xac_dinh.json`, hai ảnh bản đồ | Insight, POV, HMW có bằng chứng | **Đã đối chiếu 15 dẫn chứng trong 5 chủ đề**: thay 5 dẫn chứng không khớp; cả 15 nay khớp nguồn. “3 mã” là ví dụ minh họa, chưa phải tần suất chủ đề; các insight khác cần đọc duyệt |
| 3. Lên ý tưởng | `output/3_len_y_tuong/len_y_tuong.md`, `y_tuong.json`, ma trận, storyboard | Giải pháp khớp `concept.md` và đặc tả tiến độ | **Có đầu ra** |
| 4. Prototype | `prototype/index.html`, `prototype/anh/`, `test_plan.yaml` | V1/V2 có 5 màn hình; NV1–NV3 đi được theo tiêu chí riêng | **Đạt cấu trúc; đã sửa `test_plan.yaml` để có tiêu chí riêng**: V1 không đổi người/gắn file tại M3, không gửi duyệt tại M4; chưa bấm thử trên trình duyệt |
| 5. Test mô phỏng | `output/_du_lieu_tho/test_v1.jsonl`, `test_v2.jsonl`, `output/5_thu_nghiem/` | 10 lượt/vòng; mỗi lượt 3 nhiệm vụ và 10 câu SUS; nhãn hợp lời nói | **Đạt cấu trúc; chưa đạt kết luận 100%**: mọi nhiệm vụ đều gắn nhãn “Hoàn thành”, kể cả lời kể cần hỏi; V2 có 6 thời gian 5–6 giây từ SV009/SV018 |
| 6. Bàn giao nội dung | `TAI_NGUYEN_NOI_DUNG_VER1.md` | Team tìm được nguồn, biết mục nào là dữ liệu, diễn ý, hạn chế | **Đã cập nhật** kết quả trích dẫn, giới hạn V1/V2 và chỉ số test; cần team duyệt nội dung trước khi sử dụng |

## Hai việc kiểm tra nằm ở đâu?

1. **Biên bản và trích dẫn:** Mở `output/1_thau_cam/bao_cao_phong_van.md` để xem bảng 10 câu trích dẫn. Đối chiếu từng mã SV với `output/1_thau_cam/phong_van/SVxxx.md`; nguồn tổng hợp cấu trúc nằm trong `output/2_xac_dinh_van_de/xac_dinh.json` → `tom_tat_phong_van`. Đã kiểm tra đủ 10 câu: 6 câu ban đầu không khớp (SV001, SV004, SV013, SV016, SV022, SV025); đã thay bằng đoạn khớp biên bản hiển thị. Nay 10/10 câu khớp. Đây chỉ là kiểm tra tính nhất quán giữa các file mô phỏng.
2. **NV1–NV3 và V1/V2:** Mở `prototype/index.html?v=1` rồi `?v=2` trong trình duyệt; các bước đúng nằm ở `test_plan.yaml` → `nhiem_vu`. Xem từng màn bằng `?man=M1`…`?man=M5`. Kết quả từng lượt nằm trong `output/_du_lieu_tho/test_v1.jsonl` và `test_v2.jsonl`; bản đọc nhanh ở `output/5_thu_nghiem/ket_qua_test_v1.md` và `_v2.md`. Kiểm tra nhãn `ket_qua` với `cho_vuong`/`noi_to`, nhất là chỗ mô tả được gợi ý.

## Checklist giao team

- [x] 30 khảo sát, 10 phỏng vấn, 10 test V1, 10 test V2 có file nguồn.
- [x] Có concept, đặc tả tiến độ, test plan, HTML và 12 ảnh prototype.
- [x] Đã đối chiếu đủ 10 trích dẫn; 6 câu ban đầu không khớp nguyên văn.
- [x] Đã thay 6 câu không khớp bằng câu có trong biên bản hiển thị.
- [x] Đã rà cấu trúc nhãn và sáu thời gian 5–6 giây; đánh dấu 100% là số nhãn gốc chưa được xác minh, không dùng làm kết luận khả dụng.
- [ ] Bấm thử đủ NV1–NV3 ở cả V1 và V2; kiểm tra mã nguồn đã xong nhưng Chromium không khởi động trong lần chạy tự động 11/11; công cụ trình duyệt cũng chặn URL `file:` theo chính sách. Cần người dùng mở file cục bộ và bấm thử trước khi đánh dấu đạt.
- [ ] Team chọn nguồn phù hợp và tự biên tập báo cáo/slide; không chuyển dữ liệu mô phỏng thành kết quả người thật.
