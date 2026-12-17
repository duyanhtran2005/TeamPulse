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
