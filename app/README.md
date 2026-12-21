# Chạy và kiểm thử TeamPulse

Ứng dụng chạy trên máy cá nhân bằng Python 3.10+ và SQLite. Các lệnh dưới đây dùng PowerShell, bắt đầu từ thư mục gốc của repo. Có thể thử toàn bộ luồng quản lý nhóm mà không cần Docker hay khóa AI.

## 1. Khởi động

```powershell
cd app
.\chay-demo.bat --sample
```

Mở [TeamPulse trên localhost](http://127.0.0.1:8767/). Nhấn Ctrl+C trong terminal để dừng trước khi đổi chế độ trên cùng cổng.

| Lệnh trong `app/` | Dữ liệu sử dụng |
|---|---|
| `.\chay-demo.bat --sample` | `data/teampulse_demo.sqlite3`, nhóm và tài khoản mẫu |
| `.\chay-demo.bat` | `data/teampulse_merged.sqlite3`, dữ liệu ứng dụng thông thường |
| `.\chay-demo.bat --sample --port 8768 --db data\lan-thu-02.sqlite3` | Cổng 8768 và tệp riêng. Dùng tên tệp mới nếu muốn bắt đầu lại. |

Trên macOS hoặc Linux, chạy `python3 server.py --sample` từ `app/`. Các tùy chọn giống lệnh Windows. Nếu chỉ định `--db`, đường dẫn này được ưu tiên ở cả hai chế độ.

## 2. Thử ba vai trò trong nhóm mẫu

Mật khẩu dùng chung cho tài khoản mẫu là `TeamPulse@123`. Chỉ dùng các tài khoản này trên localhost. Ứng dụng tạo mẫu khi database chưa có người dùng lẫn nhóm. Mở lại sẽ giữ các thay đổi trước đó.

| Tài khoản | Vai trò | Thao tác gợi ý |
|---|---|---|
| `demo_khanh` | Trưởng nhóm | Xem lịch, duyệt hai việc con và gửi duyệt việc cha |
| `demo_duy` | Thành viên | Nộp phần kết luận, duyệt báo cáo của Khánh |
| `demo_mai` | Thành viên | Xem hoặc bổ sung kết quả khảo sát khi được yêu cầu sửa |

1. Đăng nhập Khánh ở cửa sổ thường và Duy ở cửa sổ ẩn danh. Để đăng nhập Mai cùng lúc, dùng hồ sơ trình duyệt thứ ba hoặc trình duyệt khác.
2. Khánh mở **Lịch deadline**, thử lọc theo người và trạng thái. Việc chưa đặt hạn nằm dưới lịch. Mở **Theo dõi duyệt** để xem việc của Mai đã chờ khoảng 50 giờ khi vừa tạo mẫu.
3. Khánh kiểm tra và xác nhận việc khảo sát. Duy thêm bằng chứng cho **Viết phần kết luận** rồi gửi duyệt. Khánh xác nhận phần này.
4. Khánh gửi duyệt **Hoàn thiện báo cáo**. Duy xác nhận. Hai việc con và việc cha đều được tính vào tiến độ. Các việc đã hủy được loại khỏi mẫu số.
5. Khánh mở **Bảng đóng góp** và gửi nhóm xác nhận. Cả ba tài khoản xác nhận cùng phiên bản để mở **In / Lưu PDF**. Nếu nội dung thay đổi, trưởng nhóm cần gửi bản mới.

Việc phụ thuộc chờ việc trước được xác nhận. Việc cha chờ mọi việc con được xác nhận hoặc hủy. Mốc 48 giờ tính từ lần gửi gần nhất và chỉ dùng để cảnh báo. Xem [quy tắc nghiệp vụ](../TEAM_PULSE.md).

## 3. Bật AI gợi ý chia việc

Từ `app/`, tạo tệp cấu hình nếu chưa có.

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Điền khóa của ít nhất một nhà cung cấp trong `.env`, lưu và khởi động lại máy chủ. [Cấu hình mẫu](.env.example) liệt kê các ID model. Các danh sách dự phòng dùng dấu phẩy.

| Biến | Mục đích |
|---|---|
| `BLUE_LLM_KEY`, `BLUE_LLM_BASE_URL` | Kết nối Blue LLM |
| `BLUE_LLM_SCOPE_MODEL`, `BLUE_LLM_SCOPE_FALLBACKS` | Phân loại tài liệu trước khi chia việc |
| `BLUE_LLM_FILE_TASK_MODEL`, `BLUE_LLM_FILE_TASK_FALLBACKS` | Sinh gợi ý từ tài liệu lẻ |
| `BLUE_LLM_FOLDER_TASK_MODEL`, `BLUE_LLM_FOLDER_TASK_FALLBACKS` | Sinh gợi ý từ thư mục dự án |
| `OPENROUTER_API_KEY`, `OPENROUTER_MODEL`, `OPENROUTER_FALLBACK_MODELS` | Dùng OpenRouter riêng hoặc làm dự phòng |

Khi sinh việc, model được yêu cầu và có cấu hình hợp lệ được thử trước, sau đó đến các model Blue LLM và OpenRouter khả dụng. Backend kiểm tra cấu trúc và trích dẫn. Nếu tài liệu bị từ chối vì nội dung không phù hợp, hãy kiểm tra đầu vào. Trưởng nhóm xem và chọn gợi ý trước khi lưu thành công việc.

- Tệp lẻ hỗ trợ TXT, Markdown và CSV mã hóa UTF-8. Có thể nhập ghi chú thay cho tệp.
- Chế độ thư mục nhận tối đa 160 tệp sau lọc, 128 KiB mỗi tệp và 3 MiB tổng cộng. Backend chọn tối đa 24 tệp và 96 KiB nội dung trích để phân tích.
- Dữ liệu được chọn có thể được gửi tới nhà cung cấp AI và phát sinh phí. Rà soát tệp trước khi gửi, kể cả khi bộ lọc đã bỏ qua một số tệp nhạy cảm. Giữ khóa trong `.env` trên máy chủ.

## 4. Cấu trúc và dữ liệu

| Thành phần | Trách nhiệm |
|---|---|
| `index.html`, `app.js`, `styles.css` | Hiển thị danh sách, Kanban, lịch, hàng chờ duyệt và báo cáo |
| `server.py` | HTTP, phiên đăng nhập, phân quyền, quy tắc công việc và SQLite |
| `project_input.py` | Lọc đường dẫn, loại tệp và nội dung nhạy cảm |
| `integrations.py` | Kết nối dịch vụ AI và kiểm tra gợi ý |

SQLite lưu cả tệp bằng chứng. Dừng máy chủ trước khi sao lưu database. Tránh đưa dữ liệu nhóm vào Git. Khởi động phiên bản mới tự thêm cột và chỉ mục cần thiết. [PostgreSQL](../database/README.md) là thiết kế triển khai riêng.

## 5. Kiểm tra và xử lý lỗi

Chạy từ `app/` bằng `python -m unittest discover -v`. Bộ test dùng SQLite tạm và mô phỏng phản hồi AI, không cần API key. Có thể kiểm tra cú pháp giao diện bằng `node --check app.js` nếu đã cài Node.js.

| Hiện tượng | Cách kiểm tra |
|---|---|
| Cổng 8767 đang bận | Thêm `--port 8768` và mở đúng cổng đó |
| Không thấy nhóm mẫu | Kiểm tra `--sample`, đường dẫn `--db` và tài khoản đang đăng nhập |
| Không thể gửi duyệt | Kiểm tra người phụ trách, trạng thái, việc trước và việc con chưa xong |
| Chưa mở được nút in | Xem phiên bản, ý kiến chưa đồng thuận và thành viên chưa xác nhận |
| AI chưa được cấu hình | Kiểm tra tên tệp `app/.env`, tên biến khóa và khởi động lại máy chủ |
