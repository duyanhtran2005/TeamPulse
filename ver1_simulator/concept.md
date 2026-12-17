# Concept đã duyệt – TeamPulse

**Slogan:** Công sức tự lên tiếng – không ai phải "tố" ai.

## Vấn đề (dựa trên 30 phiếu khảo sát + 10 phỏng vấn)
- Gần như ai cũng gặp thành viên không làm hoặc làm trễ, và đa số thấy **khó chứng minh mức đóng góp** khi chấm điểm.
- Rất ngại báo giảng viên (trung bình hơn 4/5). Gần như không ai dám nhắc trong group chung, nên thường **im lặng làm thay**.
- Chỉ khoảng 1/6 số người đồng ý cho công cụ đọc tin nhắn nhóm. Ngược lại, phần lớn đồng ý cho xem **lịch sử chỉnh sửa Google Docs/Drive** và nhiều người đồng ý cho xem **commit GitHub**.
- Có người rất ghét bị trưởng nhóm bắt **check-in tiến độ hằng ngày**, vì họ còn đi làm thêm, đi xe xa.

**POV:** Sinh viên hay phải gánh việc trong đồ án nhóm cần được ghi nhận công sức công bằng mà không phải tự đi nhắc hay "tố" bạn, bởi vì với họ giữ hòa khí nhóm quan trọng hơn cãi nhau về điểm. Vì vậy họ chọn im lặng làm thay rồi ôm bực bội đến cuối kỳ.

**HMW:** Làm thế nào để bằng chứng đóng góp tự xuất hiện, để không ai phải là người lên tiếng một mình?

**Mâu thuẫn cần giải:**
- Muốn công bằng, nhưng sợ mất lòng.
- Muốn có bằng chứng, nhưng ghét bị theo dõi hay check-in hằng ngày.

## Cách hoạt động
1. **Tạo nhóm và chia việc trong 3 phút.** Trưởng nhóm dán đề bài. AI gợi ý danh sách việc, người làm và hạn chót, cả nhóm sửa rồi chốt. Mỗi việc **gắn với một file, thư mục Google Drive hoặc nhánh GitHub**.
2. **Tự ghi nhận, không cần khai báo.** TeamPulse chỉ đọc *ai sửa file nào, lúc nào* trên Drive và GitHub. Nó không đọc nội dung file, không đọc tin nhắn Zalo, và không bắt ai check-in.
   - Một hoạt động chỉ chứng minh người đó đã tác động vào file, **không chứng minh phần việc đã hoàn thành hoặc đạt chất lượng**.
   - Người phụ trách gửi việc sang “Sẵn sàng duyệt”; một thành viên khác xác nhận thì nhiệm vụ mới được tính vào tiến độ hoàn thành.
   - Với file chung, nhóm có thể ghi phạm vi như “Chương 2” hoặc “sheet Chi phí”, nhưng MVP không tự đọc nội dung để kiểm tra phạm vi đó.
3. **Bot nhắc thay bạn bè.** Trước hạn 2 ngày và 1 ngày, bot nhắn **riêng** cho người phụ trách. Nếu việc bị trễ, bảng nhóm chỉ hiện trạng thái "trễ", không kèm bình luận hay xếp hạng.
4. **Bảng "Sức khỏe nhóm"** cho thấy tiến độ chung (xanh/vàng/đỏ) và việc sắp đến hạn của cả nhóm.
   - Phần trăm tiến độ tính từ các nhiệm vụ đã được xác nhận, không tính từ số lần sửa file, số commit hoặc số dòng code.
5. **Bảng đóng góp cuối kỳ.** Mỗi người xem phần của mình trước và bổ sung những bằng chứng không có dấu vết trên máy (thuyết trình, đi họp, liên hệ thầy). Sau đó cả nhóm cùng xác nhận rồi xuất PDF nộp giảng viên. Ai không đồng ý có thể đánh dấu **ẩn danh**, và giảng viên sẽ xem riêng trường hợp đó.

## Cố ý KHÔNG làm
- Không đọc tin nhắn nhóm.
- Không tự chấm điểm theo số dòng code hay số commit, vì những con số này dễ bị gian lận và không phản ánh chất lượng.
- Không xếp hạng thành viên.
- Không check-in hằng ngày.
- Không bắt cài app mới. Bản web dùng trên điện thoại, đăng nhập bằng Google.

## Khác Trello/Notion ở chỗ nào
- Trello/Notion bắt mọi người **tự cập nhật**. TeamPulse **tự ghi nhận** từ file thật.
- TeamPulse tạo ra một **bảng đóng góp mà cả nhóm đã cùng xác nhận**, để nộp cho giảng viên.

## Công nghệ
- Google Drive Activity API và GitHub API (chỉ đọc thông tin ai sửa, lúc nào).
- LLM để tách việc từ đề bài.
- Web app dùng trên điện thoại.
- Nhắc việc qua email, Zalo hoặc thông báo trình duyệt.

## Mô hình kinh doanh
- Miễn phí cho sinh viên.
- Giảng viên và khoa trả phí cho bảng theo dõi nhiều nhóm cùng lúc, tích hợp Moodle.

## Rủi ro và cách giảm
| Rủi ro | Giảm thiểu |
|---|---|
| Lo ngại về riêng tư | Chỉ đọc thông tin ai sửa file, lúc nào; không đọc nội dung file hay tin nhắn. Từng người tự cấp quyền |
| Nhóm không dùng Drive hay Git (gửi file .zip cho nhau) | Cho phép đính kèm link hoặc file thủ công làm bằng chứng |
| Người ít làm thấy bị soi | Chỉ hiện sự thật về việc nào xong, việc nào trễ; không bình luận, không xếp hạng; nhắc riêng tư |
| Đóng góp không có dấu vết trên máy (thuyết trình, họp) | Mỗi người tự bổ sung bằng chứng, cả nhóm xác nhận |

## Giả thuyết sẽ kiểm tra khi test
1. **Người hay gánh việc:** họ có thấy công sức được ghi nhận không?
2. **Người ít tham gia:** họ có thấy bị theo dõi hay bị bêu tên không?
3. **Thiết lập ban đầu:** chia việc và gắn file có xong trong 3 phút không?
