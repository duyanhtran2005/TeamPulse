# Chạy và kiểm thử TeamPulse

Ứng dụng chạy trên máy cá nhân bằng Python 3.10+ và SQLite. Các lệnh dưới đây dùng PowerShell, bắt đầu từ thư mục gốc của repo. Có thể thử toàn bộ luồng quản lý nhóm mà không cần Docker hay khóa AI.

## 1. Khởi động

```powershell
cd app
python -m pip install -r requirements.txt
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

- Tệp lẻ hỗ trợ TXT, Markdown, CSV, PDF có văn bản và Word .docx. Có thể nhập ghi chú thay cho tệp.
- Chế độ thư mục nhận tối đa 160 tệp sau lọc, 128 KiB mỗi tệp và 3 MiB tổng cộng. Backend chọn tối đa 24 tệp và 96 KiB nội dung trích để phân tích.
- Dữ liệu được chọn có thể được gửi tới nhà cung cấp AI và phát sinh phí. Rà soát tệp trước khi gửi, kể cả khi bộ lọc đã bỏ qua một số tệp nhạy cảm. Giữ khóa trong `.env` trên máy chủ.

## 4. Cấu trúc và dữ liệu

| Thành phần | Trách nhiệm |
|---|---|
| `index.html`, `app.js`, `styles.css` | Hiển thị danh sách, Kanban, lịch, hàng chờ duyệt và báo cáo |
| `server.py` | HTTP, phiên đăng nhập, phân quyền, quy tắc công việc và SQLite |
| `project_input.py` | Lọc đường dẫn, loại tệp và nội dung nhạy cảm |
| `integrations.py` | Kết nối dịch vụ AI và kiểm tra gợi ý |
| `coordinator.py`, `document_input.py` | Agent điều phối và đọc PDF/Word |
| `assets/`, `tests/`, `test_planning.py` | Logo ứng dụng và kiểm tra tự động |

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

## Tạo nhóm demo 6 thành viên

Chạy trong `app/` để tạo các tài khoản `khoa`, `trang`, `duy`, `tien`, `khanh`,
`dung` và một nhóm chung, với Duy là trưởng nhóm mặc định:

```powershell
python seed_team.py --accounts-file data\TeamPulse.accounts.local.txt
.\chay-demo.bat --sample
```

Mỗi tài khoản có mật khẩu ngẫu nhiên riêng trong tệp được chỉ định. Thư mục `data/`
được Git bỏ qua. Script giữ dữ liệu cũ và dừng nếu tên tài khoản hoặc tệp đầu ra
đã tồn tại; không tự đặt lại mật khẩu của nhóm đang dùng.
Có thể dùng `--leader <username>` khi tạo mới để chọn trưởng nhóm khác. Đối với nhóm
đã có, chuyển quyền trong ứng dụng; chạy lại script không thay đổi vai trò hiện tại.

## Logo và bố cục

Logo TP khoét dùng ảnh nền trong suốt tại `assets/teampulse-mark-cutout-v3.png`,
hiển thị trên nền sáng để nổi rõ ở sidebar, màn hình đăng nhập và favicon.
Agent và Hoạt động gần đây có vùng cuộn riêng; bố cục và chữ thích ứng màn hình.

## Agent điều phối

Điền key Blue LLM vào `app/.env`, khởi động lại ứng dụng rồi mở **Tổng quan → Phân tích nhóm**.
Agent dùng cố định **gemini-3.8-flash**. Backend chọn tối đa ba việc theo thứ tự
quá hạn, đang chặn việc khác, chờ duyệt từ 48 giờ, sắp hạn và các việc còn lại.
Model giải thích thứ tự đó và đề xuất bước tiếp theo. Nút tên công việc mở chi tiết để người dùng xử lý.
Các việc đủ điều kiện thực hiện được xét trước. Việc còn chờ bước trước hoặc việc con
được ghi rõ tình trạng chờ, giúp giữ thứ tự của quy trình.

Mỗi lần phân tích gửi tên và trạng thái tối đa ba việc cùng tổng số việc đang mở
và trích đoạn tối đa ba tài liệu đang dùng trong đồ án tới Blue LLM.
Mỗi trích đoạn giới hạn 2.000 ký tự. Email và danh sách thành viên được loại khỏi dữ liệu gửi.
Agent đọc dữ liệu theo quyền nhóm của người đang đăng nhập.
Một yêu cầu gọi model tối đa một lần, tối đa 2048 token đầu ra và chờ 35 giây.
Kết quả được lưu trong bộ nhớ máy chủ 5 phút, dùng lại khi dữ liệu đầu vào còn khớp.
Hai lần bấm phân tích của cùng người trong cùng nhóm cách nhau ít nhất 10 giây.
Các yêu cầu trùng đang xử lý được báo chờ. Khi ứng dụng khởi động lại, bộ nhớ đệm được tạo lại.

Nếu Blue LLM lỗi kết nối hoặc giới hạn lượt gọi, giao diện hiển thị lỗi dịch vụ và ưu tiên
tạm tính từ quy tắc của ứng dụng. Phần này được ghi nhãn riêng, có thể bấm phân tích lại để gọi model.

## Kho tài liệu của từng đồ án và thứ tự công việc

Mở **Tài liệu đồ án → Thêm tài liệu** để lưu file gốc, nội dung trích xuất và
đường dẫn file trong folder vào SQLite. Các file folder được lọc trước khi lưu.
Tài liệu được ghi trước khi gọi AI. Khi AI lỗi, vẫn có thể xem và tải lại tài liệu.
Cùng đường dẫn và nội dung được dùng lại. Nội dung thay đổi tạo phiên bản mới,
giữ bản trước để các việc đã giao tiếp tục trỏ đúng nguồn.
Trưởng nhóm có thể **Gỡ** tài liệu khỏi kho và nguồn AI. Bản nguồn gắn với việc cũ
vẫn tải được; tải lại cùng nội dung sẽ khôi phục tài liệu mà không nhân đôi.

Trong **Gợi ý chia việc**, chọn tài liệu đã lưu hoặc thêm tài liệu mới. Các gợi ý
đọc tối đa 24 tài liệu mỗi lượt theo ngân sách 96 KiB văn bản. Kho tài liệu vẫn giữ
đủ các file folder đã qua bộ lọc trong giới hạn tải lên.
Tên tài liệu có thể bấm để chọn, số tài liệu đang chọn hiển thị ngay dưới danh sách.
Nếu tổng tài liệu cũ và mới vượt 24, ứng dụng lưu đủ rồi yêu cầu chọn lại trước khi gọi AI.
Danh sách file mới hiển thị cả khi khôi phục bản nháp. Tệp lẻ và folder cần tải từng lượt
để áp dụng đúng giới hạn; ứng dụng báo rõ khi chọn cả hai, tránh bỏ qua tệp.
Các gợi ý
được đánh số từ bước đầu đến bước cuối. Khi chấp nhận, lựa chọn **Liên kết theo thứ tự**
tạo quan hệ phụ thuộc giữa các bước. Việc sinh từ AI lưu ID tài liệu nguồn và có nút tải nguồn trong chi tiết.
Có thể chọn nguồn cho việc cũ ở **Sửa phân công & chi tiết → Tài liệu nguồn trong đồ án**.

Trưởng nhóm dùng **Sắp xếp quy trình** để đưa các việc về cùng cấp và nối lại thứ tự.
Ứng dụng yêu cầu các việc ở trạng thái có thể chỉnh sửa. Bước có phụ thuộc chỉ bắt đầu
và gửi duyệt sau khi bước trước được xác nhận. Gửi thành công chuyển trạng thái sang
**Chờ duyệt**, đồng thời thông báo cho người duyệt và trưởng nhóm.
Trưởng nhóm có thể duyệt việc của thành viên dù có người duyệt riêng.

## Chọn và xóa công việc

Trưởng nhóm có checkbox thật ở từng hàng và thẻ Kanban. Bấm tên việc vẫn mở chi tiết.
**Chọn các việc đang hiển thị** chỉ chọn phần đang nhìn thấy (tổng quan hiển thị tối đa
8 hàng); **Bỏ chọn** hủy lựa chọn. Có nút **Xóa đã chọn**, biểu tượng xóa riêng từng việc
và **Xóa tất cả (N)** cho toàn nhóm, kể cả việc nằm ngoài bộ lọc.

Hộp xác nhận ghi số việc và các tên sắp xóa. Việc, bằng chứng, file đính kèm và lịch sử
duyệt của các việc được chọn sẽ bị xóa; tài liệu đề bài và tài khoản giữ nguyên. Báo cáo
đã chốt được đánh dấu cần cập nhật. Thao tác này không có hoàn tác trên giao diện.

Khi xóa bước giữa, bước sau nối tới bước trước còn tồn tại; việc con được đưa lên cấp cha
còn tồn tại. Backend kiểm tra quyền trưởng nhóm, phạm vi nhóm và toàn bộ danh sách trước
khi xóa trong một giao dịch. Nếu danh sách thay đổi sau khi mở xác nhận **Xóa tất cả**,
ứng dụng yêu cầu xem lại. Tối đa 1.000 việc mỗi lượt.

Chạy kiểm tra bằng `python -B -m unittest discover -s app/tests -v` từ thư mục gốc repo.

## Đề bài PDF và Word

Cài thư viện đọc PDF bằng `python -m pip install -r requirements.txt` trong thư mục `app`.
Mục **Gợi ý chia việc** nhận TXT, MD, CSV, PDF có văn bản và Word .docx.
Word và PDF tối đa 5 MiB/tệp, tổng file lẻ tối đa 8 MiB/lượt và 12 file.
Văn bản trích xuất được kiểm tra trước khi gửi AI, tổng tối đa 24.000 ký tự.
PDF scan cần nhận dạng chữ (OCR) trước khi dùng. Tệp Word .doc cần lưu thành .docx.
Trong folder, PDF và DOCX được lọc theo giới hạn chung 128 KiB/tệp và 3 MiB/lượt.
Bước sinh việc chờ tối đa 90 giây mỗi model với file lẻ, 120 giây với folder.
Ngân sách đầu ra sinh việc là tối đa 10.000 token để chứa đủ mô tả và trích dẫn
cho tối đa 12 việc. Nếu phản hồi bị cắt, ứng dụng bỏ bản thiếu và thử model dự phòng
ngay trong cùng lượt phân tích.
Phân loại giữ giới hạn riêng. Khi lỗi, giao diện phân biệt hết thời gian chờ,
mất kết nối và phản hồi không phải JSON; tài liệu đã lưu không bị mất.

Nút **Phân tích & Gợi ý việc** đổi chữ theo giai đoạn chuẩn bị, lưu tài liệu và phân tích,
hiện thời gian chờ rồi tự cuộn tới kết quả khi xong. Bấm khi đang tải model sẽ được
xếp chờ, không bị bỏ qua. Bấm lặp khi đang xử lý không tạo yêu cầu AI mới.
Kết quả lịch sử tải chậm không ghi đè kết quả mới. Model đã chọn được giữ khi tải
danh sách model và khi mở lại bản nháp.

## Lưu nháp và kết quả AI

Biểu mẫu tạo/sửa việc, bằng chứng, phản hồi, tạo nhóm, cài đặt nhóm và ghi chú
AI tự lưu sau khoảng nửa giây ngừng nhập. Thông báo **Đã lưu bản nháp** xác nhận
máy chủ đã nhận dữ liệu. Mở lại đúng biểu mẫu sau khi đóng trang hoặc đăng nhập
lại để tiếp tục. File đã chọn được lưu cùng bản nháp, tối đa tổng 8 MiB.
Chữ đang nhập còn có bản tạm trên trình duyệt để hỗ trợ trường hợp tải lại quá nhanh.
Mật khẩu và biểu mẫu đăng nhập được loại khỏi cơ chế lưu nháp.

SQLite lưu bản nháp trong `saved_drafts` và tối đa 20 kết quả AI mỗi loại trong
`ai_history`, theo từng người và nhóm. Mở lại **Gợi ý chia việc** để xem kết quả
gần nhất. Agent điều phối khôi phục kết quả gần nhất khi dữ liệu công việc còn khớp.

## Gửi duyệt và cách dùng Agent

1. Thành viên mở công việc được giao, lưu bằng chứng nếu có rồi bấm
   **Gửi duyệt** ở đầu cửa sổ. Người duyệt được chỉ định nhận thông báo.
2. Khi việc trước chưa được xác nhận, việc con còn mở hoặc việc đang bị chặn,
   nút hiển thị lý do cần xử lý. Người phụ trách phải hoàn tất điều kiện trước khi gửi.
3. Người duyệt xem bằng chứng rồi xác nhận hoặc yêu cầu sửa. Chi tiết việc hiển thị
   thời điểm gửi gần nhất và gửi trước hạn hay trễ hạn.
4. Trên Tổng quan, bấm **Phân tích nhóm**, đọc lý do ưu tiên rồi bấm tên việc
   để xử lý. Agent gợi ý bước tiếp theo, người có quyền thực hiện cập nhật.
   Khung kết quả có thanh cuộn riêng, có thể dùng chuột hoặc phím sau khi chọn khung.

Gợi ý chia việc yêu cầu mỗi mô tả có ba ý ngắn gồm **Mục tiêu**, **Hướng làm** và
**Bàn giao**, kèm căn cứ tài liệu. Thành viên có thể xem hướng triển khai trong chi tiết việc.
