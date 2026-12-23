# TeamPulse

> **Công sức tự lên tiếng – không ai phải “tố” ai.**

**TeamPulse** là đồ án môn **Tư duy thiết kế (IE310)** tại Trường Đại học Công nghệ Thông tin (UIT – ĐHQG TP.HCM), giải quyết bài toán minh bạch đóng góp trong đồ án nhóm sinh viên mà không cần tự khai báo hằng ngày hay công khai phê bình nhau.

Ứng dụng tách bạch ba lớp: **bằng chứng hoạt động** (file đính kèm, link Drive/GitHub), **quy trình công việc rõ người – rõ hạn** (7 trạng thái, phụ thuộc giữa các việc) và **xác nhận của con người** (người duyệt riêng, bảng đóng góp có đồng thuận chéo trước khi xuất PDF).

## Cải tiến lập kế hoạch và theo dõi duyệt

- **Công việc cha–con.** Mỗi việc con có người phụ trách, người duyệt và hạn riêng. Việc cha chỉ được gửi duyệt sau khi các việc con đã được xác nhận hoặc hủy. Ứng dụng kiểm tra vòng lặp với quan hệ phụ thuộc.
- **Lịch deadline.** Lịch tháng có mốc nộp đồ án, bộ lọc theo người hoặc trạng thái và liên kết mở chi tiết từng việc.
- **Theo dõi duyệt.** Hàng đợi hiển thị thời gian từ lần gửi gần nhất. Tổng quan hiện cảnh báo từ 48 giờ.
- **Báo cáo LaTeX.** [Bản thảo tiếng Việt và ghi chú chụp ảnh](docs/bao-cao/GHI_CHU_DEMO.md) nằm trong `docs/bao-cao/`. Phần Agent, ảnh demo chính và kiểm thử Agent sẽ được bổ sung sau khi tích hợp.
- **Tài liệu đồ án.** File gốc và đường dẫn trong folder được lưu theo nhóm, có phiên bản và nút tải lại. Có thể chọn lại tài liệu đã lưu để AI chia việc.
- **Quy trình có thứ tự.** Gợi ý AI đánh số các bước. Khi tạo việc, có thể nối bước sau với bước trước. Trưởng nhóm có thể chỉnh quy trình trong danh sách việc.
- **Gửi duyệt rõ người nhận.** Thành viên gửi thành công sẽ chuyển việc sang Chờ duyệt và thông báo cho cả người duyệt lẫn trưởng nhóm.

## Việc cần làm tiếp theo

- [x] Tích hợp Agent điều phối đọc dữ liệu nhóm và giải thích tối đa ba việc ưu tiên bằng gemini-3.8-flash.
- [ ] Đánh giá chất lượng gợi ý Agent trên các kịch bản thực tế và ghi lại lượng token, chi phí.
- [ ] Kiểm thử luồng Agent với các vai trò trưởng nhóm, thành viên và người duyệt. Ghi kết quả quan sát và lỗi còn lại.
- [ ] Chụp ảnh demo thật, bổ sung phần Agent và hoàn thiện báo cáo theo mục tiêu 15 trang.
- [ ] Thử nghiệm với nhóm sinh viên thực tế để đối chiếu các nhận định từ dữ liệu mô phỏng.

## Agent điều phối

Mở **Tổng quan → Phân tích nhóm** để nhận phần tóm tắt, lý do ưu tiên và bước tiếp theo.
Model cố định là `gemini-3.8-flash` qua Blue LLM. Cấu hình `BLUE_LLM_KEY`
trong `app/.env`, sau đó khởi động lại server. Các quy tắc chọn việc được tính tại backend,
Agent giải thích kết quả để người dùng quyết định xử lý. Xem [hướng dẫn và giới hạn lượt gọi](app/README.md#agent-điều-phối).

---

## Tính năng chính trong bản ứng dụng (`app/`)

- **Không gian làm việc nhóm thực tế (Python + SQLite):** đăng ký/đăng nhập bằng tên tài khoản hoặc email, mời thành viên bằng link, đồng bộ trạng thái giữa nhiều cửa sổ trình duyệt, quản lý hồ sơ và ảnh đại diện.
- **Quản lý công việc 7 trạng thái & Kanban 4 cột:** hỗ trợ `Chưa bắt đầu`, `Đang thực hiện`, `Chờ duyệt`, `Cần chỉnh sửa`, `Bị chặn`, `Đã xác nhận`, `Đã hủy`; có tìm kiếm nhanh (phím `/`), lọc theo thành viên/trạng thái và chuyển đổi giữa dạng danh sách và bảng Kanban.
- **Người duyệt riêng (`reviewer`) & phụ thuộc công việc:** mỗi việc có thể chỉ định người duyệt riêng (nhóm nhiều người không tự duyệt việc của mình); việc sau chỉ mở nút gửi duyệt khi việc trước đã được xác nhận.
- **Bằng chứng có phiên bản & phản hồi hai chiều:** đính kèm link hoặc tệp (tối đa 5 MB) lưu trên máy chủ; khi thay tệp mới, bản cũ vẫn được giữ để báo cáo đã chốt không bị sai lệch.
- **Trợ lý AI gợi ý chia việc (đa model + backup):**
  - Nhập file lẻ (`.txt`, `.md`, `.csv`, PDF có văn bản, Word `.docx`), import cả thư mục dự án (tự lọc file rác và thông tin nhạy cảm), hoặc nhập ghi chú ngữ cảnh trực tiếp.
  - Chuỗi xử lý ưu tiên **Blue LLM** (`gemini-decision-1` lọc phạm vi & chặn prompt injection → `gemini-4-hydrogen` cho file lẻ / `gemini-4-neon` cho phân tích sâu cả thư mục) và lớp dự phòng cuối gồm **3 model OpenRouter** (`deepseek/deepseek-v4.1-flash-1017` → `z-ai/glm-5.3-flash` → `openai/gpt-6-luna`).
  - Mọi công việc AI đề xuất đều đi kèm trích dẫn nguyên văn từ tài liệu nguồn để trưởng nhóm duyệt trước khi tạo.
- **Bảng đóng góp & Xuất PDF:** hiển thị 2 biểu đồ thống kê (phân bố trạng thái và việc đã chốt theo thành viên), chốt phiên bản báo cáo, từng thành viên xác nhận hoặc gửi ý kiến không đồng thuận ẩn danh; nút **In / Lưu PDF** mở khi 100% thành viên đồng thuận cùng phiên bản.
- **Bàn giao khi rời nhóm & Quản trị nhóm:** lưu checkpoint công việc/bằng chứng khi thành viên rời hoặc được mời ra, chuyển quyền trưởng nhóm và xóa nhóm.

---

## Cấu trúc thư mục

```text
TeamPulse/
├── app/                 # Ứng dụng web hoàn chỉnh (Python + SQLite + UI + AI)
│   ├── server.py        # Máy chủ HTTP, xác thực, phân quyền và API
│   ├── integrations.py  # Kết nối Blue LLM, Decision API, OpenRouter backup & SMTP
│   ├── project_input.py # Bộ lọc thư mục dự án & quét thông tin nhạy cảm
│   ├── index.html, styles.css, app.js
│   ├── .env.example     # Mẫu cấu hình biến môi trường
│   └── chay-demo.bat    # Khởi chạy nhanh trên Windows
├── database/            # Thiết kế CSDL PostgreSQL 18 (Docker, migration, seed & test SQL)
├── research/            # Bộ nghiên cứu 5 bước Design Thinking (khảo sát, phỏng vấn, prototype, test SUS, báo cáo PDF)
└── TEAM_PULSE.md        # Đặc tả hoạt động, quy tắc tiến độ và các trường hợp biên
```

---

## Chạy nhanh ứng dụng trên Windows

Yêu cầu **Python 3.10+**. Cài `pypdf` bằng lệnh dưới để đọc đề bài PDF.

```powershell
cd app
python -m pip install -r requirements.txt
.\chay-demo.bat --sample
```

Mở trình duyệt tại **http://127.0.0.1:8767/**.

- Đăng nhập bằng `demo_khanh` (trưởng nhóm) hoặc `demo_duy`, `demo_mai` (thành viên). Mật khẩu chung của các tài khoản minh họa là `TeamPulse@123`.
- Thử mở **Hoàn thiện báo cáo** để xem các việc con. Dùng **Lịch deadline** để xem hạn và **Theo dõi duyệt** để kiểm tra việc khảo sát được tạo với thời gian chờ 50 giờ.
- Chế độ mẫu dùng `app/data/teampulse_demo.sqlite3`. Chạy lại giữ dữ liệu đã tạo. Chạy `.\chay-demo.bat` để dùng cơ sở dữ liệu ứng dụng thông thường.
- Các tính năng quản lý công việc chạy bằng SQLite. Muốn thử trợ lý AI gợi ý chia việc, tạo `app/.env` từ `app/.env.example` và cấu hình nhà cung cấp ở máy của bạn.
- Muốn thử 2 vai trò cùng lúc (Trưởng nhóm & Thành viên), mở thêm một **cửa sổ ẩn danh**, tạo tài khoản thứ hai và dán link mời từ mục **Thành viên**.
- Muốn đổi cổng hoặc dùng file SQLite sạch khác:

```powershell
.\chay-demo.bat --port 8768 --db data\ban-thu-moi.sqlite3
```

---

## Tài liệu tham khảo trong repo

- Đặc tả nguyên tắc và luồng nghiệp vụ chuẩn: [`TEAM_PULSE.md`](TEAM_PULSE.md)
- Hướng dẫn chi tiết bản ứng dụng: [`app/README.md`](app/README.md)
- Thiết kế schema PostgreSQL 18 cho giai đoạn triển khai mở rộng: [`database/README.md`](database/README.md)
- Tư liệu nghiên cứu 5 bước Design Thinking: [`research/README.md`](research/README.md)
