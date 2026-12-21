# TeamPulse Web App (`app/`)

Ứng dụng web đầy đủ cho **TeamPulse**: giao diện SaaS Dashboard (Sidebar, 4 thẻ KPI, bảng công việc & Kanban 4 cột, tìm kiếm/lọc, modal chi tiết) kết nối trực tiếp máy chủ Python + SQLite + AI đa model.

## Tính năng chính
- **7 trạng thái công việc** (`todo`, `in_progress`, `in_review`, `changes_requested`, `blocked`, `confirmed`, `cancelled`) + **Bảng cột Kanban 4 cột** + tìm kiếm nhanh (`/`).
- **Người duyệt riêng (`reviewer`)** cho từng công việc (nhóm nhiều người không được tự duyệt việc của mình) và **phụ thuộc việc trước (`depends_on`)**.
- **Đăng nhập linh hoạt** bằng `username` hoặc `email`, đăng ký tài khoản thật, mời thành viên qua link và cập nhật hồ sơ/ảnh đại diện.
- **Trợ lý AI đa model + backup**: hỗ trợ chọn file lẻ (`.txt`, `.md`, `.csv`), import cả thư mục dự án, hoặc nhập ghi chú ngữ cảnh. Ưu tiên **Blue LLM** (`gemini-decision-1` lọc phạm vi, `gemini-4-hydrogen` cho file lẻ, `gemini-4-neon` cho phân tích sâu cả folder) và dự phòng cuối bằng **3 model OpenRouter**.
- **Bảng đóng góp & Xuất PDF**: 2 biểu đồ thống kê (trạng thái công việc & việc đã chốt theo thành viên), chốt phiên bản, xác nhận chéo, ý kiến không đồng thuận ẩn danh và **In / Lưu PDF**.
- **Quản trị & bàn giao**: checkpoint công việc/bằng chứng khi thành viên rời hoặc được mời ra, chuyển quyền trưởng nhóm và xóa nhóm.

## Cách chạy trên Windows (PowerShell)

```powershell
cd app
Copy-Item .env.example .env   # (tuỳ chọn) điền BLUE_LLM_KEY hoặc OPENROUTER_API_KEY
.\chay-demo.bat
```

Mở http://127.0.0.1:8767/. Dữ liệu local lưu tại `app/data/teampulse_merged.sqlite3`.

Để xem phiên bản có dữ liệu minh họa, chạy `.\chay-demo.bat --sample`.
Chế độ này dùng `data/teampulse_demo.sqlite3` và chỉ tạo mẫu khi cơ sở dữ liệu
chưa có tài khoản hoặc nhóm. Đăng nhập `demo_khanh`, `demo_duy` hoặc
`demo_mai` bằng mật khẩu mẫu `TeamPulse@123`.

## Công việc cha–con, lịch deadline và theo dõi duyệt

- Chọn **Công việc cha** khi tạo hoặc sửa việc, hoặc mở chi tiết việc và bấm
  **Thêm việc con**. Mỗi việc con có người phụ trách, người duyệt và hạn riêng.
  Việc cha được gửi duyệt sau khi các việc con đã được xác nhận hoặc hủy.
  Muốn thêm hoặc mở lại việc con, hãy rút duyệt hoặc mở lại các việc cha trước.
  Các quan hệ gây vòng chờ giữa việc cha–con và việc phụ thuộc sẽ bị từ chối.
- Chọn **Lịch deadline** để xem lịch tháng, chuyển tháng, trở về hôm nay,
  lọc người phụ trách/trạng thái và mở chi tiết việc ngay từ lịch.
  Các việc chưa đặt hạn nằm dưới lịch.
- Chọn **Theo dõi duyệt** để xem hàng đợi sắp theo thời gian chờ giảm dần.
  Mốc cảnh báo là **48 giờ**, tính từ lần gửi duyệt gần nhất.
  Tổng quan cũng hiển thị cảnh báo khi có việc đạt mốc này.
  Với dữ liệu cũ thiếu sự kiện gửi duyệt, giao diện hiển thị chưa ghi nhận thời điểm.
- Khi khởi động, ứng dụng tự thêm trường cha–con vào SQLite hiện có.
  Tỷ lệ tiến độ tiếp tục tính mỗi công việc chưa hủy là một đơn vị,
  bao gồm cả việc cha và việc con.
