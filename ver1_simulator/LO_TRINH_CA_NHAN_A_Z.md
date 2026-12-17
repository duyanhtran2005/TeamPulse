# TeamPulse ver1 – Lộ trình cá nhân A–Z

> Dành cho một mình bạn chạy thử toàn bộ quy trình Tư duy thiết kế bằng LLM/OpenRouter. Mọi khảo sát, phỏng vấn và usability test trong phiên bản này là **dữ liệu mô phỏng**, không dùng như bằng chứng người tham gia thật.

## 1. Mục tiêu của ver1

Ver1 giúp bạn tự luyện toàn bộ quy trình:

```text
Chuẩn bị
→ Thấu cảm mô phỏng
→ Xác định vấn đề
→ Lên ý tưởng
→ Prototype V1/V2
→ Test mô phỏng V1/V2
→ Báo cáo và slide
```

Bạn vừa là người vận hành pipeline, vừa là người kiểm tra chất lượng. LLM tạo dữ liệu và bản nháp; bạn chịu trách nhiệm đọc, sửa và quyết định.

## 2. Trạng thái hiện tại

| Hạng mục | Trạng thái |
|---|---|
| Persona mô phỏng | ✅ 30/30 |
| Khảo sát mô phỏng | ✅ 30/30, có CSV và biểu đồ |
| Phỏng vấn mô phỏng | ✅ 10/10 biên bản |
| Tổng hợp phỏng vấn | ⚠️ Mới có khung |
| Xác định vấn đề | ❌ `xac_dinh.json` chưa đủ POV/HMW/Persona/Empathy/Journey |
| Lên ý tưởng | ⏳ Chưa chạy |
| Prototype HTML và ảnh | ✅ Có V1/V2; chưa có Figma |
| Test mô phỏng V1/V2 | ⏳ Chưa chạy |
| Báo cáo Word và slide | ⏳ Chưa tạo |

Không chạy lại `personas`, `survey` hoặc `interview`; dữ liệu đã đủ và chạy lại sẽ tốn quota.

## 3. Pipeline cá nhân từng bước

### Bước 0 – Chuẩn bị

Đọc các file sau:

- `concept.md`: concept TeamPulse đã duyệt.
- `../TEAM_PULSE_DAC_TA_HOAT_DONG.md`: quy tắc hoạt động và edge case.
- `test_plan.yaml`: 5 màn hình và 3 nhiệm vụ test.
- `HUONG_DAN.md`: cách chạy kỹ thuật.

Kiểm tra model nếu cần:

```powershell
cd Z:\Nam4\TuDuyThietKe\DoAn_TDTK\ver1_simulator
.\chay.bat kiemtra
```

Lệnh này có gọi API. Nếu danh sách model đang dùng vẫn hoạt động, có thể bỏ qua để tiết kiệm lượt.

### Bước 1 – Kiểm tra dữ liệu Thấu cảm đã có

Bạn không cần sinh thêm dữ liệu. Hãy đọc:

- `output/1_thau_cam/khao_sat.csv` và `ket_qua_khao_sat.md`.
- 10 file trong `output/1_thau_cam/phong_van/`.
- Chọn 4–6 số liệu quan trọng.
- Với mỗi phỏng vấn, ghi lại vấn đề, nhu cầu và một trích dẫn đáng dùng.
- Đánh dấu câu trả lời lặp, vô lý hoặc có dấu hiệu máy móc.

**Điều kiện đi tiếp:** bạn hiểu dữ liệu nguồn và không phụ thuộc hoàn toàn vào bản tổng hợp của LLM.

### Bước 2 – Chạy Xác định vấn đề

```powershell
.\chay.bat analyze
```

Sau khi chạy, kiểm tra:

- `output/2_xac_dinh_van_de/xac_dinh.json` có `pov`, ít nhất 3 `hmw`, 2 `personas`, `empathy_map`, `journey_map`.
- Insight có bằng chứng từ khảo sát hoặc phỏng vấn.
- POV đúng cấu trúc `User + Need + Insight`.
- HMW đủ mở để tạo nhiều giải pháp nhưng vẫn bám vấn đề.
- `bao_cao_phong_van.md` đã có nội dung, không còn bảng trống.

Nếu kết quả chưa đạt, sửa dữ liệu tổng hợp bằng tay hoặc chạy lại riêng bước này với `--lam-lai`. Không chạy `all` chỉ để sửa Analyze.

### Bước 3 – Chạy Lên ý tưởng

Chỉ chạy sau khi bạn đã chấp nhận POV/HMW:

```powershell
.\chay.bat ideate
```

Kiểm tra:

- Có brainstorm, SCAMPER, ý tưởng đảo ngược, ma trận và storyboard.
- `giai_phap.ten` là `TeamPulse`.
- Giải pháp khớp `concept.md` và đặc tả chung.
- Có lập luận vì sao TeamPulse được chọn, không viết như đã chọn sẵn mà thiếu quá trình.

### Bước 4 – Hoàn thiện prototype

- Mở `prototype/index.html` và tự đi đủ NV1–NV3 ở V1 và V2.
- Đối chiếu nội dung với `test_plan.yaml`.
- Dựng lại trên Figma/Penpot/Canva để đáp ứng yêu cầu môn.
- Thay link prototype trong `test_plan.yaml`.
- Nếu sửa luồng hoặc nội dung, cập nhật ảnh trong `prototype/anh/`.

### Bước 5 – Chạy test mô phỏng V1

```powershell
.\chay.bat test --vong 1
```

Đọc kết quả từng người và tổng hợp:

- Tỷ lệ hoàn thành 3 nhiệm vụ.
- Số người cần gợi ý/thất bại.
- Thời gian trung bình.
- SUS trung bình.
- Feedback Capture Grid.
- Các vấn đề chính và mức độ nghiêm trọng.

Từ kết quả V1, lập bảng `Vấn đề → thay đổi dự kiến ở V2`.

### Bước 6 – Chốt V2 và test lại

Đảm bảo V2 thực sự phản ánh các thay đổi đã nêu, rồi chạy:

```powershell
.\chay.bat test --vong 2
```

So sánh V1–V2 trung thực. Nếu V2 không tốt hơn, giữ nguyên kết quả và giải thích nguyên nhân; không sửa số liệu để tạo câu chuyện đẹp.

### Bước 7 – Tạo báo cáo và slide

Điền thông tin cá nhân trong `config.yaml`, sau đó chạy:

```powershell
.\chay.bat report
```

Kiểm tra bản sinh ra:

- Không còn `[mock]`, `[Chèn ...]` hoặc placeholder thông tin cá nhân.
- Ghi rõ nghiên cứu của ver1 là mô phỏng bằng LLM/OpenRouter.
- Số liệu trong Word khớp CSV/JSON.
- Hình đúng chú thích và không bị mờ/cắt.
- Báo cáo đạt mục tiêu 15–20 trang; cập nhật mục lục trong Word.
- Dàn ý có 12 slide và vừa bài nói 10 phút.

### Bước 8 – Hoàn thiện bản trình bày

- Làm slide trên PowerPoint/Canva/Google Slides từ dàn ý.
- Quay video demo prototype 60–90 giây.
- Tập nói ít nhất hai lượt có bấm giờ.
- Chuẩn bị trả lời về tính riêng tư, cách tính tiến độ, file chung và giới hạn dữ liệu mô phỏng.

## 4. Thứ tự lệnh từ trạng thái hiện tại

```powershell
cd Z:\Nam4\TuDuyThietKe\DoAn_TDTK\ver1_simulator
.\chay.bat analyze
# Dừng, đọc và sửa kết quả
.\chay.bat ideate
# Dừng, đọc và sửa kết quả
.\chay.bat test --vong 1
# Dừng, chốt thay đổi V2
.\chay.bat test --vong 2
# Dừng, kiểm tra so sánh
.\chay.bat report
```

## 5. Lịch cá nhân gợi ý

| Buổi | Việc chính | Đầu ra phải chốt |
|---|---|---|
| 1 | Đọc dữ liệu nguồn, chạy Analyze | Insight, POV, 3 HMW, Persona/Journey |
| 2 | Chạy Ideate, đọc và sửa | Ma trận chọn ý tưởng, TeamPulse, storyboard |
| 3 | Rà prototype, dựng Figma V1/V2 | Link prototype và ảnh hoàn chỉnh |
| 4 | Test V1, phân tích vấn đề | Bảng vấn đề V1 → thay đổi V2 |
| 5 | Test V2, so sánh | SUS, tỷ lệ hoàn thành, bài học V1→V2 |
| 6 | Tạo và biên tập báo cáo | Word/PDF 15–20 trang |
| 7 | Slide, video và tập nói | 12 slide, video 60–90 giây, bài nói 10 phút |

## 6. Nguyên tắc không trộn với ver2

- Không chuyển CSV, biên bản hoặc kết quả test mô phỏng sang `ver2_realhuman/nghien_cuu/`.
- Không gọi persona mô phỏng là sinh viên thật.
- Có thể dùng ver1 để thử form, luồng phân tích, prototype và cách trình bày trước khi nhóm ver2 làm thật.
- Kết luận của ver2 phải dựa trên dữ liệu người thật, kể cả khi khác với ver1.
