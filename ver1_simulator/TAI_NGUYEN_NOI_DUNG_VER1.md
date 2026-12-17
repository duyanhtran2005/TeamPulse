# TeamPulse ver1 – nội dung và nguồn bàn giao

## Cách dùng

Đây là bộ dữ liệu thực hành quy trình Tư duy thiết kế bằng LLM. Team có thể lấy cấu trúc, concept, prototype và các vấn đề phát hiện làm tài liệu tham khảo. Nếu dùng số liệu hoặc câu nói từ ver1, cần ghi nguồn là mô phỏng. `demo_khaosat.csv` là mẫu người thật từ ver2, không thuộc các tỷ lệ của ver1.

## Luồng nội dung 5 bước

| Bước | Kết quả chính | File nguồn |
|---|---|---|
| Thấu cảm | 30 phiếu khảo sát, 10 cuộc phỏng vấn mô phỏng | `output/1_thau_cam/khao_sat.csv`, `ket_qua_khao_sat.md`, `phong_van/`, `bao_cao_phong_van.md` |
| Xác định vấn đề | Affinity, insight, POV, 3 HMW, Empathy Map, Journey Map | `output/2_xac_dinh_van_de/xac_dinh_van_de.md`, `xac_dinh.json`, PNG |
| Lên ý tưởng | 30 ý tưởng, SCAMPER, ma trận chọn giải pháp TeamPulse, storyboard | `output/3_len_y_tuong/len_y_tuong.md`, `y_tuong.json`, PNG |
| Nguyên mẫu | 5 màn hình TeamPulse, V1 wireframe và V2 mockup | `prototype/index.html`, `prototype/anh/`, `test_plan.yaml` |
| Thử nghiệm | 10 lượt V1 và 10 lượt V2; SUS 31,25 → 56,75 | `output/5_thu_nghiem/ket_qua_test_v1.md`, `_v2.md`, JSON/CSV/PNG |

## Concept cần giữ thống nhất

TeamPulse liên kết nhiệm vụ với file Drive hoặc GitHub và ghi nhận dấu vết hoạt động. Hoạt động file chỉ là bằng chứng đang làm; nhiệm vụ hoàn thành sau khi người làm gửi duyệt và thành viên khác xác nhận. Tiến độ nhóm chỉ tính việc đã xác nhận. Có cách thêm bằng chứng ngoài máy tính và cơ chế phản hồi khi không đồng ý. Không đọc tin nhắn nhóm, không xếp hạng thành viên theo số commit. Nguồn chuẩn: `../TEAM_PULSE_DAC_TA_HOAT_DONG.md` và `concept.md`.

## Chỉ số có thể trích từ nguồn mô phỏng

- Khảo sát: 30 phiếu; 17/30 chọn mức 4–5 ở câu thường phải làm thay (57%); 1/30 chọn mức 4–5 ở câu hài lòng chia việc (3%). Xem `output/1_thau_cam/ket_qua_khao_sat.md` và CSV để đối chiếu.
- Test: V1 SUS trung bình 31,25; V2 56,75, tăng 25,5 điểm. V2 tốt hơn V1 trong mô phỏng nhưng chưa đạt mốc tham khảo 68.
- Cả V1/V2 có 30/30 nhãn nhiệm vụ “Hoàn thành”, nhưng đây là nhãn do mô hình sinh; một số lời kể cần hỏi/gợi ý. V1 không hỗ trợ trọn NV1/NV2 như mô tả chung. Không dùng 100% làm tỷ lệ hoàn thành đã kiểm chứng. SV009 và SV018 ở V2 có tổng cộng sáu thời gian 5–6 giây.

## Cảnh báo nguồn trích dẫn

Đã đối chiếu đủ 10 câu trong `bao_cao_phong_van.md`: ban đầu 6 câu không khớp, nay cả 10 câu đều khớp văn bản trong `phong_van/SVxxx.md`. Đây là đối chiếu nội bộ giữa các đầu ra mô phỏng, không xác minh lời nói của sinh viên thật. JSONL gốc được giữ nguyên trong `output/_du_lieu_tho/`.

## Cách kiểm tra prototype

Mở `prototype/index.html?v=1` và `prototype/index.html?v=2`. Đi theo `test_plan.yaml`: NV1 chia việc và gắn file; NV2 xem hoạt động rồi gửi duyệt; NV3 thêm bằng chứng và gửi nhóm xác nhận. `prototype/index.html?xem=tat_ca` hiển thị 5 màn hình cùng lúc. HTML là prototype cục bộ; chưa có link Figma/Penpot/Canva trong `test_plan.yaml`. Đã kiểm tra mã nguồn: V1 không cho đổi người/gắn file tại M3 và không có gửi duyệt tại M4. Kiểm thử Chromium tự động ngày 11/11 không khởi động; công cụ trình duyệt chặn URL `file:` theo chính sách. Chưa xác nhận bằng thao tác bấm; người dùng cần mở file cục bộ để thử.
