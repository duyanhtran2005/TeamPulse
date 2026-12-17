# Kết quả thử nghiệm V1 – wireframe low-fi (đen trắng, chưa có thanh tab)

- Số lượt test mô phỏng: **10**
- Nhãn do mô hình tạo: **30/30 nhiệm vụ “Hoàn thành”**. Đây không phải tỷ lệ tự hoàn thành đã được xác minh; một số lời kể mô tả cần hỏi/gợi ý.
- Điểm SUS trung bình: **31.2/100** → F (kém) (thấp nhất 25, cao nhất 38)
- Mức độ muốn dùng: **2.3/5**

**Giới hạn V1:** nguyên mẫu không cho đổi người/gắn file ở M3 và không có Gửi duyệt/Chờ duyệt ở M4. Vì vậy NV1 và NV2, theo định nghĩa đầy đủ trong `test_plan.yaml`, không thể tính là hoàn thành trọn vẹn.

## Kết quả theo nhiệm vụ

Các cột “Hoàn thành/Cần gợi ý/Thất bại” dưới đây phản ánh **nhãn gốc**, chưa được kiểm định bằng quan sát người dùng. Không dùng hàng này để kết luận khả dụng.
| Nhiệm vụ | Hoàn thành | Cần gợi ý | Thất bại | Thời gian TB |
|---|---|---|---|---|
| NV1: Dán đề bài để AI chia việc, đổi người làm một việc, gắn việc 'Viết chương 2' với file Drive, rồi chốt giao việc | 10 | 0 | 0 | 98s |
| NV2: Xem TeamPulse đã tự ghi nhận hoạt động file chưa, rồi gửi một việc để thành viên khác duyệt | 10 | 0 | 0 | 54s |
| NV3: Mở bảng đóng góp, thêm bằng chứng 'thuyết trình giữa kỳ' cho phần của bạn, rồi gửi cả nhóm xác nhận | 10 | 0 | 0 | 86s |

![nhiệm vụ](bieu_do_test_v1.png)

## Vấn đề chính & đề xuất
| Vấn đề | Số người | Mức độ | Đề xuất |
|---|---|---|---|
| Nút "Chia việc" không dễ thấy (vị trí, kích thước). | 8 | Cao | Thêm nút "Chia việc" dạng button nổi bật ở trang nhóm hoặc tab dưới, kích thước đủ lớn, vị trí cố định. |
| Navigation menu sâu (3 cấp) và thiếu bottom tab bar. | 8 | Trung bình | Thêm bottom tab bar 4 mục chính (Trang nhóm, Việc của tôi, Báo cáo, Cài đặt) để thay thế menu hamburger, làm giảm bước truy cập. |
| Nút (+ Thêm bằng chứng khác) nhỏ, không rõ và thiếu tùy chọn "Không đồng ý (ẩn danh)". | 6 | Trung bình | Tăng kích thước nút (+ Thêm bằng chứng khác) và làm nổi bật, đồng thời thêm nút "Không đồng ý (ẩn danh)" ngay cạnh "Gửi nhóm xác nhận". |
| M3 không cho đổi assignee hoặc gắn file ngay, phải vào từng việc sau khi chốt. | 4 | Cao | Cho phép đổi assignee và gắn file ngay tại M3 (trước khi chốt), hiển thị các nút "Đổi người" và "Đính kèm file". |
| Thiếu filter/sort và thông báo push. | 5 | Thấp | Thêm filter và sắp xếp cho danh sách việc và bảng đóng góp, và triển khai thông báo push khi có cập nhật từ thành viên. |

## Điểm người dùng thích
- Tự động nhận và ghi nhận file từ Drive/GitHub.
- Gửi duyệt nhanh (một cú bấm).
- Giao diện trực quan, hiển thị hoạt động rõ ràng.

## Feedback Capture Grid
| ➕ Thích | Δ Cần cải thiện |
|---|---|
| • Tự động ghi nhận hoạt động từ Drive và GitHub giúp em không phải nhập tay nhiều.<br>• Progress bar và màu trạng thái giúp em nắm được tình trạng nhóm ngay một mirada.<br>• Có thể gán file trực tiếp từ Drive hoặc nhánh GitHub vào việc.<br>• Tự ghi nhận từ Drive & GitHub giúp mình không phải hand-check<br>• Nút 'Không đồng ý (ẩn danh)' giúp mình bày tỏ ý kiến mà không sợ xung đột<br>• Progress bar và màu trạng thái giúp mình nắm được tiến độ nhanh<br>• Auto-track hoạt động từ Drive/GitHub - không phải check-in hàng ngày, phù hợp thực tập bận rộn<br>• AI gợi ý việc từ đề bài - tiết kiệm thời gian chia task thủ công<br>• Cơ chế 'hoạt động ≠ hoàn thành' + cần người khác xác nhận - tránh free-ride khá tốt<br>• Xuất PDF nộp GV trực tiếp - tiện cho đồ án cuối kỳ<br>• progress bar tự cập nhật<br>• tự ghi nhận từ Drive/GitHub | • Thêm thanh tab dưới cùng để truy cập nhanh vào Việc của tôi, Báo cáo, Chia việc thay vì phải mở menu ☰.<br>• Đặt nút 'AI gợi ý việc' ở vị trí nổi bật (góc trên cùng hoặc dưới cùng của màn hình Chia việc) để không cần cuộn.<br>• Rút gọn quy trình thêm bằng chứng: nút lớn '+ Thêm bằng chứng' và hỗ trợ kéo thả file.<br>• Cho phép thay đổi người làm nhiều việc cùng berlots thay vì phải vào từng việc.<br>• Thêm thông báo push khi có sự cập nhật từ thành viên khác để em không phải thường xuyên kiểm tra Zalo.<br>• Thêm thanh tab dưới cùng để truy cập nhanh vào Việc của tôi, Báo cáo<br>• Đặt nút 'Chia việc' ở nơi dễ thấy hơn, không phải ở cuối trang nhóm<br>• Rút gọn đường dẫn vào Bảng đóng góp, không phải qua 3 cấp menu<br>• Hiển thị tooltip hoặc hướng dẫn khi lần đầu sử dụng<br>• Thiếu bottom tab bar - navigation qua menu ☰ 3 cấp quá sâu, đặc biệt 'Bảng đóng góp' lồng 3 lớp<br>• Nút 'Chia việc' để cuối trang chữ nhỏ, dễ bỏ lỡ<br>• M3 hiển thị cho phép đổi người/gắn file nhưng thực tế không bấm được - gây hiểu lầm là bug |

| ❓ Câu hỏi | 💡 Ý tưởng mới |
|---|---|
| • Có thể thay đổi nhiều người làm cùng lúc trong một thao tác không?<br>• Có thể thiết lập nhắc nhở tự động khi deadline sắp đến không?<br>• Có thể xuất báo cáo theo tuần hoặc theo sprint không?<br>• AI gợi ý việc dựa trên dữ liệu nào?<br>• Làm sao tôi biết việc nào đã được xác nhận rồi?<br>• Sau khi gắn file và bấm 'Chốt & giao việc', còn cần làm gì nữa?<br>• Có thể thay đổi người làm nhiều việc cùng một lúc không?<br>• Khi AI gợi ý việc xong, có thể chỉnh sửa tên việc/mô tả/hạn chót ngay trên M3 không, hay phải chốt xong mới sửa?<br>• Cơ chế 'người khác xác nhận' - nếu nhóm 5 người thì cần bao nhiêu người xác nhận? Có quy tắc majority không?<br>• Auto-track từ GitHub: nhận diện theo commit message, branch name, hay PR title? Có map được với việc cụ thể không?<br>• Khi xuất PDF nộp GV - format có theo mẫu chuẩn trường không? Có tùy chỉnh header/footer không?<br>• có thông báo push không? | • Đ tích hợp với Google Calendar để tự động tạo sự kiện deadline.<br>• Cho phép ghi âm ngắn voice note như bằng chứng cho phần thuyết trình.<br>• Thêm biểu đồ nhiệt thể hiện mức độ đóng góp của mỗi thành viên qua thời gian.<br>• Cho tùy chọn ẩn danh khi phản đối đóng góp nhưng vẫn lưu lại lý do.<br>• Thêm tính năng nhắc nhở cá nhân qua Zalo<br>• Cho phép bình luận trực tiếp trên file trong app<br>• Cho phép tạo bản tóm tắt công việc hàng tuần để gửi GV<br>• Cho phép xuất báo cáo dưới dạng ảnh ngoài PDF<br>• Thêm bottom tab bar 4 mục: Trang nhóm | Việc của tôi | Báo cáo | Cá nhân<br>• Trên M3: disable visual cho các nút 'Đổi người', 'Gắn file' + tooltip 'Chỉnh sửa sau khi chốt tại Việc của tôi'<br>• Thêm quick action: swipe trái/phải trên task item ở M4 để 'Gửi duyệt', 'Xem chi tiết', 'Gắn file' nhanh<br>• Bảng đóng góp (M5): thêm column 'Tỷ lệ đúng hạn (%)', sort giảm dần để GV nhìn nhanh ai làm tốt |

## Trích lời 'nói to' khi làm nhiệm vụ
- SV003 (NV1): “À, chỗ nút AI nằm ở đâu ạ? Em cuộn xuống mới thấy ạ.”
- SV006 (NV1): “À, mình tìm nút chia việc không thấy cả...”
- SV009 (NV1): “À ơi, nút 'Chia việc' để ở cuối trang mà chữ nhỏ quá, mình lướt qua mất 3 lần mới thấy 😅 À, M3 này nó không cho đổi người làm à? Vừa nãy bấm hoài vào tên người làm mà nó không phản ứng, mình tưởng bị lag. Rồi mới nhớ đọc lại constraint: 'chưa gắn được file và chưa đổi được người làm (phải vào từng việc sau)'. Thiết kế này hơi misleading đấy, để nút bấm mà không cho bấm thì người dùng cứ tưởng bug. À, mình nghĩ chúng ta có thể thử thêm trạng thái disabled hoặc tooltip cho các nút chưa khả dụng thì hay lắm, anh em xem lại nhé 🤔”
- SV012 (NV1): “à sao không thấy nút chia việc à”
- SV015 (NV1): “À, nút này ở đâu vậy?”
- SV018 (NV1): “Chức năng này còn mockup à? Đổi người làm không được, gắn file Drive cũng không được, để tôi chốt luôn cho đỡ mất thời gian.”
- SV021 (NV1): “À, ra là link chữ ở dưới cùng à... Mình tưởng là nút bấm. Và M3 này sao không cho đổi người, không cho gắn file ngay? Phải chốt xong mới vào sửa à?”
- SV024 (NV1): “À, nút Chia việc ở cuối trang à?”

## Kết luận
Người dùng đánh giá cao tính năng tự động hóa file và giao diện trực quan, nhưng vẫn gặp khó khăn trong việc định vị nút chính và tùy chọn quan trọng. Cải thiện navigation và bổ sung các state UI sẽ làm tăng tính sử dụng và thuyết phục người dùng dùng app này.