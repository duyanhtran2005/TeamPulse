# TeamPulse ver1 – kế hoạch hoàn tất bản mô phỏng một người chạy (07/11/2026)

## Phạm vi chốt

`ver1_simulator` là thí nghiệm Tư duy thiết kế dùng LLM để mô phỏng toàn bộ người tham gia và phản hồi. Persona, khảo sát, phỏng vấn, usability test V1/V2 và phần tổng hợp đều chạy từ code/API. Một người vận hành toàn tuyến.

`demo_khaosat.csv` là mẫu tham chiếu từ ver2. Không nhập file này vào `output/1_thau_cam/`, không gộp vào 30 phiếu mô phỏng và không dùng nó làm điều kiện hoàn tất ver1. Nếu so sánh sau này, đặt ở nhánh phân tích riêng và chỉ ghép các câu hỏi tương đương về ý nghĩa.

Nội dung hội thoại mô phỏng cần tự nhiên, không có câu kiểu “tôi là AI”, mẩu JSON, tên model, `[mock]` hoặc văn bản bị cắt. Bản báo cáo và slide phải ghi rõ phương pháp là **mô phỏng bằng LLM**; không mô tả 10 biên bản và 20 lượt test là sự kiện phỏng vấn/thử nghiệm với người thật.

## Kiểm kê hiện tại

| Bước | Có sẵn | Còn thiếu hoặc cần sửa |
|---|---|---|
| Thấu cảm | 30 persona, 30 phiếu khảo sát LLM, 10 biên bản phỏng vấn LLM; JSONL hợp lệ | Kiểm tra nhất quán giữa persona–phiếu–hội thoại; làm sạch câu lẫn ngoại ngữ, vai trò và thời lượng giả định |
| Xác định vấn đề | `xac_dinh.json`, Markdown, Empathy/Journey PNG | Kiểm tra mọi insight/quote có nguồn trong dữ liệu mô phỏng, số đếm đúng |
| Lên ý tưởng | `y_tuong.json`, 30 ý, ma trận, storyboard | Kiểm tra giải pháp bám concept và quy tắc tiến độ, không tự thêm tính năng đọc tin nhắn/xếp hạng |
| Nguyên mẫu | HTML bấm được và 12 ảnh V1/V2 | Chưa có bằng chứng dùng Figma/Penpot/Canva; `test_plan.yaml` còn placeholder link |
| Thử nghiệm mô phỏng | 10 bản ghi V1, 10 bản ghi V2, tổng hợp và biểu đồ | LLM chưa kiểm định/làm sạch `output/` thật; nhãn 100% hoàn thành mâu thuẫn vài lời nói; thời gian 5–6 giây cần chú thích hoặc gắn cờ |
| Báo cáo | Word/dàn ý slide chỉ có trong `output_mock/` | `output/` chưa có Word/slide; chưa có PDF/PPTX; bìa chưa điền tên/MSSV/lớp; code báo cáo đang viết như đã khảo sát/phỏng vấn người thật |
| API | `.env` có tên biến Groq/OpenRouter | Chưa probe API trong lần kiểm kê này; giữ kín giá trị key |

## Đường găng triển khai

1. **Sửa cách ghi phương pháp trong báo cáo trước khi chạy report.** Chương thấu cảm, thử nghiệm, bảng quy trình, slide và lời thuyết trình phải gọi đúng là persona/phiếu/phỏng vấn/test *mô phỏng*. Giữ số lượng 30/10/10+10 nhưng ghi rõ đây là lượt giả lập. Phần hạn chế nêu không có quan sát hành vi thật, SUS mô phỏng không đo usability người thật. Không sửa số liệu để tạo kết luận đẹp.
2. **Tạo bước kiểm định tự động cho dữ liệu đã sinh.** Đọc JSONL hiện có, đối chiếu mã persona, đủ trường, 13 câu khảo sát, 10 phỏng vấn, 3 nhiệm vụ và 10 câu SUS mỗi lượt test. Quét câu lộ kỹ thuật, ngoại ngữ lạc chỗ, câu vô nghĩa, quote không có nguồn, số đếm không khớp. LLM chỉ biên tập trường chữ hoặc đề xuất nhãn kèm bằng chứng; code tính lại mọi thống kê từ dữ liệu gốc. Lưu lỗi/điều chỉnh thành log riêng. Không xóa hoặc sinh lại hàng loạt 30+10 bản ghi đã có.
3. **Xử lý mâu thuẫn usability.** Nếu lời nói cho thấy cần hướng dẫn mà nhãn là “Hoàn thành”, gắn cờ để sửa nhãn có căn cứ hoặc ghi giới hạn trong kết luận. Tách tỉ lệ tự hoàn thành khỏi tỉ lệ hoàn thành có gợi ý. Nêu rõ V2 tăng SUS 31,25 → 56,75 nhưng vẫn dưới mốc tham khảo 68; hai thời gian 5–6 giây là ngoại lệ của mô phỏng.
4. **Tạo báo cáo và tài liệu trình bày thật.** Chạy GroqCloud trên output hiện có: kiểm định test V1/V2, viết mở đầu/kết luận, xuất Word và dàn ý. Không chạy `all --lam-lai` vì các bước sinh dữ liệu đã đủ. Sau đó xuất PDF và slide 10 phút từ cùng số liệu. Kiểm tra 15–20 trang, ảnh, mục lục, placeholder, thuật ngữ và tính nhất quán giữa Word–slide.
5. **Hoàn thiện bước nguyên mẫu.** Dùng HTML/ảnh có sẵn để tạo bản trên Figma/Penpot/Canva, lưu link/ảnh chứng minh công cụ và thay placeholder trong `test_plan.yaml`. Đối chiếu NV1–NV3 ở V1/V2. Nếu công cụ thiết kế tự động không khả dụng, đây là thao tác ngoài pipeline cần báo rõ; không ghi rằng đã làm khi mới có HTML.
6. **Khóa bản cuối.** Tạo thư mục nộp riêng chứa Word/PDF, slide, link prototype, ảnh chính và phụ lục nguồn mô phỏng. Chạy kiểm tra tự động một lần cuối. Không đưa `output_mock/`, key hoặc file debug vào bản nộp.

## Thứ tự thực hiện nhanh nhất

| Ưu tiên | Việc | Điều kiện xong |
|---|---|---|
| P0 | Sửa lời văn báo cáo để nhận diện mô phỏng | Không còn câu khẳng định đã phỏng vấn/test người thật |
| P0 | Kiểm định dữ liệu và đối chiếu số liệu | Mọi chỉ số tái tính được từ JSONL; lỗi được ghi log |
| P1 | Chạy `report` bằng Groq trên output thật | Có DOCX và dàn ý slide trong `output/` |
| P1 | Hoàn thiện công cụ nguyên mẫu | Có link hoặc file Figma/Penpot/Canva khớp HTML/test plan |
| P1 | Tạo PDF và slide | 15–20 trang, bài nói 10 phút, không placeholder |
| P2 | So sánh với `demo_khaosat.csv` | Chỉ làm nếu còn thời gian; phân tích tách riêng, không gộp dữ liệu |

## Dữ liệu cần từ người vận hành

Họ tên, MSSV, lớp và hạn nộp cụ thể để chốt bìa/lịch. Những việc kỹ thuật và kiểm định còn lại có thể làm trước.
