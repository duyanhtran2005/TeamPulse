# TeamPulse

> **Công sức tự lên tiếng – không ai phải “tố” ai.**

**TeamPulse** là đồ án môn **Tư duy thiết kế (IE310)** tại Trường Đại học Công nghệ Thông tin (UIT – ĐHQG TP.HCM), giải quyết bài toán minh bạch đóng góp trong đồ án nhóm sinh viên mà không cần tự khai báo hằng ngày hay công khai phê bình nhau.

Ứng dụng tách bạch ba lớp: **bằng chứng hoạt động** (file đính kèm, link Drive/GitHub), **quy trình công việc rõ người – rõ hạn** (7 trạng thái, phụ thuộc giữa các việc) và **xác nhận của con người** (người duyệt riêng, bảng đóng góp có đồng thuận chéo trước khi xuất PDF).

## Cập nhật trên nhánh đóng góp

- **Kho tài liệu theo nhóm:** lưu file gốc, đường dẫn folder và phiên bản; tải lại, thêm hoặc gỡ tài liệu, chọn nguồn đã lưu cho AI. Hỗ trợ PDF và Word .docx.
- **Lưu nháp và lịch sử AI:** tiếp tục biểu mẫu sau khi mở lại; kết quả được lưu theo tài khoản và nhóm.
- **AI chia việc và điều phối:** sinh việc theo thứ tự, có mục tiêu, hướng làm, bàn giao và trích dẫn; Agent điều phối đề xuất tối đa ba ưu tiên bằng `gemini-3.8-flash`.
- **Gửi duyệt và phân công:** thông báo cho người duyệt và trưởng nhóm, hiển thị gửi sớm/trễ; chặn bước sau khi bước trước chưa xác nhận.
- **Chọn/xóa công việc:** xóa từng việc, theo lựa chọn hoặc toàn bộ nhóm; có xác nhận và phân quyền trưởng nhóm.
- **Giao diện:** chữ và bố cục thích ứng màn hình, vùng cuộn cho Agent/hoạt động, logo TP khoét trên nền sáng.
- **Báo cáo LaTeX:** [bản thảo và ghi chú demo](docs/bao-cao/GHI_CHU_DEMO.md), còn phần ảnh và đánh giá thực tế để hoàn thiện.

## Việc cần làm tiếp theo

- [x] Tích hợp Agent và kiểm thử các luồng quản lý việc, tài liệu, gửi duyệt và phân quyền cơ bản.
- [ ] Đánh giá chất lượng gợi ý, đo token/chi phí bằng các kịch bản thực tế.
- [ ] Bổ sung ảnh và phần Agent vào báo cáo theo mục tiêu 15 trang.
- [ ] Thử nghiệm cùng nhóm sinh viên để đối chiếu dữ liệu và góp ý sử dụng.

---

## Tính năng chính trong bản ứng dụng (`app/`)

- **Không gian làm việc nhóm thực tế (Python + SQLite):** đăng ký/đăng nhập bằng tên tài khoản hoặc email, mời thành viên bằng link, đồng bộ trạng thái giữa nhiều cửa sổ trình duyệt, quản lý hồ sơ và ảnh đại diện.
- **Quản lý công việc 7 trạng thái & Kanban 4 cột:** hỗ trợ `Chưa bắt đầu`, `Đang thực hiện`, `Chờ duyệt`, `Cần chỉnh sửa`, `Bị chặn`, `Đã xác nhận`, `Đã hủy`; có tìm kiếm nhanh (phím `/`), lọc theo thành viên/trạng thái và chuyển đổi giữa dạng danh sách và bảng Kanban.
- **Người duyệt riêng (`reviewer`) & phụ thuộc công việc:** mỗi việc có thể chỉ định người duyệt riêng (nhóm nhiều người không tự duyệt việc của mình); việc sau chỉ mở nút gửi duyệt khi việc trước đã được xác nhận.
- **Công việc cha–con:** mỗi việc con có người phụ trách, hạn và người duyệt riêng. Việc cha chỉ được gửi duyệt khi các việc con đã được xác nhận hoặc hủy.
- **Lịch deadline và hàng chờ duyệt:** xem hạn theo tháng, lọc theo người hoặc trạng thái và mở chi tiết từ lịch. Trang tổng quan cảnh báo khi việc chờ duyệt từ 48 giờ.
- **Bằng chứng có phiên bản & phản hồi hai chiều:** đính kèm link hoặc tệp (tối đa 5 MB) lưu trên máy chủ; khi thay tệp mới, bản cũ vẫn được giữ để báo cáo đã chốt không bị sai lệch.
- **AI gợi ý chia việc:** trưởng nhóm có thể nhập ghi chú, chọn tài liệu hoặc thư mục dự án. Mỗi gợi ý có trích dẫn để đối chiếu trước khi lưu. Xem [cấu hình Blue LLM và OpenRouter](app/README.md#3-bật-ai-gợi-ý-chia-việc).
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
├── docs/bao-cao/        # Bản thảo LaTeX và ghi chú ảnh demo
├── research/            # Bộ nghiên cứu 5 bước Design Thinking (khảo sát, phỏng vấn, prototype, test SUS, báo cáo PDF)
└── TEAM_PULSE.md        # Đặc tả hoạt động, quy tắc tiến độ và các trường hợp biên
```

---

## Chạy nhanh ứng dụng trên Windows

Yêu cầu **Python 3.10+**. Cài `pypdf` để đọc đề bài PDF:

```powershell
cd app
python -m pip install -r requirements.txt
.\chay-demo.bat --sample
```

Mở [TeamPulse](http://127.0.0.1:8767/). Đăng nhập `demo_khanh` ở cửa sổ thường và `demo_duy` ở cửa sổ ẩn danh. Tài khoản thứ ba là `demo_mai`. Mật khẩu mẫu dùng chung là `TeamPulse@123`.

Thử mở **Theo dõi duyệt** để xem việc đã chờ 50 giờ lúc khởi tạo. Tiếp đó mở **Hoàn thiện báo cáo** và xem hai việc con. [Hướng dẫn demo từng bước](app/README.md) có cả luồng xác nhận và xuất PDF.

Để dùng dữ liệu của bạn, chạy `.\chay-demo.bat` không kèm `--sample`. Hai chế độ dùng hai tệp SQLite riêng theo mặc định. Chỉ chức năng gợi ý bằng AI mới cần khóa AI.

---

## Tài liệu tham khảo trong repo

- Đặc tả nguyên tắc và luồng nghiệp vụ chuẩn: [`TEAM_PULSE.md`](TEAM_PULSE.md)
- Hướng dẫn chi tiết bản ứng dụng: [`app/README.md`](app/README.md)
- Thiết kế schema PostgreSQL 18 cho giai đoạn triển khai mở rộng: [`database/README.md`](database/README.md)
- Tư liệu nghiên cứu 5 bước Design Thinking: [`research/README.md`](research/README.md)
