# Database TeamPulse

Bộ PostgreSQL chuẩn bị cho backend TeamPulse, dựa trên SPEC.md và danh sách chức năng bổ sung của nhóm. Chọn PostgreSQL 18, cổng local 5433 và mỗi nhiệm vụ có một người phụ trách, một người duyệt. Tiến độ tính theo số việc đã xác nhận trên tổng số việc đang tính. Mỗi việc có trọng số bằng nhau. Thời điểm lưu bằng `timestamptz`, múi giờ nhóm mặc định `Asia/Bangkok`.

## Khởi tạo trên Windows

Cần Docker Desktop với Linux containers. Với bộ ZIP, giải nén và nhấp đúp `START_DATABASE.cmd` để bật Docker khi cần, khởi tạo database, thêm dữ liệu mẫu và chạy kiểm thử. Có thể dùng PowerShell trong thư mục `TDTK/database` với lệnh sau để chỉ khởi tạo schema.

```powershell
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```

Script tạo `.env` với mật khẩu ngẫu nhiên nếu chưa có, tạo volume lưu dữ liệu, đợi PostgreSQL sẵn sàng rồi chạy lần lượt các migration. Chạy lại script sẽ giữ dữ liệu hiện có. Địa chỉ kết nối backend nằm trong biến `DATABASE_URL` của `.env`. Giữ thông tin này ở phía server.

Khi dùng PostgreSQL đã cài sẵn, tạo database riêng rồi chạy cả ba migration bằng `psql -v ON_ERROR_STOP=1 -d <database> -f <file>`, theo thứ tự tên tệp. Bộ SQL tạo schema `teampulse` riêng và bảng ghi nhận migration trong `public`.

PostgreSQL Docker 18 dùng volume tại `/var/lib/postgresql`. File Compose đã cấu hình đường dẫn này theo [hướng dẫn image chính thức](https://hub.docker.com/_/postgres).

## Dữ liệu mẫu và kiểm tra

Các lệnh bên dưới chạy từ thư mục `database` sau khi khởi tạo thành công. Dữ liệu mẫu có sáu tên thành viên với email giả ở miền `example.invalid`, hai nhiệm vụ và lịch nhắc trước 24 giờ. Duy làm trưởng nhóm, có một nhiệm vụ giao cho chính Duy. Đây là dữ liệu để phát triển ứng dụng.

```powershell
$OutputEncoding = [Text.UTF8Encoding]::new($false)
Get-Content -Raw -Encoding UTF8 .\seed_demo.sql | docker compose exec -T db psql -U teampulse -d teampulse -v ON_ERROR_STOP=1
Get-Content -Raw -Encoding UTF8 .\tests\workflows.sql | docker compose exec -T db psql -U teampulse -d teampulse -v ON_ERROR_STOP=1
```

Bài kiểm tra tạo dữ liệu trong transaction và rollback sau khi xong. Các kiểm tra bao gồm trưởng nhóm tự động, giao việc cho trưởng nhóm, bản cập nhật quá hạn phiên bản, tệp rỗng, bằng chứng thuộc nhóm khác, quyền gửi/duyệt, yêu cầu sửa, gửi lại, duyệt trùng, lịch sử bất biến và rời nhóm. Để mở SQL console dùng `docker compose exec db psql -U teampulse -d teampulse`.

## Bảng dữ liệu

| Bảng | Dữ liệu |
|---|---|
| `users` | Tài khoản, email và mã định danh từ hệ thống đăng nhập |
| `groups`, `members` | Nhóm, trưởng nhóm, thành viên, thời điểm rời hoặc bị xóa khỏi nhóm |
| `tasks` | Phân công, hạn chót, reviewer, phạm vi, trạng thái và số phiên bản |
| `files` | Tên tệp, thư mục tương đối, MIME, dung lượng, checksum và khóa lưu trữ |
| `evidence` | Mô tả, link hoặc tệp bằng chứng, có thể gắn vào nhiệm vụ |
| `feedback`, `feedback_attachments` | Phản hồi và bằng chứng đính kèm |
| `submissions`, `submission_evidence`, `reviews` | Lần gửi duyệt, bằng chứng và kết quả duyệt |
| `task_history` | Ảnh dữ liệu trước/sau mỗi thay đổi nhiệm vụ |
| `reminder_rules` | Người nhận, kênh và số phút nhắc trước hạn |
| `notification_outbox` | Hàng đợi thông báo, khóa chống trùng, số lần thử và lỗi gửi |
| `ai_jobs`, `ai_job_files` | Yêu cầu gợi ý việc hoặc kiểm tra bài, tệp đầu vào, đồng ý phân tích và kết quả |

Tệp thực tế lưu ở thư mục upload hoặc object storage. `files` giữ metadata và khóa truy xuất do backend tạo. Khi upload folder, chuẩn hóa đường dẫn thành `folder/file.ext`, kiểm tra đường dẫn an toàn và lưu từng tệp. Dung lượng 0 được phép lưu để backend báo tệp trống.

## Các luồng backend sẽ sử dụng

- Khi tạo nhóm, INSERT `groups` với `created_by` và `leader_id` bằng ID người đang đăng nhập. Trigger tạo membership của trưởng nhóm trong cùng transaction.
- Trưởng nhóm thêm thành viên và tạo nhiệm vụ. Có thể chọn chính trưởng nhóm làm người phụ trách. Với nhóm nhiều người, reviewer phải là thành viên khác.
- Khi đổi trạng thái thông thường, UPDATE `tasks` với `changed_by`, `change_reason` và điều kiện `WHERE id = $1 AND version = $2`. Trigger tăng version. Backend báo xung đột nếu số hàng cập nhật bằng 0. Sửa kế hoạch cần trưởng nhóm và lý do. Việc đã xác nhận cần mở lại trước khi sửa kế hoạch.
- Gửi duyệt bằng `teampulse.submit_task(task_id, actor_id, expected_version, note, evidence_ids)`. Hàm giữ ảnh chụp bằng chứng và metadata file tại lúc gửi.
- Duyệt bằng `teampulse.review_submission(submission_id, actor_id, 'accepted', reason)` hoặc quyết định `changes_requested`. Lần gửi đã hết hiệu lực sẽ bị từ chối. Nhóm chỉ có một người có thể tự duyệt, lịch sử review ghi rõ ngoại lệ.
- Rời nhóm hoặc kick bằng `teampulse.exit_group(group_id, actor_id, target_user_id)`. Trưởng nhóm cần chuyển quyền trước khi rời. Việc đang mở cần giao lại cả người phụ trách và reviewer trước khi loại thành viên. Lịch nhắc đang chờ của người đó được hủy.
- Đọc tiến độ từ `teampulse.group_progress`. Nhóm chưa có việc đang tính trả về tỷ lệ NULL. Đọc cờ trễ hạn từ `teampulse.task_deadlines`.

Backend phải lấy `actor_id` từ phiên đăng nhập, kiểm tra membership đang hoạt động và quyền trên mọi truy vấn đọc/ghi. Tài khoản database ở Compose phục vụ phát triển local và có toàn quyền với schema. Khi triển khai ứng dụng, tạo tài khoản runtime giới hạn quyền và giữ thông tin kết nối ở backend. Chức năng đăng nhập, phân quyền HTTP và API endpoint sẽ được triển khai khi có backend.

Worker nhắc việc cần tạo outbox theo `due_at - minutes_before`, dùng khóa chống trùng chứa ID rule và hạn chót, hủy hoặc tạo lại khi đổi hạn/người làm. Worker gửi mail cần kiểm tra lại người nhận còn hoạt động, nhiệm vụ còn cần nhắc và hạn chót trước khi gửi. Cột `locked_until` hỗ trợ thu hồi job khi worker lỗi. Nhà cung cấp mail thực hiện gửi sau khi có cấu hình.

Worker AI đọc yêu cầu và danh sách tệp được người dùng đồng ý, lưu gợi ý vào `result`. Người dùng xác nhận gợi ý trước khi backend tạo hoặc đổi nhiệm vụ. Kết quả kiểm tra của AI là thông tin tham khảo cho người duyệt. File gửi lên được phân tích theo phạm vi đồng ý ở từng yêu cầu.

## Công việc cha–con và thời gian chờ duyệt

Migration 003 thêm `tasks.parent_id` và `tasks.depends_on` trong cùng nhóm. Việc cha phải đợi các việc con được xác nhận hoặc hủy. Quan hệ tạo vòng chờ bị từ chối. View `teampulse.pending_reviews` lấy thời điểm gửi của phiên bản đang chờ duyệt và đánh dấu `warning` từ 48 giờ. View `task_deadlines` giữ thứ tự cột cũ để có thể chạy lại migration 002.

## Trạng thái kiểm chứng

Đã chạy cả ba migration hai lượt liên tiếp trên PGlite, nạp dữ liệu mẫu và chạy `tests/workflows.sql`. Lần kiểm tra PostgreSQL 18 qua Docker trước đây chỉ bao gồm migration 001 và 002. Bản web trong `app/` vẫn dùng SQLite.

Bộ gửi cho thành viên khác nằm trong ZIP `TeamPulse_Database_Local.zip` ở thư mục BG. Máy nhận cần Docker Desktop/WSL 2 hoạt động và Internet trong lần tải image đầu. `START_HERE.txt` hướng dẫn kết nối, đổi cổng và mở lại database. Mật khẩu riêng của máy nhận được tạo khi chạy lần đầu. Schema và dữ liệu mẫu được đóng gói từ các tệp SQL.
