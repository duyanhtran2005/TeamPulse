# TeamPulse

> **Công sức tự lên tiếng – không ai phải “tố” ai.**

**TeamPulse** là đồ án môn **Tư duy thiết kế (IE310)** tại Trường Đại học Công nghệ Thông tin (UIT – ĐHQG TP.HCM), giải quyết bài toán minh bạch đóng góp trong đồ án nhóm sinh viên mà không cần tự khai báo hằng ngày hay công khai phê bình nhau.

Ứng dụng tách bạch ba lớp: **bằng chứng hoạt động** (file đính kèm, link Drive/GitHub), **quy trình công việc rõ người – rõ hạn** (7 trạng thái, phụ thuộc giữa các việc) và **xác nhận của con người** (người duyệt riêng, bảng đóng góp có đồng thuận chéo trước khi xuất PDF).

---

## Tính năng chính trong bản ứng dụng (`demo_merged/`)

- **Không gian làm việc nhóm thực tế (Python + SQLite):** đăng ký/đăng nhập bằng tên tài khoản hoặc email, mời thành viên bằng link, đồng bộ trạng thái giữa nhiều cửa sổ trình duyệt, quản lý hồ sơ và ảnh đại diện.
- **Quản lý công việc 7 trạng thái & Kanban 4 cột:** hỗ trợ `Chưa bắt đầu`, `Đang thực hiện`, `Chờ duyệt`, `Cần chỉnh sửa`, `Bị chặn`, `Đã xác nhận`, `Đã hủy`; có tìm kiếm nhanh (phím `/`), lọc theo thành viên/trạng thái và chuyển đổi giữa dạng danh sách và bảng Kanban.
- **Người duyệt riêng (`reviewer`) & phụ thuộc công việc:** mỗi việc có thể chỉ định người duyệt riêng (nhóm nhiều người không tự duyệt việc của mình); việc sau chỉ mở nút gửi duyệt khi việc trước đã được xác nhận.
- **Bằng chứng có phiên bản & phản hồi hai chiều:** đính kèm link hoặc tệp (tối đa 5 MB) lưu trên máy chủ; khi thay tệp mới, bản cũ vẫn được giữ để báo cáo đã chốt không bị sai lệch.
- **Trợ lý AI gợi ý chia việc (đa model + backup):**
  - Nhập file lẻ (`.txt`, `.md`, `.csv`), import cả thư mục dự án (tự lọc file rác và thông tin nhạy cảm), hoặc nhập ghi chú ngữ cảnh trực tiếp.
  - Chuỗi xử lý ưu tiên **Blue LLM** (`gemini-decision-1` lọc phạm vi & chặn prompt injection → `gemini-4-hydrogen` cho file lẻ / `gemini-4-neon` cho phân tích sâu cả thư mục) và lớp dự phòng cuối gồm **3 model OpenRouter** (`deepseek/deepseek-v4.1-flash-1017` → `z-ai/glm-5.3-flash` → `openai/gpt-6-luna`).
  - Mọi công việc AI đề xuất đều đi kèm trích dẫn nguyên văn từ tài liệu nguồn để trưởng nhóm duyệt trước khi tạo.
- **Bảng đóng góp & Xuất PDF:** hiển thị 2 biểu đồ thống kê (phân bố trạng thái và việc đã chốt theo thành viên), chốt phiên bản báo cáo, từng thành viên xác nhận hoặc gửi ý kiến không đồng thuận ẩn danh; nút **In / Lưu PDF** mở khi 100% thành viên đồng thuận cùng phiên bản.
- **Bàn giao khi rời nhóm & Quản trị nhóm:** lưu checkpoint công việc/bằng chứng khi thành viên rời hoặc được mời ra, chuyển quyền trưởng nhóm và xóa nhóm.

---

## Cấu trúc thư mục

```text
.
├── demo_merged/                     # Ứng dụng web hoàn chỉnh (Python + SQLite + UI + AI)
│   ├── server.py                    # Máy chủ HTTP, xác thực, phân quyền và API
│   ├── integrations.py              # Kết nối Blue LLM, Decision API, OpenRouter backup & SMTP
│   ├── project_input.py             # Bộ lọc thư mục dự án & quét thông tin nhạy cảm
│   ├── index.html, styles.css, app.js
│   ├── .env.example                 # Mẫu cấu hình biến môi trường
│   └── chay-demo.bat                # Khởi chạy nhanh trên Windows
├── TeamPulse_Database_Local_khanh/  # Thiết kế CSDL PostgreSQL 18 (Docker, migration & test SQL)
├── ver1_simulator/                  # Bộ nghiên cứu 5 bước Design Thinking (khảo sát, phỏng vấn, prototype, test SUS, báo cáo)
├── TEAM_PULSE.md                    # Đặc tả hoạt động, quy tắc tiến độ và các trường hợp biên
├── TEAM_PULSE.pdf                   # Bản PDF đặc tả hoạt động
└── Phieu_ChuanBiThuNghiem_TeamPulse.docx
```

---

## Chạy nhanh ứng dụng trên Windows

Yêu cầu **Python 3.10+** (không cần cài thêm thư viện ngoài để chạy bản demo).

```powershell
cd demo_merged
Copy-Item .env.example .env   # (tuỳ chọn) điền BLUE_LLM_KEY hoặc OPENROUTER_API_KEY nếu dùng AI
.\chay-demo.bat
```

Mở trình duyệt tại **http://127.0.0.1:8767/**.

- Muốn thử 2 vai trò cùng lúc (Trưởng nhóm & Thành viên), mở thêm một **cửa sổ ẩn danh**, tạo tài khoản thứ hai và dán link mời từ mục **Thành viên**.
- Muốn đổi cổng hoặc dùng file SQLite sạch khác:

```powershell
.\chay-demo.bat --port 8768 --db data\ban-thu-moi.sqlite3
```

---

## Tài liệu tham khảo trong repo

- Đặc tả nguyên tắc và luồng nghiệp vụ chuẩn: [`TEAM_PULSE.md`](TEAM_PULSE.md)
- Hướng dẫn chi tiết bản ứng dụng: [`demo_merged/README.md`](demo_merged/README.md)
- Thiết kế schema PostgreSQL 18 cho giai đoạn triển khai mở rộng: [`TeamPulse_Database_Local_khanh/README.md`](TeamPulse_Database_Local_khanh/README.md)
