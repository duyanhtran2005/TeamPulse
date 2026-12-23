# TeamPulse Web App (`app/`)

Ứng dụng web đầy đủ cho **TeamPulse**: giao diện SaaS Dashboard (Sidebar, 4 thẻ KPI, bảng công việc & Kanban 4 cột, tìm kiếm/lọc, modal chi tiết) kết nối trực tiếp máy chủ Python + SQLite + AI đa model.

## Tính năng chính
- **7 trạng thái công việc** (`todo`, `in_progress`, `in_review`, `changes_requested`, `blocked`, `confirmed`, `cancelled`) + **Bảng cột Kanban 4 cột** + tìm kiếm nhanh (`/`).
- **Người duyệt riêng (`reviewer`)** cho từng công việc (nhóm nhiều người không được tự duyệt việc của mình) và **phụ thuộc việc trước (`depends_on`)**.
- **Đăng nhập linh hoạt** bằng `username` hoặc `email`, đăng ký tài khoản thật, mời thành viên qua link và cập nhật hồ sơ/ảnh đại diện.
- **Trợ lý AI đa model + backup**: hỗ trợ chọn file lẻ (`.txt`, `.md`, `.csv`, `.pdf`, `.docx`), import cả thư mục dự án, hoặc nhập ghi chú ngữ cảnh. Ưu tiên **Blue LLM** (`gemini-decision-1` lọc phạm vi, `gemini-4-hydrogen` cho file lẻ, `gemini-4-neon` cho phân tích sâu cả folder) và dự phòng cuối bằng **3 model OpenRouter**.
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
