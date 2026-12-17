# Dàn ý slide thuyết trình 10 phút

> Làm slide trên Canva/Google Slides/PowerPoint theo dàn ý này. Mỗi slide ít chữ, 1 hình lớn.

## Slide 1: Mở đầu bằng câu chuyện  ⏱ 0:30
- “[SV001 | khảo sát] Cuối kỳ trước, thằng member nhận làm API thì im lặng luôn. Tớ check 11h đêm ko commit thì tag nhẹ, nó bảo để mai. Sáng deadline 3h sáng nó push một cục code, conflict hết repo, tớ phải thức trắng đêm merge, deploy. Giờ điểm nhóm vẫn chia đều 10/10.”
- Đề tài: Minh bạch đóng góp và chia việc trong đồ án nhóm của sinh viên
- 🖼 Hình: `—`

🗣 **Lời nói:** Chào mọi người, hôm nay chúng ta sẽ cùng khám phá vấn đề minh bạch đóng góp trong đồ án nhóm và cách TeamPulse giải quyết nó.

## Slide 2: Vấn đề  ⏱ 0:45
- 33% chọn "Năm 3" ở câu "Bạn là sinh viên năm mấy?"
- 80% chọn "2-3" ở câu "Học kỳ này bạn có bao nhiêu môn có đồ án/bài tập nhóm?"
- 47% chọn "Làm đúng phần được giao" ở câu "Trong nhóm, bạn thường đóng vai trò nào?"
- 🖼 Hình: `1_thau_cam/bieu_do/q6.png`

🗣 **Lời nói:** Đầu tiên, bối cảnh: sinh viên CNTT tại TP.HCM thường làm 2‑4 đồ án nhóm mỗi học kỳ, phối hợp qua Zalo, Google Drive và GitHub.

## Slide 3: Quy trình 5 bước mô phỏng  ⏱ 0:30
- Thấu cảm → Xác định → Ý tưởng → Nguyên mẫu → Thử nghiệm
- 30 phiếu khảo sát · 10 phỏng vấn · 20 lượt test · tất cả mô phỏng bằng LLM
- 🖼 Hình: `—`

🗣 **Lời nói:** Khi một thành viên không hoàn thành nhiệm vụ, những người còn lại phải làm thay, nhưng điểm nhóm lại chia đều, gây bất công và áp lực.

## Slide 4: Thấu cảm  ⏱ 0:45
- Thành viên không làm hoặc làm trễ gây áp lực làm thay
- Sợ xung đột, im lặng, không dám báo giảng viên
- Muốn công cụ tự động ghi nhận đóng góp, minh bạch
- Muốn chia điểm cá nhân dựa trên đóng góp thực tế
- 🖼 Hình: `2_xac_dinh_van_de/empathy_map.png`

🗣 **Lời nói:** Khảo sát mô phỏng cho thấy 57% sinh viên thường phải làm thay phần việc của người khác, trong khi chỉ 3% hài lòng với cách chia việc hiện tại.

## Slide 5: Persona & Journey  ⏱ 0:45
- Ngân - Người Gánh Team Tận Tụy: Tôi chọn làm thay vì sợ nếu báo ra hoặc confrontation thì nhóm sẽ mất uy tín.
- Thịnh - Người Tối Ưu Hóa Nỗ Lực: Tôi không quan tâm điểm nhóm chia đều hay không, miễn tên mình có trong danh sách tác giả.
- 🖼 Hình: `2_xac_dinh_van_de/journey_map.png`

🗣 **Lời nói:** Vấn đề cốt lõi là thiếu một công cụ ghi nhận đóng góp tự động, minh bạch và không đòi hỏi check‑in hàng ngày.

## Slide 6: Insight → POV → HMW  ⏱ 1:00
- Khi thành viên không làm việc, những thành viên khác cảm thấy phải làm thay và lo lắng.
- POV: Sinh viên hay phải gánh việc trong đồ án nhóm cần được ghi nhận công sức công bằng mà không phải tự đi nhắc hay tố bạn, bởi vì họ muốn giữ hòa khí và bảo vệ kết quả chung nên thường im lặng làm thay dù cảm thấy bất công.
- HMW: Làm thế nào để bằng chứng đóng góp tự xuất hiện, để không ai phải là người lên tiếng một mình?
- 🖼 Hình: `—`

🗣 **Lời nói:** Chúng tôi đề xuất TeamPulse – một ứng dụng web tự động ghi nhận hoạt động trên Google Drive và GitHub, tính nhiệm vụ hoàn thành sau khi có duyệt và xác nhận.

## Slide 7: Lên ý tưởng  ⏱ 0:45
- 30 ý tưởng → SCAMPER → dot voting → 1 giải pháp
- 🖼 Hình: `3_len_y_tuong/ma_tran_y_tuong.png`

🗣 **Lời nói:** Quy trình thiết kế theo d.school: Empathize, Define, Ideate, Prototype, Test – giúp chúng tôi hiểu sâu nhu cầu và tạo ra giải pháp phù hợp.

## Slide 8: Storyboard  ⏱ 0:30
- 1. Phòng học, nhóm sinh viên (Ngân, Thịnh và hai bạn) bắt đầu đồán môn, nhìn đề bài với bối rối về việc chia công việc.
- 2. Trong quá trình làm việc, Thịnh luôn ở sau để hoàn thành phần của Ngân vì Ngân phải làm thêm việc khác; Ngân cảm thấy bất công nhưng im lặng.
- 3. Ngân mở TeamPulse trên điện thoại, dán đề bài vào ô nhập; AI gợi ý danh sách việc, đề xuất người làm và gán file/thư mục Drive hoặc nhánh GitHub; nhóm chỉnh sửa và chốt trong 3 phút.
- 4. Trong tuần làm việc, TeamPulse nền tảng ghi nhận tự động mỗi khi Thịnh commit code hoặc Ngân chỉnh sửa file Drive; khi một việc sắp tới hạn, bot gửi nhắc nhở riêng qua email cho Thịnh.
- 5. Cuối kỳ, TeamPulse tạo báo cáo đóng góp PDF; mỗi thành viên xem phần của mình, bổ sung bằng chứng thuyết trình và họp; nhóm đồng ý và xuất file; có tùy chọn ẩn danh nếu không đồng ý.
- 6. Giảng viên nhận báo cáo PDF từ TeamPulse, chấm điểm dựa trên mức đóng góp minh bạch; nhóm duy trì hòa khí và cảm thấy công bằng trong quá trình học tập.
- 🖼 Hình: `prototype/anh/storyboard.png`

🗣 **Lời nói:** Phiên bản V1 đã đạt SUS 31.2, V2 cải thiện lên 56.8, đồng thời tỉ lệ hoàn thành 100%, chứng tỏ tính khả dụng và tiềm năng cải thiện công bằng.

## Slide 9: Demo TeamPulse  ⏱ 1:30
- Tự động ghi nhận hoạt động Drive & GitHub
- Bot nhắc việc riêng qua email/Zalo
- Bảng Sức khỏe nhóm (xanh/vàng/đỏ)
- Báo cáo đóng góp cuối kỳ tự động PDF
- AI gợi ý việc và gắn file khi khởi tạo nhóm
- 🖼 Hình: `Video quay prototype 60–90 giây`

🗣 **Lời nói:** Những bài học rút ra: tự động hoá minh bạch, tích hợp liền mạch, và phản hồi liên tục là chìa khóa thành công.

## Slide 10: Kết quả thử nghiệm  ⏱ 1:30
- SUS: 31 → 57
- Hoàn thành: 100% → 100%
- Thay đổi chính V1 → V2
- 🖼 Hình: `5_thu_nghiem/so_sanh_v1_v2.png`

🗣 **Lời nói:** Tuy nhiên, chúng tôi chỉ dựa trên dữ liệu mô phỏng, chưa có kiểm chứng thực tế và còn hạn chế về bảo mật dữ liệu.

## Slide 11: Khả thi & kinh doanh  ⏱ 0:45
- Google Drive Activity API, GitHub API, LLM (GPT-4o-mini) để trích xuất việc từ đề bài, React + TypeScript (PWA) cho giao diện web di động
- Phí đăng ký hàng năm cho giảng viên/khoa (ví dụ 200.000 VND/nhóm/học kỳ) hoặc gói premium khoa; bản miễn phí cho sinh viên.
- 🖼 Hình: `—`

🗣 **Lời nói:** Kế hoạch phát triển tiếp theo: mở rộng tích hợp, thêm phân tích đóng góp và thực hiện thử nghiệm thực tế với sinh viên.

## Slide 12: Bài học & cảm ơn  ⏱ 0:30
- Minh bạch đóng góp cần được tự động hoá để giảm gánh nặng ghi chép thủ công.
- Công bằng trong đánh giá cá nhân ảnh hưởng trực tiếp tới động lực và chất lượng sản phẩm nhóm.
- Sự tích hợp liền mạch với công cụ hiện có (Drive, GitHub) tăng khả năng chấp nhận của người dùng.
- 🖼 Hình: `—`

🗣 **Lời nói:** Cảm ơn các bạn đã lắng nghe, mong nhận được phản hồi và hỗ trợ để TeamPulse có thể giúp sinh viên làm việc nhóm công bằng hơn.
