# TeamPulse Merged (`demo_merged/`)

Bản gộp giữa **giao diện SaaS Dashboard của Khánh (`TeamPulse_UI_khanh/`)** và **backend Python + SQLite + OpenRouter AI thật của `demo/`**, giữ nguyên 2 thư mục gốc để đối chứng.

## Điểm mới sau khi gộp
- **7 trạng thái công việc** (`todo`, `in_progress`, `in_review`, `changes_requested`, `blocked`, `confirmed`, `cancelled`) + **Bảng cột Kanban 4 cột** + tìm kiếm (`/`), lọc theo trạng thái và thành viên.
- **Người duyệt riêng (`reviewer`)** cho từng công việc (mặc định trưởng nhóm, cho phép đổi sang thành viên khác; nhóm nhiều người không được tự duyệt việc của mình).
- **Đăng nhập linh hoạt** bằng cả `username` hoặc `email`, kèm đăng ký tài khoản thật và cập nhật hồ sơ/ảnh đại diện.
- **Giữ đủ luồng cốt lõi của `demo/`**: trọng số tiến độ (`weight`), phụ thuộc việc trước (`depends_on`), bằng chứng đính kèm file có phiên bản, phản hồi hai chiều, **Bảng đóng góp chốt phiên bản + xác nhận chéo + ý kiến ẩn danh + In/Lưu PDF**, bàn giao checkpoint khi rời/mời ra, thông báo in-app và **Trợ lý AI OpenRouter thật**.

## Cách chạy trên Windows (PowerShell)

```powershell
cd demo_merged
.\chay-demo.bat
```

Mở http://127.0.0.1:8767/ (mặc định dùng cổng `8767` để chạy song song không đụng cổng `8765` của `demo/`). Dữ liệu lưu riêng tại `demo_merged/data/teampulse_merged.sqlite3`.
