# Kết quả thử nghiệm V2 – mockup hi-fi bấm được

- Số lượt test mô phỏng: **10**
- Nhãn do mô hình tạo: **30/30 nhiệm vụ “Hoàn thành”**. Đây không phải tỷ lệ tự hoàn thành đã được xác minh; một số lời kể mô tả cần hỏi/gợi ý.
- Điểm SUS trung bình: **56.8/100** → D (dưới trung bình) (thấp nhất 32, cao nhất 70)
- Mức độ muốn dùng: **3.1/5**

**Giới hạn V2:** SV009 và SV018 có tổng cộng 6 thời gian 5–6 giây; giữ số gốc nhưng không dùng riêng thời gian trung bình để khẳng định giao diện nhanh hơn trong thực tế.

## Kết quả theo nhiệm vụ

Các cột “Hoàn thành/Cần gợi ý/Thất bại” dưới đây phản ánh **nhãn gốc**, chưa được kiểm định bằng quan sát người dùng. Không dùng hàng này để kết luận khả dụng.
| Nhiệm vụ | Hoàn thành | Cần gợi ý | Thất bại | Thời gian TB |
|---|---|---|---|---|
| NV1: Dán đề bài để AI chia việc, đổi người làm một việc, gắn việc 'Viết chương 2' với file Drive, rồi chốt giao việc | 10 | 0 | 0 | 51s |
| NV2: Xem TeamPulse đã tự ghi nhận hoạt động file chưa, rồi gửi một việc để thành viên khác duyệt | 10 | 0 | 0 | 33s |
| NV3: Mở bảng đóng góp, thêm bằng chứng 'thuyết trình giữa kỳ' cho phần của bạn, rồi gửi cả nhóm xác nhận | 10 | 0 | 0 | 32s |

![nhiệm vụ](bieu_do_test_v2.png)

## Vấn đề chính & đề xuất
| Vấn đề | Số người | Mức độ | Đề xuất |
|---|---|---|---|
| Vị trí và kích thước các nút chính (AI gợi ý, thêm bằng chứng, gửi duyệt) không rõ ràng, khiến người dùng gặp khó khăn trong việc tìm chúng. | 6 | Cao | Tăng kích thước nút, thêm nhãn rõ ràng và đặt ở vị trí dễ thấy hơn. |
| Thiếu hướng dẫn cho người dùng mới, như tooltip hoặc hướng dẫn ngắn, gây nhầm lẫn. | 4 | Trung bình | Thêm tooltip giải thích nhanh khi lần đầu dùng và hướng dẫn 1 phút. |
| Quá trình đính kèm file phức tạp với nhiều bước, biểu tượng nhỏ và thời gian tải chậm. | 6 | Trung bình | Tối ưu quy trình, cho phép kéo thả file và cải thiện tốc độ tải. |
| Thông báo toast ngắn và trạng thái màu (Xanh/Vàng/Đỏ) không rõ ràng, khiến người dùng bỏ lỡ thông báo. | 3 | Thấp | Làm dài thời gian hiện toast và thêm tooltip giải thích trạng thái. |
| Tab điều hướng bị gián đoạn khi sử dụng, ảnh hưởng đến trải nghiệm liên tục. | 3 | Thấp | Rút gọn tab để giảm gián đoạn. |

## Điểm người dùng thích
- Tính năng AI gợi ý việc được nhiều người dùng đánh giá cao và giúp phân công công việc hiệu quả.
- Tự động ghi nhận hoạt động file và tiến độ làm việc giúp theo dõi dễ dàng và minh bạch.
- Ứng dụng tổng thể tiện lợi cho việc quản lý và hợp tác nhóm, đặc biệt với giao diện mockup hi‑fi.

## Feedback Capture Grid
| ➕ Thích | Δ Cần cải thiện |
|---|---|
| • Thanh tab dưới cùng dễ truy cập<br>• Chức năng tự ghi nhận từ Drive/GitHub<br>• Nút '+ Chia việc' luôn hiển thị<br>• Chip người làm, hạn chót, file gắn ngay tại task<br>• Giao diện màu sắc dễ nhìn<br>• Nút '+ Thêm bằng chứng khác' rõ ràng<br>• Không cần nhập tin nhắn nhóm khi chia việc<br>• Giao diện hi-fi màu sắc<br>• Tích hợp Drive và GitHub ngay tại chỗ<br>• Toast xác nhận nhanh<br>• Chức năng chia việc dễ dùng<br>• Màu sắc đẹp, dễ nhìn | • Đặt nút '+ Thêm bằng chứng khác' ở vị trí dễ thấy hơn<br>• Cải thiện phản hồi khi AI gợi ý việc (hiển thị rõ hơn)<br>• Thêm tùy chọn tải file trực tiếp từ thiết bị ngoài Drive/GitHub<br>• Thông báo toast có thể linger lâu hơn để đọc<br>• Cải thiện vị trí nút AI gợi ý<br>• Thêm tooltip hướng dẫn nhanh<br>• Rõ ràng hơn về trạng thái Xanh/Vàng/Đỏ<br>• Cho phép tự động gửi thông báo khi hạn chốt<br>• Rút gọn tab để không bị gián đoạn<br>• Tối ưu tốc độ tải khi gắn file lớn<br>• Giải thích ngắn gọn hơn cho người mới<br>• Nút AI gợi ý việc nên lớn hơn hoặc có biểu tượng dễ thấy |

| ❓ Câu hỏi | 💡 Ý tưởng mới |
|---|---|
| • Có thể tùy chỉnh màu trạng thái không?<br>• AI gợi ý việc dựa trên dữ liệu nào?<br>• Có thể liên kết với Linear không?<br>• Có thể xuất báo cáo theo tuần không?<br>• Nút AI gợi ý việc nằm ở đâu?<br>• Tab 'Nhóm' không hiện ra, có lỗi không?<br>• Làm sao gắn file Drive vào việc?<br>• Nếu không đồng ý (ẩn danh) thì ai biết tôi đã làm?<br>• Tự ghi nhận tính theo % hay số lần chỉnh sửa?<br>• Nếu không có file thì người phụ trách sẽ gửi thông báo như thế nào?<br>• AI gợi ý việc hoạt động như thế nào?<br>• Nút gửi duyệt ở đâu? | • Thêm chế độ 'focus mode' tắt thông báo khi làm việc sâu<br>• Đánh dấu tarea ưu tiên bằng biểu tượng sao<br>• Tích hợp lịch cá nhân để gợi ý thời gian rảnh<br>• Cho phép bình luận trực tiếp trên task mà không cần rời app<br>• Giao diện nhẹ nhàng<br>• Tích hợp với Google Drive<br>• Không bắt buộc nhập hàng ngày<br>• Theo dõi tiến độ nhóm trong project<br>• Quan sát công việc cá nhân<br>• Gửi báo cáo kèm bằng chứng cho giảng viên<br>• Thêm tính năng nhắc nhở qua Zalo tự động<br>• Cho phép comment trực tiếp trên việc |

## Trích lời 'nói to' khi làm nhiệm vụ
- SV003 (NV1): “Em dán đề bài rồi nhấn AI gợi ý việc ạ”
- SV006 (NV1): “Mình thấy vậy thôi, để AI chia xong nha!”
- SV009 (NV1): “À, mình nghĩ chúng ta có thể thử thêm chức năng này thì hay lắm, anh em xem lại nhé.”
- SV012 (NV1): “À, nút AI ở đâu ạ?”
- SV015 (NV1): “Em làm xong, anh/chị check giúp”
- SV018 (NV1): “Ai làm được làm, không được thì nói sớm để tôi lo.”
- SV021 (NV1): “Ôi, AI gợi ý việc này OK lắm, mình chỉ cần đổi người làm và gắn file thôi!”
- SV024 (NV1): “Mình sẽ bấm vào tab Việc của tôi, dán đề bài, bấm AI gợi ý, chọn người làm, gắn file, chốt.”

## Kết luận
TeamPulse là một ứng dụng hữu ích với các tính năng cơ bản được hiểu rõ, nhưng cần cải thiện giao diện để các nút và hướng dẫn rõ ràng hơn. Việc tối ưu vị trí nút, quy trình đính kèm file và thông báo sẽ giúp người dùng mới làm quen dễ dàng hơn. Tổng thể, app có tiềm năng cao nhưng cần tinh chỉnh để trải nghiệm mượt mà hơn.