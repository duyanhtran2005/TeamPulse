# TeamPulse – Đặc tả hoạt động, tiến độ và xử lý trường hợp đặc biệt

## Phạm vi bản đang chạy

Bản web trong [app/](app/README.md) sử dụng SQLite. Các mục về đồng bộ Drive/GitHub, thu nhận sự kiện tự động, trọng số tùy chỉnh và chính sách kiểm toán nâng cao dưới đây mô tả định hướng sản phẩm. Demo nhận liên kết và tệp do thành viên chủ động cung cấp. Phần AI chỉ phân tích nội dung được chọn khi người dùng yêu cầu gợi ý.

## 1. TeamPulse là gì?

TeamPulse là công cụ hỗ trợ sinh viên làm đồ án nhóm ghi nhận đóng góp minh bạch mà không phải tự khai báo hằng ngày hoặc công khai “tố” nhau.

Sản phẩm kết hợp ba lớp thông tin:

1. **Bằng chứng hoạt động:** ai đã tác động vào file Drive hoặc kho GitHub nào, vào lúc nào.
2. **Quy trình công việc:** nhiệm vụ do ai phụ trách, hạn chót, phạm vi và trạng thái duyệt.
3. **Xác nhận của con người:** thành viên khác kiểm tra và xác nhận phần việc có thực sự hoàn thành hay không.

TeamPulse không phải công cụ giám sát năng suất và không tự phán xét chất lượng. Vai trò của hệ thống là tập hợp dấu vết, nhắc đúng người, làm rõ trạng thái và lưu lịch sử quyết định của nhóm.

**Slogan:** Công sức tự lên tiếng – không ai phải “tố” ai.

## 2. Các nguyên tắc bất biến

### 2.1. Hoạt động không đồng nghĩa với hoàn thành

TeamPulse phân biệt rõ:

- **Hoạt động:** có dấu vết một người đã tác động vào tài nguyên.
- **Gửi duyệt:** người phụ trách tuyên bố phần việc đã sẵn sàng để kiểm tra.
- **Đã xác nhận:** người có quyền duyệt đã kiểm tra và chấp nhận.
- **Chất lượng:** đánh giá của con người theo tiêu chí nhóm thống nhất; không suy ra từ số lần sửa, số commit hay số dòng code.

Một sự kiện Drive/GitHub có thể đưa nhiệm vụ từ “Chưa bắt đầu” sang “Đang làm”, nhưng không được tự đưa nhiệm vụ sang “Đã xác nhận”.

### 2.2. Tiến độ dựa trên việc đã được xác nhận

**Trong ứng dụng hiện tại**, tiến độ bằng số việc đã xác nhận chia cho số việc chưa hủy, làm tròn thành phần trăm. Khi không còn việc nào để tính, giao diện hiển thị dấu gạch ngang. Mỗi việc cha và mỗi việc con đều tính một đơn vị. Ví dụ, hai việc con đã xác nhận và một việc cha đang chờ duyệt cho kết quả 2/3, tức 67%. Nên tạo việc cha có đầu ra riêng, chẳng hạn bản tổng hợp cuối cùng.

**Phương án mở rộng khi áp dụng trọng số**

```text
Tiến độ nhóm = Tổng trọng số nhiệm vụ Đã xác nhận
                ----------------------------------- × 100%
                Tổng trọng số nhiệm vụ đang tính
```

- Nếu nhóm chưa đặt trọng số, mỗi nhiệm vụ có trọng số bằng nhau.
- Nhiệm vụ đã hủy không nằm trong mẫu số.
- Nhiệm vụ “Đang làm”, “Sẵn sàng duyệt”, “Cần sửa”, “Bị chặn” hoặc “Trễ hạn” chưa đóng góp vào phần trăm hoàn thành.
- Việc thay đổi trọng số sau khi bắt đầu phải có lý do, được ghi lịch sử và hiển thị cho cả nhóm.

### 2.3. Dữ liệu máy cung cấp bằng chứng; con người đưa ra quyết định

Backend có thể biết “A có hoạt động trên file X lúc 20:10”, nhưng không được kết luận:

- A đã sửa đúng phần được giao.
- Nội dung sửa là tốt, đúng hoặc đủ.
- A bỏ ra nhiều công sức hơn B.
- Nhiệm vụ đã hoàn thành.

### 2.4. Minh bạch nhưng không bêu tên

- Nhắc việc được gửi riêng cho người phụ trách.
- Bảng nhóm hiển thị trạng thái công việc, không gắn nhãn “lười”, “kém” hay xếp hạng thành viên.
- Báo cáo cuối kỳ nêu bằng chứng và trạng thái xác nhận, không tạo điểm đóng góp tự động.
- Khi có tranh chấp, TeamPulse cung cấp lịch sử để nhóm hoặc giảng viên xem xét; hệ thống không đóng vai trọng tài cuối cùng.

### 2.5. Quyền truy cập tối thiểu

- Chỉ xin các quyền cần thiết cho nguồn bằng chứng người dùng chủ động kết nối.
- Việc gắn link không cấp quyền tự đọc tài liệu, mã nguồn hay tin nhắn. Chế độ AI có thể đọc trích đoạn mã nguồn trong thư mục được chọn.
- Không dùng dữ liệu nhóm để huấn luyện mô hình nếu chưa có đồng thuận riêng, rõ ràng.
- Người dùng có thể ngắt kết nối và yêu cầu xóa dữ liệu theo chính sách lưu trữ.

## 3. TeamPulse đọc gì và không đọc gì?

| Nguồn | TeamPulse có thể ghi nhận | TeamPulse không được mặc định đọc/suy ra |
|---|---|---|
| Google Drive | Tài khoản thực hiện, file/thư mục liên quan, loại hoạt động nền tảng cung cấp, thời điểm, đường dẫn/ID tài nguyên | Nội dung văn bản, từng câu đã sửa, chất lượng, thời gian thực sự bỏ ra |
| GitHub | Tài khoản, repository, branch/PR/commit/issue liên quan, loại sự kiện, thời điểm, ID/URL | Chất lượng code, độ khó, công sức từ số dòng hoặc số commit |
| Bằng chứng thủ công | Người gửi, mô tả, link/tệp đính kèm, thời điểm, người xác nhận | Tự động coi mô tả là đúng hoặc đã hoàn thành |
| Tin nhắn | Không đọc trong MVP | Nội dung Zalo, Messenger, Discord, email riêng của nhóm |

Luồng AI tách riêng với theo dõi hoạt động. Người dùng cần rà soát nội dung trước khi gửi tới nhà cung cấp AI.

## 4. Vai trò và quyền hạn

| Vai trò | Quyền chính |
|---|---|
| Thành viên | Xem việc của nhóm, liên kết tài khoản của mình, thêm bằng chứng, gửi duyệt việc được giao, phản hồi báo cáo |
| Người phụ trách nhiệm vụ | Cập nhật phạm vi, báo bị chặn, gửi duyệt và sửa lại khi bị trả về |
| Người duyệt | Chấp nhận hoặc yêu cầu sửa, phải để lại lý do khi trả về |
| Trưởng nhóm | Tạo nhóm, mời thành viên, chốt kế hoạch, phân công/reassign, chọn reviewer, xử lý thay đổi phạm vi |
| Giảng viên/cố vấn | Chỉ xem báo cáo hoặc xử lý tranh chấp khi nhóm cấp quyền; không mặc định xem dữ liệu thời gian thực |
| Quản trị hệ thống | Vận hành kỹ thuật theo nguyên tắc tối thiểu; không tự ý xem nội dung riêng của nhóm |

Một người có thể mang nhiều vai trò, nhưng không được tự xác nhận việc của chính mình, trừ nhóm chỉ có một người hoặc chế độ ngoại lệ đã được công khai trong audit log.

## 5. Các đối tượng dữ liệu cốt lõi

- **Group:** nhóm, môn học, học kỳ, múi giờ, thành viên và chính sách duyệt.
- **MemberIdentity:** một thành viên và các danh tính Google/GitHub đã xác minh.
- **Task:** tên việc, mô tả, người phụ trách, reviewer, hạn, trọng số, phạm vi, trạng thái.
- **EvidenceSource:** file/thư mục Drive, repository/branch/PR GitHub hoặc nguồn thủ công được liên kết.
- **EvidenceEvent:** sự kiện hoạt động bất biến đã chuẩn hóa từ nguồn ngoài.
- **Submission:** lần người phụ trách gửi việc để duyệt, kèm bằng chứng được chọn và ghi chú.
- **Review:** kết quả chấp nhận hoặc yêu cầu sửa cho một lần gửi cụ thể.
- **TaskStatusEvent:** lịch sử chuyển trạng thái, người thực hiện, thời điểm và lý do.
- **Dispute:** ý kiến không đồng thuận/khiếu nại và trạng thái xử lý.
- **ContributionReport:** ảnh chụp dữ liệu tại thời điểm xuất báo cáo, kèm phiên bản và xác nhận của nhóm.

## 6. Luồng hoạt động từ đầu đến cuối

### 6.1. Tạo nhóm và chốt kế hoạch

1. Người tạo nhóm trở thành trưởng nhóm và gửi liên kết mời. Người nhận đăng nhập để tham gia.
2. Trưởng nhóm nhập danh sách việc hoặc xem gợi ý AI và chọn việc cần tạo.
3. Trưởng nhóm đặt người phụ trách, người duyệt, hạn và các quan hệ giữa công việc. Mỗi việc con có thể được giao cho một người khác nhau.

### 6.1.1. Phân cấp, phụ thuộc và lịch

- **Việc cha** chờ tất cả việc con được xác nhận hoặc hủy trước khi gửi duyệt hay hủy. Nếu muốn mở lại một việc con đã xác nhận, cần rút duyệt hoặc mở lại các việc cha đang khóa, theo thứ tự từ trên xuống. Việc đã hủy không thể mở lại.
- **Việc phụ thuộc** chỉ được gửi duyệt khi việc trước đã xác nhận. Các liên kết phải cùng nhóm. Backend từ chối vòng chờ, kể cả khi kết hợp cả hai loại quan hệ.
- **Lịch deadline** hiển thị hạn đồ án và hạn từng việc theo tháng. Lọc theo người phụ trách và trạng thái, mở chi tiết từ lịch hoặc xem riêng các việc chưa đặt hạn.

### 6.2. Gắn nguồn bằng chứng

Mỗi nhiệm vụ có thể gắn một hoặc nhiều nguồn:

- File hoặc thư mục Google Drive.
- Repository, branch, pull request hoặc issue GitHub.
- Link/tệp/mô tả bằng chứng thủ công.

Một nguồn có thể gắn với nhiều nhiệm vụ. Khi đó hoạt động chỉ được hiển thị là “liên quan”; hệ thống không tự phân bổ công sức cho một nhiệm vụ cụ thể.

### 6.3. Thu nhận hoạt động

1. Connector nhận webhook hoặc đồng bộ định kỳ.
2. Backend kiểm tra chữ ký/quyền truy cập, chuẩn hóa actor, target, action và thời gian.
3. Dùng ID nguồn để loại sự kiện trùng.
4. Ghép danh tính nền tảng với thành viên đã xác minh.
5. Liên kết sự kiện với các nhiệm vụ có cùng nguồn.
6. Hiển thị hoạt động và thời điểm đồng bộ gần nhất.

Hoạt động đầu tiên có thể chuyển việc “Chưa bắt đầu” thành “Đang làm”. Các hoạt động sau không làm tăng phần trăm tiến độ.

### 6.4. Nhắc việc

- Nhắc riêng trước hạn theo cấu hình, mặc định 2 ngày và 1 ngày.
- Nếu quá hạn mà chưa “Đã xác nhận”, gắn cờ “Trễ hạn”; không tự đánh giá con người.
- Nếu dữ liệu nguồn đang lỗi hoặc đồng bộ chậm, lời nhắc phải nói rõ, không khẳng định “bạn chưa làm”.
- Thành viên được tắt/bớt nhắc trong giới hạn chính sách của nhóm.

### 6.5. Gửi duyệt và xác nhận

1. Người phụ trách chọn **Gửi duyệt**, thêm ghi chú và chọn bằng chứng liên quan.
2. Backend tạo một `Submission` bất biến và chuyển việc sang “Sẵn sàng duyệt”.
3. Reviewer chọn:
   - **Chấp nhận:** chuyển sang “Đã xác nhận”.
   - **Yêu cầu sửa:** ghi lý do, chuyển sang “Cần sửa”.
4. Khi người phụ trách bắt đầu sửa, việc trở lại “Đang làm”; lần gửi sau tạo submission mới.

**Theo dõi duyệt trong bản web.** Hàng chờ xếp việc chờ lâu nhất lên đầu. Từ 48 giờ tính từ lần gửi gần nhất, trang tổng quan hiển thị cảnh báo. Rút hoặc trả việc sẽ đưa việc ra khỏi hàng chờ. Gửi lại bắt đầu tính giờ mới. Nếu thiếu sự kiện gửi, giao diện báo chưa ghi nhận thời điểm. Cảnh báo không tự duyệt và không tăng tiến độ.

### 6.6. Báo cáo đóng góp

Bản web mở **In / Lưu PDF** khi tất cả thành viên xác nhận cùng phiên bản còn hiệu lực. Thay đổi quan hệ cha–con làm bản đã gửi hết hiệu lực. Việc nâng cấp thêm cột rỗng hoặc hiển thị thời gian chờ không làm mất hiệu lực phiếu cũ.

1. Hệ thống tổng hợp nhiệm vụ, trạng thái, các lần duyệt và bằng chứng liên quan.
2. Mỗi người xem phần của mình, bổ sung đóng góp ngoài hệ thống như họp, thuyết trình, phỏng vấn hoặc liên hệ giảng viên.
3. Cả nhóm xác nhận bản báo cáo.
4. Người không đồng ý có thể ghi ý kiến riêng; danh tính có thể ẩn với thành viên khác nhưng phải có cơ chế chống lạm dụng và có thể hiện cho giảng viên theo chính sách đã thông báo.
5. Báo cáo xuất ra phải ghi thời điểm, phiên bản và tình trạng xác nhận; không được sửa ngược lịch sử sau khi xuất.

## 7. Máy trạng thái nhiệm vụ

```text
Chưa bắt đầu
    ├── có hoạt động / cập nhật thủ công ──> Đang làm
    └── hủy có lý do ─────────────────────> Đã hủy

Đang làm
    ├── gửi duyệt ────────────────────────> Sẵn sàng duyệt
    ├── báo phụ thuộc chưa giải quyết ────> Bị chặn
    └── hủy có lý do ─────────────────────> Đã hủy

Bị chặn
    ├── giải quyết trở ngại ──────────────> Đang làm
    └── hủy có lý do ─────────────────────> Đã hủy

Sẵn sàng duyệt
    ├── reviewer chấp nhận ───────────────> Đã xác nhận
    ├── reviewer yêu cầu sửa ─────────────> Cần sửa
    └── người gửi rút yêu cầu ────────────> Đang làm

Cần sửa
    └── bắt đầu sửa ──────────────────────> Đang làm

Đã xác nhận
    └── mở lại có lý do ──────────────────> Đang làm
```

“Trễ hạn” là một cờ thời gian, không phải trạng thái thay thế. Một việc có thể vừa “Đang làm” vừa “Trễ hạn”.

Mọi chuyển trạng thái phải lưu: trạng thái cũ, trạng thái mới, người/tác nhân thay đổi, thời gian máy chủ, lý do và đối tượng liên quan.

## 8. Trường hợp nhiều người cùng làm một Google Doc/Sheet

Đây là trường hợp bình thường, không phải lỗi.

Ví dụ nhóm dùng một file `BaoCao.docx`, trong đó An làm Chương 2 và Bình làm Chương 3:

- Hai nhiệm vụ có thể cùng gắn file đó.
- Mỗi nhiệm vụ có `scope_note`: “Chương 2” và “Chương 3”.
- TeamPulse hiển thị An/Bình đều có hoạt động trên file chung.
- Vì MVP không đọc nội dung, hệ thống không biết hoạt động nào thuộc chính xác chương nào.
- An và Bình tự gửi phần việc của mình để reviewer kiểm tra.
- Chỉ nhiệm vụ được reviewer chấp nhận mới cộng vào tiến độ.

Với Google Sheet, nhóm có thể ghi “tab Chi phí”, “vùng B2:H20” hoặc named range. Đây là mô tả phối hợp do người dùng nhập, không phải phạm vi backend đã tự xác minh.

Nếu cả nhóm cùng viết xen kẽ một phần và không thể tách trách nhiệm, nên tạo nhiệm vụ đồng sở hữu. Khi đó nhóm phải chọn một trong hai chính sách:

- Một reviewer ngoài danh sách đồng sở hữu xác nhận; hoặc
- Tất cả đồng sở hữu xác nhận chéo, và ít nhất một người không phải người gửi cuối cùng chấp nhận.

## 9. Cách hiển thị sức khỏe nhóm

TeamPulse nên tách hai chỉ số:

- **Tiến độ:** tỷ lệ việc đã xác nhận theo mục 2.2.
- **Rủi ro:** tín hiệu cần chú ý như việc sắp hạn, trễ, bị chặn, chờ duyệt lâu hoặc mất kết nối dữ liệu.

Màu sức khỏe không được suy trực tiếp từ số lần hoạt động. Một quy tắc MVP có thể là:

- **Xanh:** không có việc trễ/bị chặn nghiêm trọng; tiến độ phù hợp với thời gian còn lại.
- **Vàng:** có việc sắp hạn chưa gửi duyệt, chờ duyệt quá lâu, hoặc nguồn dữ liệu đang gián đoạn.
- **Đỏ:** có nhiệm vụ đường găng trễ hạn/bị chặn, hoặc tiến độ xác nhận thấp hơn ngưỡng nhóm đã đặt.
- **Xám:** chưa đủ dữ liệu để đánh giá.

UI luôn phải giải thích nguyên nhân của màu; không chỉ hiển thị màu mà không có lý do.

## 10. Quy tắc backend bắt buộc

### 10.1. Nhận sự kiện an toàn

- Xác minh webhook/signature nếu nền tảng hỗ trợ.
- Trả lời webhook nhanh rồi xử lý bất đồng bộ qua hàng đợi.
- Lưu `source_event_id` hoặc khóa idempotency; nhận lại cùng sự kiện không được tạo bản ghi kép.
- Có retry với backoff, dead-letter queue và cảnh báo vận hành.
- Có job đối soát định kỳ để bù sự kiện bị bỏ lỡ.
- Hỗ trợ phân trang và checkpoint đồng bộ; không giả định một lần gọi lấy đủ lịch sử.
- Dùng thời gian máy chủ để ghi nhận lúc nhận; giữ riêng thời gian sự kiện do nguồn cung cấp.
- Sự kiện đến sai thứ tự không được làm lùi trạng thái do con người đã xác nhận.

### 10.2. Bất biến và audit

- `EvidenceEvent`, `Submission`, `Review`, `TaskStatusEvent` là bản ghi append-only về mặt nghiệp vụ.
- Sửa thông tin hiển thị phải tạo phiên bản mới hoặc sự kiện hiệu chỉnh, không âm thầm ghi đè lịch sử.
- Mọi thao tác nhạy cảm như đổi người phụ trách, trọng số, reviewer, deadline, mở lại hoặc hủy việc đều có audit log.
- Báo cáo đã xuất tham chiếu snapshot; thay đổi sau đó tạo phiên bản báo cáo mới.

### 10.3. Danh tính

- Người dùng tự xác minh tài khoản Google/GitHub của mình.
- Một người có thể có nhiều email/username; alias phải được xác nhận.
- Tài khoản chưa ghép được hiển thị “chưa xác định”, không tự gán theo tên giống nhau.
- Tài khoản dùng chung không đủ độ tin cậy để quy hoạt động cho cá nhân.
- Bot/system account phải được đánh dấu, không tính như đóng góp của người nếu chưa có quy tắc rõ ràng.

### 10.4. Quyền đồng thời

- Dùng optimistic locking/version cho Task để tránh hai người ghi đè trạng thái nhau.
- Nút duyệt phải kiểm tra lại quyền và phiên bản ở phía server.
- Hai reviewer thao tác đồng thời: quyết định hợp lệ đầu tiên được áp dụng; quyết định sau nhận thông báo dữ liệu đã thay đổi và có thể tạo nhận xét mới.
- Không tin dữ liệu vai trò, actor hoặc trạng thái do client tự gửi nếu có thể suy ra từ session/backend.

## 11. Ma trận edge case và cách xử lý

### 11.1. Công việc và bằng chứng

| Trường hợp | Cách hệ thống xử lý | Có tăng tiến độ? |
|---|---|---|
| Nhiều người sửa cùng một file | Ghi đúng actor ở cấp file; để reviewer đối chiếu phạm vi | Không |
| Một file gắn nhiều nhiệm vụ | Gắn sự kiện là “có liên quan” với tất cả; không tự chia công sức | Không |
| Một nhiệm vụ gắn nhiều file/repo | Tổng hợp theo nhiệm vụ, loại trùng theo ID sự kiện | Không |
| Chỉ sửa chính tả/định dạng | Ghi hoạt động, không suy ra mức độ đóng góp | Không |
| Mở/xem file nhưng không sửa | Chỉ hiển thị nếu nguồn và chính sách cho phép; không coi là đóng góp | Không |
| Người khác làm thay | Ghi đúng người thực hiện; reviewer quyết định ghi nhận nhiệm vụ | Chỉ sau duyệt |
| Đóng góp không có dấu vết số | Cho thêm bằng chứng thủ công và cần người khác xác nhận | Chỉ sau duyệt |
| Bằng chứng thủ công thiếu link/tệp | Cho gửi nếu nhóm cho phép nhưng gắn nhãn “mô tả chưa kiểm chứng” | Chỉ sau duyệt |
| Cùng một bằng chứng dùng cho nhiều việc | Cảnh báo trùng; reviewer xác nhận phạm vi, không nhân số đóng góp | Chỉ từng việc đã duyệt |
| Bằng chứng bị xóa sau khi gửi | Giữ metadata/snapshot cho phép; gắn “nguồn không còn truy cập được” | Không đổi tự động |
| Có sửa đổi sau khi đã xác nhận | Gắn “có cập nhật sau xác nhận”; không tự mở lại, reviewer có thể mở lại | Không đổi tự động |
| Copy file làm mất lịch sử | Xem file mới là nguồn mới; cho liên kết thủ công và giải thích khoảng trống | Không |
| Đổi tên/di chuyển file | Theo dõi bằng ID ổn định; cập nhật tên/đường dẫn hiển thị | Không |
| File nằm ngoài quyền của một thành viên | Hiển thị quyền không đủ; hướng dẫn chủ sở hữu cấp quyền hoặc dùng bằng chứng khác | Không |

### 11.2. Gửi duyệt và xác nhận

| Trường hợp | Cách hệ thống xử lý | Có tăng tiến độ? |
|---|---|---|
| Gửi duyệt quá sớm | Reviewer yêu cầu sửa; giữ lịch sử lần gửi | Không |
| Gửi duyệt không có hoạt động máy | Cho phép vì có thể là việc offline, nhưng yêu cầu ghi chú/bằng chứng thủ công | Chỉ sau duyệt |
| Người dùng tự duyệt việc của mình | Chặn ở backend | Không |
| Nhóm một người | Cho tự xác nhận nhưng gắn nhãn ngoại lệ | Có |
| Reviewer cũng là đồng tác giả chính | Cảnh báo xung đột; đề nghị reviewer khác | Chỉ khi chính sách nhóm cho phép |
| Reviewer vắng mặt/rời nhóm | Trưởng nhóm chỉ định người thay; lưu lý do và lịch sử | Không cho tới khi duyệt |
| Reviewer không phản hồi | Nhắc riêng; sau ngưỡng cho phép escalated tới trưởng nhóm, không tự chấp nhận | Không |
| Hai reviewer quyết định khác nhau | Áp dụng chính sách đã chốt: tất cả đồng ý hoặc đa số; ghi cả hai ý kiến | Theo chính sách |
| Hai thao tác duyệt đồng thời | Backend dùng version; quyết định hợp lệ đầu tiên thắng, người sau được báo | Tối đa một lần |
| Người gửi rút yêu cầu | Chuyển lại Đang làm nếu chưa có quyết định; giữ submission cũ | Không |
| Duyệt khống/thông đồng | Không thể ngăn hoàn toàn; hiển thị audit, phát hiện mẫu bất thường, cho khiếu nại/giảng viên xem | Vẫn theo duyệt nhưng có cờ |
| Mở lại việc đã xác nhận | Yêu cầu lý do; tạo trạng thái mới, không xóa lần duyệt cũ | Loại khỏi tiến độ hiện tại |

### 11.3. Thay đổi kế hoạch

| Trường hợp | Cách hệ thống xử lý | Ảnh hưởng tiến độ |
|---|---|---|
| Đổi người phụ trách giữa chừng | Lưu thời điểm bàn giao; bằng chứng cũ vẫn thuộc actor thật | Tính theo trạng thái việc |
| Một người rời nhóm | Thu hồi quyền, giữ lịch sử; phân công lại việc mở | Không tự đổi |
| Thành viên tham gia muộn | Chỉ đồng bộ lịch sử theo phạm vi/quyền đã công bố; không gán hoạt động cũ cho họ | Không |
| Thêm việc con | Giữ việc cha, tính từng việc chưa hủy theo mục 2.2 | Mẫu số tăng |
| Gộp nhiều nhiệm vụ | Lưu liên kết việc nguồn; tránh đếm kép trọng số/hoàn thành | Tính lại có audit |
| Hủy nhiệm vụ | Bắt buộc lý do và quyền phù hợp; loại khỏi mẫu số | Có thể thay đổi % |
| Thêm nhiệm vụ giữa dự án | Thêm vào mẫu số từ thời điểm chốt thay đổi | Có thể giảm % |
| Đổi trọng số/deadline | Hiển thị trước/sau, người đổi và lý do | Trọng số có thể đổi % |
| Việc phụ thuộc bị chậm | Cho gắn quan hệ phụ thuộc và trạng thái Bị chặn; không quy lỗi tự động | Không |
| Deadline rơi vào múi giờ khác/DST | Lưu UTC và múi giờ nhóm; UI hiển thị ngày giờ đầy đủ | Không |

### 11.4. Đồng bộ Drive và GitHub

| Trường hợp | Cách hệ thống xử lý | Có tăng tiến độ? |
|---|---|---|
| Sự kiện trùng | Loại trùng bằng ID/idempotency key | Không |
| Sự kiện đến trễ/sai thứ tự | Sắp theo thời gian nguồn để hiển thị; không ghi đè trạng thái nghiệp vụ | Không |
| API hết quota hoặc tạm lỗi | Retry, hiển thị “đồng bộ chậm” và thời điểm thành công gần nhất | Không |
| Webhook bị mất | Job đối soát/polling bù dữ liệu | Không |
| Người dùng thu hồi quyền | Dừng đồng bộ, cảnh báo rõ, giữ audit theo chính sách | Không |
| Token hết hạn | Yêu cầu kết nối lại; không kết luận không có hoạt động | Không |
| Revision Drive bị gộp/thiếu | Hiển thị dữ liệu có thể không đầy đủ; cho bằng chứng thủ công | Không |
| Activity Drive chứa nhiều actor/target | Chuẩn hóa thành quan hệ sự kiện nhưng giữ bản gốc để truy vết | Không |
| Commit được rebase/squash | Tránh xem SHA cũ và mới là hai đóng góp nếu nhận diện được; ưu tiên PR/merge context | Không |
| Force-push/xóa branch | Giữ sự kiện đã nhận, gắn tài nguyên hiện không tồn tại | Không |
| Commit đồng tác giả | Hiển thị author/co-author theo metadata; không tự chia phần trăm công sức | Không |
| Commit bằng email chưa xác minh | Gắn “chưa xác định” tới khi thành viên xác nhận alias | Không |
| Bot/CI tạo commit | Gắn bot; không quy cho người kích hoạt nếu không có quy tắc minh bạch | Không |
| Fork/private repository | Chỉ đọc khi người dùng có quyền và kết nối đúng repo; báo khoảng trống quyền | Không |
| Làm nhầm branch/repo | Ghi hoạt động ngoài phạm vi riêng, cho người dùng liên kết nếu reviewer đồng ý | Không |

### 11.5. Gian lận, công bằng và tranh chấp

| Trường hợp | Cách hệ thống xử lý |
|---|---|
| Spam commit/sửa file để tạo hoạt động | Không dùng số lượng hoạt động làm điểm hay tiến độ; có thể gộp sự kiện để giảm nhiễu |
| Một commit lớn so với nhiều commit nhỏ | Không so sánh công sức bằng số commit; reviewer đánh giá đầu ra |
| Dùng tài khoản của người khác | Cảnh báo tài khoản dùng chung; yêu cầu xác nhận nhóm, không tuyên bố danh tính chắc chắn |
| Trưởng nhóm đổi phân công để thiên vị | Audit công khai mọi thay đổi; thành viên có quyền phản hồi/khiếu nại |
| Ép thành viên xác nhận báo cáo | Cho gửi ý kiến không đồng thuận riêng và lưu trạng thái chưa đồng thuận |
| Khiếu nại ẩn danh bị lạm dụng | Rate limit, yêu cầu lý do/bằng chứng; ẩn với nhóm nhưng có quy tắc người được xem |
| Mâu thuẫn không giải quyết được | Đóng gói timeline và bằng chứng để giảng viên xem; TeamPulse không tự xử thắng/thua |
| Dữ liệu không đầy đủ | Báo mức độ bao phủ nguồn; không trình bày “không thấy” thành “không làm” |

### 11.6. Riêng tư, bảo mật và vòng đời dữ liệu

| Trường hợp | Cách hệ thống xử lý |
|---|---|
| Người dùng không đồng ý kết nối Drive/GitHub | Vẫn tham gia nhóm, dùng bằng chứng thủ công; không gây bất lợi tự động |
| Link/tệp bằng chứng chứa dữ liệu nhạy cảm | Cảnh báo trước khi chia sẻ, giới hạn người xem và cho gỡ quyền |
| Thành viên rời nhóm | Ngừng quyền xem dữ liệu mới; lịch sử cần thiết cho báo cáo được giữ theo chính sách |
| Yêu cầu xóa tài khoản | Xóa/ẩn danh dữ liệu cá nhân có thể xóa; bảo toàn audit tối thiểu theo cam kết đã thông báo |
| Nhóm giải thể/kết thúc học kỳ | Cho xuất dữ liệu, sau thời hạn lưu trữ thì xóa hoặc ẩn danh |
| Lộ token hoặc webhook secret | Thu hồi/rotate ngay, ghi sự cố, kiểm tra truy cập và thông báo bên bị ảnh hưởng |
| Xuất báo cáo chia sẻ nhầm người | Link có quyền/hết hạn; cho thu hồi; không tạo link công khai mặc định |

## 12. Thông báo phải dùng ngôn ngữ trung lập

Nên dùng:

- “Chưa ghi nhận hoạt động từ nguồn đã kết nối.”
- “Dữ liệu Drive đang chậm 2 giờ; có thể chưa đầy đủ.”
- “Nhiệm vụ chưa được xác nhận.”
- “Đang chờ Nguyễn Văn B duyệt.”
- “Có cập nhật sau lần xác nhận gần nhất.”

Không nên dùng:

- “Bạn chưa làm gì.”
- “Thành viên này đóng góp kém.”
- “3 commit = 30% công việc.”
- “AI xác nhận nội dung đã đạt chất lượng.”

## 13. Điều TeamPulse có thể và không thể tuyên bố

### Có thể tuyên bố

- Nguồn đã kết nối ghi nhận một hoạt động bởi một danh tính tại một thời điểm.
- Một nhiệm vụ đã được gửi duyệt, trả lại hoặc xác nhận bởi ai và khi nào.
- Phần trăm nhiệm vụ theo trọng số đã được xác nhận.
- Dữ liệu nào có thể thiếu do quyền hoặc lỗi đồng bộ.

### Không thể tuyên bố

- Không có activity nghĩa là người đó không làm.
- Nhiều activity hơn nghĩa là đóng góp tốt hơn.
- Một người viết chính xác đoạn nào trong file chung nếu không đọc nội dung.
- Một nhiệm vụ đạt chất lượng chỉ vì có file/commit.
- Báo cáo hệ thống là bằng chứng tuyệt đối không thể tranh cãi.

## 14. Phạm vi MVP và phần để sau

### MVP nên có

- Tạo nhóm, thành viên, nhiệm vụ, assignee, reviewer, hạn và trọng số.
- Gắn Drive/GitHub và bằng chứng thủ công.
- Timeline metadata cấp file/repo.
- Máy trạng thái, gửi duyệt, xác nhận/yêu cầu sửa và audit log.
- Nhắc riêng, cảnh báo trễ/bị chặn/mất đồng bộ.
- Báo cáo đóng góp có xác nhận và ý kiến không đồng thuận.
- Quyền tối thiểu, ngắt kết nối và chính sách lưu trữ.

### Sau MVP

- Đồng sở hữu nhiệm vụ và nhiều reviewer với chính sách biểu quyết.
- Tích hợp LMS/Moodle và bảng giảng viên.
- Phát hiện bất thường để cảnh báo, không tự kết tội.
- Phân tích nội dung chỉ khi có đồng thuận riêng.
- Kênh nhắc Zalo/Teams/Slack tùy API và quyền.

## 15. Tiêu chí nghiệm thu tối thiểu

1. Một activity không thể tự làm nhiệm vụ thành “Đã xác nhận”.
2. Người thực hiện không thể tự duyệt việc của mình ở nhóm nhiều người.
3. Sự kiện webhook gửi lại không tạo bản ghi hoặc tiến độ kép.
4. Sự kiện đến trễ không làm lùi trạng thái do người dùng đã quyết định.
5. Mọi đổi assignee, reviewer, deadline, trọng số và trạng thái đều truy vết được.
6. Mất kết nối phải được hiển thị; hệ thống không biến thiếu dữ liệu thành kết luận tiêu cực.
7. File chung cho phép nhiều nhiệm vụ/phạm vi nhưng không giả vờ biết ai sửa phần nào.
8. Mở lại hoặc hủy việc làm tiến độ tính lại đúng và giữ lịch sử cũ.
9. Báo cáo đã xuất giữ nguyên snapshot và cho tạo phiên bản mới.
10. Người dùng có thể dùng bằng chứng thủ công nếu không kết nối nền tảng.
11. UI không có xếp hạng, điểm năng suất hoặc ngôn ngữ bêu tên.
12. Nhóm có đường xử lý phản đối và đưa tranh chấp cho giảng viên.

## 16. Bộ test quan trọng

- Hai người sửa cùng file, gửi duyệt hai nhiệm vụ khác nhau.
- Người làm bấm gửi duyệt khi chưa có activity.
- Reviewer trả lại hai lần rồi chấp nhận lần ba.
- Người làm thử gọi API tự duyệt nhiệm vụ của mình.
- Hai reviewer bấm quyết định trái ngược cùng lúc.
- Cùng webhook được gửi lại ba lần.
- Sự kiện cũ đến sau khi nhiệm vụ đã xác nhận.
- Thu hồi quyền Google giữa lúc đồng bộ.
- Đổi tên, di chuyển rồi xóa file đã gắn.
- Rebase/squash/force-push GitHub.
- Đổi assignee giữa chừng; người cũ và người mới đều có activity.
- Tách/gộp/hủy nhiệm vụ sau khi dự án đã có tiến độ.
- Mở lại việc đã xác nhận và xuất báo cáo phiên bản mới.
- Người không kết nối nguồn vẫn thêm đóng góp thủ công.
- Thành viên phản đối báo cáo và gửi bằng chứng riêng.
- Nhóm một người tự xác nhận với nhãn ngoại lệ.

## 17. Cách giải thích ngắn khi thuyết trình

> TeamPulse không đánh đồng việc có chỉnh sửa với việc đã hoàn thành. Drive và GitHub chỉ cung cấp bằng chứng rằng một người đã có hoạt động trên tài nguyên nào đó. Người phụ trách phải gửi duyệt và một thành viên khác xác nhận thì nhiệm vụ mới được cộng vào tiến độ. Với file chung, nhóm ghi phạm vi để phối hợp nhưng hệ thống không giả vờ biết ai đã sửa chính xác phần nào. Nhờ vậy TeamPulse tăng minh bạch mà vẫn để con người đánh giá chất lượng và xử lý ngoại lệ.

## 18. Quyết định sản phẩm cần kiểm chứng với người dùng thật

Các quy tắc trên là thiết kế đề xuất, chưa phải kết luận nghiên cứu. `ver2_realhuman` cần kiểm tra ít nhất:

- Sinh viên có chấp nhận quy trình gửi duyệt–xác nhận hay thấy quá nhiều bước?
- Ai nên là reviewer để vừa nhanh vừa công bằng?
- Trọng số nhiệm vụ có dễ thống nhất hay tạo thêm tranh cãi?
- Cách xử lý việc chung/đồng sở hữu nào dễ hiểu nhất?
- Mức chi tiết metadata nào đủ minh bạch nhưng không gây cảm giác bị theo dõi?
- Cơ chế phản đối ẩn danh có tạo cảm giác an toàn và có bị lạm dụng không?
- Nhắc trước hạn bao lâu và qua kênh nào là phù hợp?
- Giảng viên cần xem mức dữ liệu nào để xử lý tranh chấp?

## 19. Tài liệu kỹ thuật tham khảo

- [Google Drive Activity API – mô hình dữ liệu](https://developers.google.com/workspace/drive/activity/v2/datamodel): activity có actor, target, action và thời gian; một activity có thể được tổng hợp từ nhiều hành động.
- [Google Drive API – theo dõi changes](https://developers.google.com/workspace/drive/api/guides/about-changes): change phản ánh trạng thái tài nguyên thay đổi, không phải phần nội dung chi tiết đã sửa.
- [Google Drive API – quản lý revisions](https://developers.google.com/workspace/drive/api/guides/manage-revisions): revision của Docs/Sheets/Slides có thể bị gộp hoặc không trả đủ lịch sử dài.
- [GitHub – webhook best practices](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks): xác minh secret, xử lý bất đồng bộ, dùng delivery ID chống trùng và bù sự kiện thất bại.
- [GitHub – event types](https://docs.github.com/en/rest/using-the-rest-api/github-event-types): danh sách loại sự kiện và payload mà tích hợp có thể nhận.

---

**Quy tắc cập nhật:** Khi thay đổi cách TeamPulse ghi nhận hoạt động, tính tiến độ, duyệt việc hoặc xử lý ngoại lệ, sửa file này trước; sau đó đồng bộ `concept.md`, `test_plan.yaml` và prototype của hai phiên bản nếu thay đổi ảnh hưởng trải nghiệm người dùng.
