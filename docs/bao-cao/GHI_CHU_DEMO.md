# Bản thảo lý thuyết TeamPulse

Mở acl_latex.tex làm tệp chính và chọn **XeLaTeX** trên Overleaf. Gói dùng bố cục ACL của mẫu, gồm bốn tệp nội dung trong Sections/. Nguồn trích dẫn nằm trong custom.bib. Mốc 15 trang sẽ được cân lại sau khi chốt ảnh, kết quả Agent và thông tin nhóm.

## Ảnh demo sẽ bổ sung

| Tệp đặt trong figures/ | Nội dung cần chụp |
|---|---|
| demo-tong-quan.png | Trang tổng quan có tiến độ, việc đến hạn và vị trí mở Agent. |
| demo-cong-viec-duyet.png | Chi tiết công việc, có người phụ trách, việc con, bằng chứng và trạng thái hoặc nút gửi duyệt. |
| demo-lich-cho-duyet.png | Lịch theo tháng và một việc đang chờ duyệt từ 48 giờ. Có thể ghép hai ảnh cùng một phiên demo. |
| demo-agent.png | Luồng Agent thật từ yêu cầu đến đầu ra, kèm bước xác nhận nếu ứng dụng có bước đó. |

Khung giữ chỗ sẽ tự chuyển sang ảnh khi tệp PNG đúng tên có trong thư mục. Dùng dữ liệu mẫu khi chụp và che thông tin cá nhân hoặc khóa API nếu xuất hiện.

## Các chỗ cần cập nhật trước khi nộp

- Điền mã nhóm, thông tin thành viên và giảng viên trong acl_latex.tex.
- Tìm **TODO-AGENT** trong Sections/2-qua-trinh-thuc-hien.tex. Ghi tên Agent, đầu vào, đầu ra, quyền thao tác và bước xác nhận sau khi tích hợp.
- Tìm **TODO-AGENT-TEST** trong cùng tệp. Thêm kịch bản đã chạy, kết quả quan sát và giới hạn còn lại. Giữ nhãn mô phỏng cho số liệu khảo sát, phỏng vấn và SUS của V1/V2.
- Kiểm tra lại chú thích ảnh, phiên bản demo và tổng số trang sau khi điền đủ nội dung.
