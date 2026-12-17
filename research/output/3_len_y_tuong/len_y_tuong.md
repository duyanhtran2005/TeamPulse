# Lên ý tưởng

## 1. Brainstorm (30 ý tưởng)
**Hôm nay**
- Tích hợp GitHub API để tự động ghi lại số commit, pull request và lines changed của mỗi thành viên mỗi ngày
- Sử dụng Google Drive activity log để đếm số file đã chỉnh sửa, thời gian mở và bình luận của từng thành viên
- Thu thập tin nhắn Zalo group qua bot để đếm số tin nhắn gửi liên quan đến dự án (từ khóa từ danh sách nhiệm vụ)
- Thêm bot cập nhật không đồng bộ trong Zalo hoặc LINE để hỏi ngắn về công việc và lưu câu trả lời
- Tích hợp Google Calendar để ghi nhận lịch họp và vai trò điều phối hoặc ghi biên bản
- Thiết lập quy tắc tự động: nếu thành viên không có bất kỳ hoạt động nào trên GitHub/Drive trong 48h, hệ thống gửi nhắc nhở nhẹ qua Zalo
- Tạo nút Gửi duyệt để người phụ trách chuyển kết quả cho một thành viên khác xác nhận trước khi tính hoàn thành
- Cho phép bổ sung bằng chứng thủ công cho các đóng góp không có dấu vết số như thuyết trình, họp và liên hệ giảng viên
**Ngày mai**
- Tạo dashboard hiển thị heatmap hoạt động theo ngày/giờ cho mỗi thành viên
- Phát triển extension Chrome tự động ghi lại thời gian mở tài liệu liên quan đến môn học trên trình duyệt
- Áp dụng hệ thống badge nhỏ trong LMS (Moodle) khi thành viên đạt ngưỡng đóng góp nhất định
- Gửi báo cáo tuần tự động qua email cho giảng viên và toàn bộ nhóm mà không cần thành viên nào phải yêu cầu
- Đặt mã QR tại phòng học để sinh viên quét khi bắt đầu và kết thúc buổi làm việc nhóm
- Thêm chế độ ẩn danh trong bảng tổng quan để giảm áp lực xã hội khi xem tình hình chung
- Phát triển trò chơi nội bộ đổi hoạt động thành điểm kinh nghiệm và huy hiệu để khuyến khích tham gia
- Cung cấp màn hình lịch sử hoạt động cho từng file để giảng viên xem ai đã tác động và vào thời điểm nào
- Tích hợp hệ thống nhận diện khuôn mặt khi sinh viên vào phòng làm việc nhóm để ghi lại thời gian xuất hiện
- Tạo bản đồ rủi ro nhóm dựa trên việc trễ, bị chặn và chờ duyệt lâu, kèm giải thích thay vì chấm điểm thành viên
**Tương lai**
- Sử dụng công cụ theo dõi thời gian mã nguồn mở như Toggl, tích hợp qua API để ghi thời gian làm việc trên các tài liệu cụ thể
- Áp dụng AI phân tích nội dung commit để xác định mức độ đóng góp kỹ thuật (complexity, sửa lỗi, thêm tính năng)
- Tạo mô hình điểm số đóng góp kết hợp dữ liệu từ nhiều nguồn (code, document, chat) bằng trọng số cấu hình được giảng viên thiết lập
- Đưa ra gợi ý tự động ‘ai nên làm việc tiếp theo’ dựa trên mức độ đóng góp hiện tại và kỹ năng đã khai báo
- Dùng blockchain nhẹ để lưu mã băm của mỗi bản sửa đổi, giúp lịch sử khó bị thay đổi và có thể truy vết
- Cung cấp API cho giảng viên để truy xuất báo cáo đóng góp dưới dạng CSV/JSON để chấm điểm linh hoạt
- Tạo mẫu báo cáo tự động có phần ‘công bằng’ chỉ ra sự chênh lệch lớn nhất và đề xuất điều chỉnh công việc
- Sử dụng cảm biến âm thanh trên laptop để ước lượng mức độ tham gia cuộc họp trực tuyến mà không lưu nội dung
- Áp dụng học máy để dự đoán rủi ro chậm tiến độ từ các mẫu hoạt động và đưa ra can thiệp sớm
- Đẩy dữ liệu đóng góp vào blockchain thử nghiệm để sinh viên có thể tự kiểm chứng mà không cần bên trung gian ký xác nhận
- Sau mỗi cột mốc, hệ thống hỏi mức độ hài lòng về sự công bằng và đề xuất điều chỉnh cách chia việc cho giai đoạn tiếp theo
- Xuất dòng thời gian bất biến để nhóm hoặc giảng viên xem lại các lần giao việc, gửi duyệt, yêu cầu sửa và xác nhận

## 2. Ý tưởng 'ngớ ngẩn' → đảo thành ý hay
| Ý tưởng ngớ ngẩn | Rút ra |
|---|---|
| Đánh dấu mỗi thành viên bằng màu sắc fluorescent trên áo khi họ tham gia làm việc, mọi người có thể nhìn thấy ngay ai đang ‘đi làm’ | Tạo cảm giác được công nhận ngay lập tức mà không cần công cụ theo dõi phức tạp, tăng động lực trực quan. |
| Áp dụng hệ thống điểm ‘cashback’: mỗi đóng góp được đổi thành điểm có thể rút tiền mặt nhỏ qua ví điện tử, khả năng nhận tiền trực tiếp. | Chuyển đóng góp thành một hình thức ghi nhận rõ ràng, làm giảm cảm giác công sức bị chiếm dụng. |

## 3. Kỹ thuật đảo ngược vấn đề
**Câu hỏi đảo ngược:** Điều gì xảy ra nếu cố tình che toàn bộ dữ liệu đóng góp để giảm áp lực và chỉ dựa vào niềm tin?
| Ý tiêu cực | Đảo thành tích cực |
|---|---|
| Sinh viên cảm thấy mất kiểm soát, lo lắng không biết ai công thực sự. | Giảm căng thẳng và áp lực giám sát, sinh viên thoải mái sáng tạo hơn. |
| Các thành viên có thể lợi dụng sự không minh bạch để thoải mái không làm việc mà không bị phát hiện. | Tín tưởng và trách nhiệm cá nhân được thúc đẩy khi không có sự giám sát. |
| Giảng viên thiếu căn cứ cụ thể để chấm điểm công bằng, dẫn đến tranh chấp. | Thời gian dành cho công việc thực tế tăng vì không cần phải nhập liệu hoặc kiểm tra báo cáo. |

## 4. Yêu cầu vs Ý tưởng
**10 yêu cầu:**
1. Tự động ghi nhận metadata hoạt động từ Google Drive và GitHub mà không yêu cầu check-in hằng ngày.
2. Phân biệt rõ hoạt động, gửi duyệt và hoàn thành được xác nhận.
3. Nhiệm vụ chỉ được cộng vào tiến độ sau khi một thành viên khác xác nhận.
4. Bảo vệ riêng tư: không đọc nội dung file hoặc tin nhắn nhóm và chỉ xin quyền tối thiểu.
5. Nhắc việc riêng, trung lập và cho biết khi dữ liệu đồng bộ có thể chưa đầy đủ.
6. Không xếp hạng thành viên hoặc tự chấm điểm từ số commit, số lần sửa hay số dòng code.
7. Cho phép bổ sung bằng chứng thủ công cho thuyết trình, họp và các đóng góp ngoài hệ thống.
8. Hiển thị tiến độ và rủi ro nhóm kèm lý do dễ hiểu, không bêu tên cá nhân.
9. Báo cáo cuối kỳ phải được nhóm xem, xác nhận và cho phép ghi ý kiến không đồng thuận.
10. Thiết lập nhóm, chia việc và gắn nguồn bằng chứng trong khoảng ba phút trên web di động.

**3 ý tưởng cụ thể:**
- {'y_tuong': 'TeamPulse tạo timeline metadata Drive/GitHub, gắn với nhiệm vụ và dùng quy trình gửi duyệt–xác nhận để tính tiến độ.'}
- {'y_tuong': 'Bot nhắc riêng trước hạn và bảng sức khỏe nhóm giải thích việc sắp hạn, trễ, bị chặn hoặc chờ duyệt lâu.'}
- {'y_tuong': 'Báo cáo đóng góp cuối kỳ tổng hợp nhiệm vụ đã xác nhận, bằng chứng liên quan và ý kiến không đồng thuận để giảng viên xem xét.'}

## 5. SCAMPER
| Chữ | Câu hỏi | Ý tưởng |
|---|---|---|
| S - Thay thế | Thay thế việc nhập tay thời gian làm việc bằng dữ liệu tự động từ các công cụ đã dùng? | Thay bảng check-in thủ công bằng metadata hoạt động Drive/GitHub và bước xác nhận của con người. |
| C - Kết hợp | Kết hợp bằng chứng máy với quyết định của con người như thế nào? | Ghép timeline Drive/GitHub với quy trình gửi duyệt, yêu cầu sửa và xác nhận nhiệm vụ. |
| A - Thích ứng | Có thể thích ứng cách kiểm soát tín hiệu rủi ro từ lĩnh vực khác không? | Dùng màu cảnh báo kiểu Andon cho việc trễ hoặc bị chặn, luôn kèm nguyên nhân và không xếp hạng người. |
| M - Điều chỉnh | Điều chỉnh cách hiển thị để giảm cảm giác bị giám sát như thế nào? | Chỉ hiển thị tiến độ nhiệm vụ đã xác nhận và rủi ro cần hành động, không hiện bảng đếm hoạt động cạnh tranh. |
| P - Dùng vào việc khác | Có thể dùng lịch sử xác nhận vào việc gì khác ngoài theo dõi tiến độ? | Dùng audit log để giải thích thay đổi phân công và hỗ trợ giảng viên xem xét khi có tranh chấp. |
| E - Loại bỏ | Loại bỏ việc hiển thị tên thành viên trong biểu đồ khi nhóm chọn chế độ ẩn danh? | Biểu đồ chỉ hiện biểu tượng và số liệu, không có tên khi chế độ ẩn danh bật. |
| R - Sắp xếp lại | Sắp xếp lại ưu tiên hiển thị để nhóm thấy điều cần xử lý trước? | Đưa việc sắp hạn, bị chặn và chờ duyệt lên đầu; phần bằng chứng chi tiết nằm trong từng nhiệm vụ. |

## 6. Cảm hứng từ sự tương đồng
| Lĩnh vực | Họ làm gì | Áp dụng |
|---|---|---|
| Công nghiệp sản xuất | Hệ thống Andon dùng tín hiệu trực quan để báo sự cố trên dây chuyền mà không cần một người liên tục lên tiếng. | Áp dụng tín hiệu kiểu Andon: khi công việc có rủi ro, bảng nhóm hiện biểu tượng vàng để nhắc mà không công khai chỉ trích cá nhân. |
| Game giáo dục | Nhiều trò chơi giáo dục dùng thanh tiến độ để người chơi thấy tiến trình mà không cần bảng xếp hạng công khai. | Thanh tiến độ đóng góp cá nhân hiển thị riêng trên thiết bị của mỗi sinh viên, chỉ giảng viên có thể xem tổng hợp. |

## 7. Đánh giá & Dot voting
| Ý tưởng | Mong muốn | Khả thi | Bền vững | Phiếu |
|---|---|---|---|---|
| Timeline tự động ghi metadata hoạt động từ Google Drive và GitHub | 5 | 4 | 4 | 8 |
| Quy trình người phụ trách gửi duyệt và thành viên khác xác nhận nhiệm vụ | 4 | 5 | 4 | 7 |
| Bot nhắc việc riêng trước hạn, không công khai phê bình thành viên | 4 | 4 | 5 | 7 |
| Bảng sức khỏe nhóm hiển thị tiến độ đã xác nhận và rủi ro kèm lý do | 4 | 3 | 3 | 6 |
| Cho phép bổ sung bằng chứng thủ công cho thuyết trình, họp và liên hệ giảng viên | 5 | 4 | 5 | 8 |
| AI gợi ý chia việc rồi để cả nhóm chỉnh sửa và chốt trong ba phút | 5 | 4 | 4 | 7 |
| Báo cáo cuối kỳ tổng hợp nhiệm vụ, bằng chứng và xác nhận của nhóm | 5 | 4 | 5 | 9 |
| Audit log và cơ chế ghi ý kiến không đồng thuận để xử lý tranh chấp | 5 | 4 | 5 | 9 |

![ma trận](ma_tran_y_tuong.png)

## 8. Giải pháp chốt: TeamPulse – “Công sức tự lên tiếng – không ai phải 'tố' ai.”
TeamPulse là ứng dụng web tự động ghi nhận bằng chứng hoạt động của từng thành viên trên Google Drive và GitHub mà không yêu cầu check-in hằng ngày. Hoạt động chỉ cho biết có tác động lên tài nguyên; nhiệm vụ chỉ được tính hoàn thành sau khi người phụ trách gửi duyệt và một thành viên khác xác nhận. Hệ thống cho phép bổ sung đóng góp không có dấu vết số, nhắc việc riêng và tạo báo cáo cuối kỳ để cả nhóm cùng xác nhận.

**Lý do chọn:** 

| Tính năng | Mô tả | Giải quyết |
|---|---|---|
| Tự động ghi nhận hoạt động Drive & GitHub | Đọc metadata ai sửa file, lúc nào qua Google Drive Activity API và GitHub API; không đọc nội dung file. | Khó chứng minh mức đóng góp; sợ phải nhắc hoặc tố bạn. |
| Bot nhắc việc riêng qua email/Zalo | Gửi nhắc nhở riêng cho người phụ trách trước hạn 2 ngày và 1 ngày khi việc trễ; không công khai bình luận. | Sợ check-in hằng ngày; lo lắng quên việc và cảm giác bị giám sát. |
| Bảng Sức khỏe nhóm (xanh/vàng/đỏ) | Hiển thị tiến độ chung của nhóm dựa trên nhiệm vụ đã được xác nhận, không hiện số commit hoặc xếp hạng. | Áp lực giám sát cao; muốn thông tin thấp can thiệp mà vẫn biết tình hình toàn bộ. |
| Báo cáo đóng góp cuối kỳ tự động PDF | Tổng hợp nhiệm vụ đã xác nhận và metadata hoạt động liên quan; cho phép mỗi thành viên bổ sung bằng chứng không có dấu vết số như thuyết trình hoặc họp. Thành viên có thể gửi ý kiến không đồng thuận riêng; sau khi nhóm xem xét, hệ thống xuất PDF nộp giảng viên. | Sợ đối đầu; cần bằng chứng minh bạch để giảng viên chấm điểm công bằng. |
| AI gợi ý việc và gắn file khi khởi tạo nhóm | Trưởng nhóm dán đề bài, LLM tách ra danh sách việc, đề xuất người làm và hạn chót, mỗi việc được gắn với file/thư mục Drive hoặc nhánh GitHub; nhóm chỉnh sửa và chốt trong 3 phút. | Tốn thời gian chia việc thủ công và khó liên kết nhiệm vụ với tài liệu cụ thể. |

**Khác biệt:** So với Trello/Notion/Zalo, TeamPulse không yêu cầu thành viên tự cập nhật tiến độ; thay vào đó, hệ thống tự động thu thập dữ liệu từ hoạt động thực trên Drive/GitHub, tạo báo cáo đóng góp đã được nhóm xác nhận để nộp giảng viên, và không đọc tin nhắn nhóm hoặc thực hiện check‑in hằng ngày.
**Công nghệ:** Google Drive Activity API, GitHub API, LLM (GPT-4o-mini) để trích xuất việc từ đề bài, React + TypeScript (PWA) cho giao diện web di động, Firebase Firestore lưu trạng thái nhiệm vụ và lịch sử nhắc nhở, SendGrid API cho email + Zalo Official Account API để gửi nhắc nhở riêng

### Mô hình kinh doanh
| Thành phần | Nội dung |
|---|---|
| khach_hang | ['Sinh viên nhóm đồ án (miễn phí)', 'Giảng viên/Khoa (trả phí để theo dõi nhiều nhóm, tích hợp Moodle)'] |
| gia_tri | Cung cấp minh bạch đóng góp tự động, giảm xung đột, tiết kiệm thời gian chấm điểm và bảo vệ sự hòa khí trong nhóm. |
| kenh | ['Web app truy cập trực tiếp qua trình duyệt', 'Plugin tích hợp vào Moodle cho giảng viên', 'Quảng cáo qua phòng lab CNTT và sự kiện giới thiệu môn học'] |
| doanh_thu | Phí đăng ký hàng năm cho giảng viên/khoa (ví dụ 200.000 VND/nhóm/học kỳ) hoặc gói premium khoa; bản miễn phí cho sinh viên. |
| chi_phi | ['Phát triển và duy trì web app (frontend/backend)', 'Chi phí gọi API Google Drive & GitHub', 'Chi phí máy chủ Firebase/Dịch vụ cloud', 'Chi phí marketing và hỗ trợ khách hàng'] |
| doi_tac | ['Phòng CNTT trường đại học (cung cấp truy cập Moodle)', 'Moodle (plugin tích hợp)', 'Nhà cung cấp dịch vụ email (SendGrid) và Zalo (Official Account API)'] |

### Rủi ro
| Rủi ro | Giảm thiểu |
|---|---|
| Lo ngại về quyền riêng tư khi đọc hoạt động Drive/GitHub | Chỉ đọc metadata ai sửa, lúc nào; không đọc nội dung file hay tin nhắn. Yêu cầu cấp quyền rõ ràng từ mỗi người dùng và cung cấp tùy chọn tắt kết nối Drive/GitHub. |
| Nhóm không dùng Drive/Git (gửi file .zip cho nhau) | Cho phép đính kèm link hoặc tải file thủ công làm bằng chứng; mở rộng tương thích với Dropbox/OneDrive qua API tương tự trong phiên bản sau. |
| Người ít làm cảm thấy bị soi hoặc áp lực | Chỉ hiển thị trạng thái việc (done/late) mà không bình luận, không xếp hạng thành viên. Nhắc nhở được gửi riêng và có tùy chọn ẩn danh trong báo cáo cuối kỳ. |

## 9. Bảng thông tin ý tưởng
| Vấn đề | Phương châm | Giải pháp | Lợi ích |
|---|---|---|---|
| Sinh viên thường phải gánh việc trong đồ án nhóm mà không thể chứng minh công sức công bằng; họ sợ nhắc hoặc tố bạn vì muốn giữ hòa khí và thường im lặng làm thay, dẫn đến cảm giác bất công và giảm động lực. | Thu thập dữ liệu đóng góp tự động từ các nguồn mà sinh viên đã sử dụng (Google Drive, GitHub) mà không yêu cầu nhập tay; cung cấp thông tin thấp can thiệp qua bảng sức khỏe nhóm và nhắc việc riêng; tạo báo cáo đóng góp cuối kỳ sau khi nhóm xác nhận để nộp giảng viên. | TeamPulse tự động ghi nhận ai có hoạt động trên file nào, lúc nào qua Drive Activity API và GitHub API; AI gợi ý việc và gắn nguồn bằng chứng khi khởi tạo nhóm; bot nhắc việc riêng; tiến độ chỉ tính nhiệm vụ đã được người khác xác nhận; báo cáo cuối kỳ cho phép bổ sung bằng chứng ngoài hệ thống và ghi nhận ý kiến không đồng thuận. | ['Giảm gánh nặng phải tự nhắc hoặc tố bạn', 'Cung cấp bằng chứng minh bạch cho giảng viên chấm điểm công bằng', 'Thông tin thấp can thiệp tránh áp lực giám sát', 'Tiết kiệm thời gian chia việc và theo dõi tiến độ', 'Bảo vệ sự hòa khí nhóm mà vẫn đảm nhận trách nhiệm'] |

## 10. Storyboard 6 khung
| Khung | Cảnh | Lời thoại | Cảm xúc |
|---|---|---|---|
| 1 | Phòng học, nhóm sinh viên (Ngân, Thịnh và hai bạn) bắt đầu đồán môn, nhìn đề bài với bối rối về việc chia công việc. | Ngân: "Lần này chúng ta phải chia việc sao cho công bằng, nhưng tôi không muốn phải cứ nhắc mọi người." Thịnh: "Tôi cũng lo nếu mình làm nhiều thì sẽ bị chỉ trích." | Lo lắng, không chắc chắn |
| 2 | Trong quá trình làm việc, Thịnh luôn ở sau để hoàn thành phần của Ngân vì Ngân phải làm thêm việc khác; Ngân cảm thấy bất công nhưng im lặng. | Thịnh (nghĩ trong lòng): "Mình làm thêm nhưng không ai biết." Ngân (định nói rồi ngừng): "..." | Bất lực, cảm giác không được công nhận |
| 3 | Ngân mở TeamPulse trên điện thoại, dán đề bài vào ô nhập; AI gợi ý danh sách việc, đề xuất người làm và gán file/thư mục Drive hoặc nhánh GitHub; nhóm chỉnh sửa và chốt trong 3 phút. | AI: "Đề xuất: 1. Nghiên cứu tài liệu – Thịnh – file Drive ‘Nghiên cứu’. 2. Viết mã – Ngân – nhánh GitHub ‘frontend’..." Ngân: "Được, chúng ta chấp nhận." | Nhẹ nhõm, cảm thấy được hỗ trợ |
| 4 | Trong tuần làm việc, TeamPulse nền tảng ghi nhận tự động mỗi khi Thịnh commit code hoặc Ngân chỉnh sửa file Drive; khi một việc sắp tới hạn, bot gửi nhắc nhở riêng qua email cho Thịnh. | Bot (email): "Nhắc nhở: Việc ‘Viết mã’ còn 2 ngày tới hạn. Vui lòng kiểm tra." Thịnh (đọc email): "Cảm ơn, mình sẽ làm ngay." | An tâm, cảm thấy được nhắc nhẹ mà không bị áp lực |
| 5 | Cuối kỳ, TeamPulse tạo báo cáo đóng góp PDF; mỗi thành viên xem phần của mình, bổ sung bằng chứng thuyết trình và họp; nhóm đồng ý và xuất file; có tùy chọn ẩn danh nếu không đồng ý. | Ngân: "Phần việc của mình đã được xác nhận và có các hoạt động liên quan." Thịnh: "Tôi thêm phần thuyết trình vào mục bằng chứng khác." Cả nhóm: "Đồng ý." | Thỏa mãn, cảm thấy được công nhận |
| 6 | Giảng viên nhận báo cáo PDF từ TeamPulse, chấm điểm dựa trên mức đóng góp minh bạch; nhóm duy trì hòa khí và cảm thấy công bằng trong quá trình học tập. | Giảng viên: "Báo cáo thể hiện rõ nhiệm vụ, bằng chứng và lịch sử xác nhận để tôi xem xét." Nhóm (cười): "Cuối cùng công sức của mọi người đã được trình bày rõ." | Công bằng, nhẹ nhõm và được ghi nhận |