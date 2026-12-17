# TeamPulse – Tài liệu tổng hợp đồ án Tư duy Thiết kế

**Slogan:** *Công sức tự lên tiếng – không ai phải "tố" ai.*

Tài liệu này tổng hợp trọn bộ nội dung đồ án **TeamPulse** theo quy trình 5 bước Design Thinking, bao gồm đầy đủ 30 phiếu khảo sát, 10 biên bản phỏng vấn chi tiết, phân tích vấn đề, lên ý tưởng, nguyên mẫu và kết quả thử nghiệm V1–V2. Xem [hướng dẫn sử dụng thư mục theo vai trò](README.md), [đặc tả hoạt động & xử lý ngoại lệ](SPEC.md) và [prototype bấm được](output/4_prototype/index.html).

### Mục lục

- [1. Tổng hợp TeamPulse theo 5 bước](#tom-tat)
- [2. Bộ câu hỏi khảo sát](#bo-cau-hoi)
- [3. Thống kê khảo sát theo 13 câu](#ket-qua-khao-sat)
- [4. Đủ 30 phiếu khảo sát theo mã](#phieu)
- [5. Kịch bản phỏng vấn 6 phần](#kich-ban)
- [6. Tổng hợp phỏng vấn và trích dẫn](#phong-van)
- [7. 10 biên bản phỏng vấn chi tiết](#bien-ban)
- [8. Xác định vấn đề](#xac-dinh)
- [9. Lên ý tưởng](#y-tuong)
- [10. Nguyên mẫu TeamPulse](#prototype)
- [11. Thử nghiệm V1](#thu-nghiem-v1)
- [12. Thử nghiệm V2](#thu-nghiem-v2)

---

<a id="tom-tat"></a>

## 1. Tổng hợp TeamPulse theo 5 bước

### 1. Thấu cảm

Khảo sát tập trung vào cách sinh viên chia việc, phản ứng khi một phần việc bị trễ và mức sẵn lòng chia sẻ dữ liệu. Phỏng vấn đi sâu vào tình huống theo trình tự từ nhận đề, chia việc, xử lý lúc có vướng mắc đến khi nộp bài.

| Câu | Kết quả khảo sát (n = 30) |
|---|---:|
| Q5. Hài lòng với cách chia việc, chọn mức 4–5 | 1/30 (3%) |
| Q6. Thường phải làm thay, chọn mức 4–5 | 17/30 (57%) |
| Q7. Gặp việc không làm hoặc làm trễ | 28/30 (93%) |
| Q7. Khó chứng minh đóng góp khi chấm điểm | 23/30 (77%) |
| Q8. Chọn im lặng làm thay | 14/30 (47%) |
| Q9. Ngại báo giảng viên, chọn mức 4–5 | 23/30 (77%) |
| Q10. Muốn công cụ ghi nhận đóng góp, chọn mức 4–5 | 22/30 (73%) |
| Q11. Chấp nhận lịch sử Drive, commit GitHub, tin nhắn nhóm | 27/30 (90%), 13/30 (43%), 9/30 (30%) |

Q4, Q7 và Q11 cho chọn nhiều đáp án. Tỷ lệ làm tròn đến số nguyên. Xem [bảng thống kê & biểu đồ](#ket-qua-khao-sat), [đủ 30 phiếu khảo sát](#phieu) và [file CSV gốc](output/1_thau_cam/khao_sat.csv).

### 2. Xác định vấn đề

**Quan sát:** SV001 và SV022 kể việc phải sửa phần của bạn để nộp đúng hạn. SV004 giải thích vì sao ngại đối đầu, còn SV013 cho thấy việc nhắc quá dày cũng có thể khiến thành viên cảm thấy bị kiểm soát.

**Insight:** Khi hạn nộp đến gần, làm thay có thể là cách nhanh để bảo vệ kết quả chung. Đến lúc cần làm rõ ai phụ trách, nhóm thiếu một lịch sử chung để xem lại và người đã làm thay ngại tự đứng ra giải thích.

**POV:** Sinh viên thường xuyên gánh thêm việc trong đồ án nhóm cần có cách ghi nhận phần việc công bằng, vì họ muốn giữ hòa khí và bảo vệ kết quả chung.

**HMW trọng tâm:** Làm thế nào để dấu vết đóng góp được ghi nhận ngay trong lúc làm việc, để thành viên không phải tự lên tiếng một mình vào cuối kỳ?

<a id="tu-bang-chung"></a>

#### Từ bằng chứng đến quyết định thiết kế

| Nhận định | Nguồn để đối chiếu | Quyết định thiết kế |
|---|---|---|
| Chậm tiến độ có thể dồn việc sang người khác khi gần hạn. | Q6: 17/30 chọn mức 4–5. Q7: 28/30 chọn có người trễ hoặc không làm. [SV001](#sv001) kể lúc phải tự ghép lại phần việc gần sáng. | Hiện hạn và trạng thái từng việc, nhắc riêng trước hạn. |
| Một số thành viên ngại báo giảng viên vì lo ảnh hưởng quan hệ và kết quả chung. | Q9: 23/30 chọn mức 4–5. [SV004](#sv004) kể cả trường hợp tự xử lý và trường hợp phải nhờ giảng viên. | Cho nhóm đối chiếu bằng chứng và xác nhận trong nhóm trước. |
| Mong muốn có dấu vết tự động đi cùng lo ngại về giám sát. | Q10: 22/30 chọn mức 4–5. Ở Q11, 27/30 chọn lịch sử Drive, 9/30 chọn phương án dùng tin nhắn để tóm tắt. [SV016](#sv016) nêu cả lợi ích và áp lực khi hiển thị đóng góp. | Dùng metadata từ nguồn mà nhóm cấp quyền, giới hạn phạm vi hiển thị và tránh xếp hạng. |
| Nhu cầu công bằng về điểm xuất hiện trong một số tình huống. | [SV010](#sv010) mong điểm phản ánh phần việc. Câu mở Q13 của SV019 muốn giảng viên có căn cứ để xem xét. | Cung cấp bản tổng hợp đã xác nhận. Quyết định chấm điểm thuộc về giảng viên. |
| Cập nhật nhiều nơi có thể làm tăng công điều phối. | [SV007](#sv007) kể chuyện nhóm quên cập nhật Notion. Q13 của SV026 ưu tiên bản tổng hợp từ Drive và GitHub. | Gắn nguồn ngay tại nhiệm vụ và cho thêm bằng chứng thủ công khi cần. |

Bảng này nối trực tiếp bằng chứng nghiên cứu với quyết định thiết kế. Tra số liệu tại [thống kê khảo sát](#ket-qua-khao-sat), [30 phiếu khảo sát](#phieu) và [10 biên bản phỏng vấn](#bien-ban).

[Affinity, 3 HMW, Persona và POEMS](#xac-dinh) · [Empathy Map](output/2_xac_dinh_van_de/empathy_map.png) · [Journey Map](output/2_xac_dinh_van_de/journey_map.png)

### 3. Lên ý tưởng

Các phương án được triển khai qua brainstorm, SCAMPER, ma trận và storyboard. TeamPulse kết hợp danh sách nhiệm vụ, lịch sử hoạt động từ Drive/GitHub, nhắc riêng và xác nhận chéo. Nhóm có thể bổ sung bằng chứng họp, thuyết trình hoặc việc ngoại tuyến. Đây là hướng thiết kế để giảm công ghi chép và cung cấp thông tin cho nhóm khi đối chiếu.

| Góc nhìn | Điều cần trình bày |
|---|---|
| Trải nghiệm | Kiểm tra người làm có tìm được việc, thêm được bằng chứng và hiểu ai có quyền duyệt không |
| Kỹ thuật | Khi được cấp quyền, tích hợp lấy metadata từ nguồn liên kết. Với file dùng chung, nhóm ghi phạm vi như “Chương 2” và người duyệt đối chiếu phần đó |
| Kinh doanh | Giả thuyết: miễn phí cho sinh viên và cung cấp bảng quản lý nhiều nhóm cho khoa hoặc giảng viên. Khả năng chi trả còn cần kiểm tra |

Tiến độ tính theo tổng trọng số nhiệm vụ đã xác nhận chia tổng trọng số nhiệm vụ đang tính. Hoạt động trên file và gửi duyệt là hai bước trước khi xác nhận. Bảng đóng góp cần cả nhóm xác nhận trước khi xuất. [Đặc tả và edge case](SPEC.md) · [30 ý tưởng và SCAMPER](#y-tuong) · [Ma trận](output/3_len_y_tuong/ma_tran_y_tuong.png) · [Storyboard](output/3_len_y_tuong/storyboard.png)

### 4. Nguyên mẫu

| Màn | Nội dung | Điểm khác ở V2 |
|---|---|---|
| M1 | Trang nhóm, hạn và tiến độ | Nút chia việc dễ thấy và thanh điều hướng |
| M2 | Dán đề bài để mở gợi ý chia việc | Có hướng dẫn về đầu vào |
| M3 | Xem và chốt danh sách việc | Có thể đổi người, ngày và gắn nguồn minh họa |
| M4 | Xem việc và bằng chứng hoạt động | Có thao tác gửi duyệt và trạng thái chờ duyệt |
| M5 | Thêm bằng chứng và gửi nhóm xác nhận | Nút thêm bằng chứng rõ hơn và có lựa chọn phản hồi ẩn danh |

V1 là wireframe, V2 là nguyên mẫu cải tiến bấm được. Gợi ý chia việc, sự kiện Drive/GitHub, tỷ lệ tiến độ và báo cáo đóng góp dùng dữ liệu minh họa trong giao diện. V2 thể hiện bước chờ duyệt, còn thao tác xác nhận của người thứ hai thuộc đặc tả sản phẩm. [Prototype HTML](output/4_prototype/index.html) · [Ảnh V1](output/4_prototype/anh/v1_tong_quan.png) · [Ảnh V2](output/4_prototype/anh/v2_tong_quan.png)

### 5. Thử nghiệm

| Chỉ số | V1 | V2 |
|---|---:|---:|
| Số người thử nghiệm | 10 | 10 |
| Tỷ lệ tự hoàn thành (không cần gợi ý) | 11/30 (37%) | 26/30 (87%) |
| Không hoàn thành | 6/30 (20%) | 0/30 (0%) |
| SUS trung bình | 31,25 | 56,75 |
| Mức muốn dùng trung bình | 2,3/5 | 3,1/5 |

Điểm SUS tăng 25,5 điểm từ V1 (31,25) lên V2 (56,75), phản ánh trải nghiệm tích cực hơn sau khi bổ sung thanh điều hướng dưới và nút thao tác rõ ràng; tuy nhiên V2 vẫn dưới ngưỡng tốt (> 68) và cần tiếp tục tinh chỉnh.

Ưu tiên kiểm thử tiếp với người dùng là khả năng tìm nút chính, gắn nguồn bằng chứng, hiểu trạng thái chờ duyệt và biết điều kiện để nhóm xác nhận báo cáo. Khi thay đổi prototype, hãy ghi lại bản được dùng và thu số liệu mới cho bản đó. [Kịch bản](test_plan.yaml) · [Kết quả V1](#thu-nghiem-v1) · [Kết quả V2](#thu-nghiem-v2) · [Biểu đồ so sánh](output/5_thu_nghiem/so_sanh_v1_v2.png)

---

<a id="bo-cau-hoi"></a>

## 2. Bộ câu hỏi khảo sát

| Mã | Câu hỏi khảo sát |
|---|---|
| Q1 | Bạn đang học năm mấy? |
| Q2 | Học kỳ này, bạn có bao nhiêu môn yêu cầu làm đồ án hoặc bài tập nhóm? |
| Q3 | Khi làm việc nhóm, bạn thường đảm nhận vai trò nào? |
| Q4 | Nhóm bạn thường phối hợp qua những công cụ nào? |
| Q5 | Bạn hài lòng đến mức nào với cách phân công ở nhóm gần đây nhất? |
| Q6 | Bạn có thường phải làm giúp phần việc đã giao cho một thành viên khác không? |
| Q7 | Khi làm việc nhóm, những khó khăn nào ảnh hưởng đến bạn nhiều nhất? |
| Q8 | Khi một thành viên chưa hoàn thành phần việc đã nhận, bạn thường xử lý ra sao? |
| Q9 | Bạn ngại đến mức nào khi phải trao đổi với giảng viên về việc một thành viên chưa đóng góp? |
| Q10 | Bạn mong có một công cụ tự động ghi nhận đóng góp của từng thành viên đến mức nào? |
| Q11 | Bạn sẵn lòng cho công cụ sử dụng những loại dữ liệu nào? |
| Q12 | Bạn có thể kể về một lần làm việc nhóm khiến bạn không hài lòng không? Khi đó đã xảy ra chuyện gì? |
| Q13 | Nếu có một công cụ giúp nhóm làm việc thuận lợi hơn, bạn muốn công cụ làm được những gì? |

Các câu Q5, Q6, Q9 và Q10 dùng thang đo 1–5; Q4, Q7 và Q11 cho phép chọn nhiều đáp án. Xem cấu trúc lựa chọn chi tiết tại [form.yaml](form.yaml), kết quả tổng hợp tại [Mục 3](#ket-qua-khao-sat), toàn bộ 30 phiếu chi tiết tại [Mục 4](#phieu) hoặc bảng gốc tại [output/1_thau_cam/khao_sat.csv](output/1_thau_cam/khao_sat.csv).

---

<a id="ket-qua-khao-sat"></a>

## 3. Thống kê khảo sát theo 13 câu

### q1. Bạn là sinh viên năm mấy?  (n=30)
| Lựa chọn | Số người | % |
|---|---|---|
| Năm 3 | 10 | 33% |
| Năm 2 | 7 | 23% |
| Năm 4 trở lên | 7 | 23% |
| Năm 1 | 6 | 20% |

![q1](output/1_thau_cam/bieu_do/q1.png)

### q2. Học kỳ này bạn có bao nhiêu môn có đồ án/bài tập nhóm?  (n=30)
| Lựa chọn | Số người | % |
|---|---|---|
| 2-3 | 24 | 80% |
| 1 | 4 | 13% |
| Từ 4 trở lên | 2 | 7% |
| 0 | 0 | 0% |

![q2](output/1_thau_cam/bieu_do/q2.png)

### q3. Trong nhóm, bạn thường đóng vai trò nào?  (n=30)
| Lựa chọn | Số người | % |
|---|---|---|
| Làm đúng phần được giao | 14 | 47% |
| Trưởng nhóm | 7 | 23% |
| Thành viên tích cực | 5 | 17% |
| Ít tham gia | 4 | 13% |

![q3](output/1_thau_cam/bieu_do/q3.png)

### q4. Nhóm bạn dùng công cụ nào để phối hợp?  (n=30)
| Lựa chọn | Số người | % |
|---|---|---|
| Zalo/Messenger | 28 | 93% |
| Google Drive/Docs | 27 | 90% |
| GitHub | 11 | 37% |
| Notion/Trello | 8 | 27% |
| Google Sheet/Excel phân công | 6 | 20% |
| Không dùng gì cụ thể | 0 | 0% |

![q4](output/1_thau_cam/bieu_do/q4.png)

### q5. Bạn hài lòng thế nào với cách chia việc trong nhóm gần nhất?  (n=30)
Trung bình **2.37** / 5 (độ lệch chuẩn 0.60)
| Mức | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Số người | 1 | 18 | 10 | 1 | 0 |

![q5](output/1_thau_cam/bieu_do/q5.png)

### q6. Bạn có thường phải làm thay phần việc của thành viên khác không?  (n=30)
Trung bình **3.40** / 5 (độ lệch chuẩn 1.17)
| Mức | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Số người | 2 | 6 | 5 | 12 | 5 |

![q6](output/1_thau_cam/bieu_do/q6.png)

### q7. Những khó khăn lớn nhất khi làm nhóm của bạn là gì?  (n=30)
| Lựa chọn | Số người | % |
|---|---|---|
| Có người không làm hoặc làm trễ | 28 | 93% |
| Khó chứng minh mức đóng góp khi chấm điểm | 23 | 77% |
| Chia việc không đều | 19 | 63% |
| Trễ deadline chung | 9 | 30% |
| Không rõ ai đang làm gì | 7 | 23% |
| Khó sắp lịch họp | 7 | 23% |
| Mâu thuẫn ý kiến | 1 | 3% |

![q7](output/1_thau_cam/bieu_do/q7.png)

### q8. Khi có thành viên không làm phần của mình, bạn thường làm gì?  (n=30)
| Lựa chọn | Số người | % |
|---|---|---|
| Im lặng làm thay | 14 | 47% |
| Nhắn riêng nhắc nhở | 13 | 43% |
| Nhắc trong group chung | 2 | 7% |
| Không ghi tên người đó vào báo cáo | 1 | 3% |
| Báo giảng viên | 0 | 0% |

![q8](output/1_thau_cam/bieu_do/q8.png)

### q9. Bạn ngại đến mức nào khi phải báo giảng viên về thành viên không đóng góp?  (n=30)
Trung bình **4.13** / 5 (độ lệch chuẩn 0.99)
| Mức | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Số người | 0 | 3 | 4 | 9 | 14 |

![q9](output/1_thau_cam/bieu_do/q9.png)

### q10. Bạn muốn có một công cụ tự động ghi nhận đóng góp của từng thành viên đến mức nào?  (n=30)
Trung bình **4.03** / 5 (độ lệch chuẩn 1.14)
| Mức | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Số người | 1 | 3 | 4 | 8 | 14 |

![q10](output/1_thau_cam/bieu_do/q10.png)

### q11. Bạn sẵn sàng cho công cụ đó truy cập dữ liệu nào?  (n=30)
| Lựa chọn | Số người | % |
|---|---|---|
| Lịch sử chỉnh sửa Google Docs/Drive | 27 | 90% |
| Commit GitHub | 13 | 43% |
| Biên bản họp | 10 | 33% |
| Tin nhắn nhóm (AI chỉ tóm tắt) | 9 | 30% |
| Không cho truy cập gì | 2 | 7% |

![q11](output/1_thau_cam/bieu_do/q11.png)

### q12. Tình huống làm việc nhóm khiến bạn không hài lòng

Dưới đây là 10 phản hồi tiêu biểu. Xem [đầy đủ 30 phiếu khảo sát](#phieu) hoặc [file CSV gốc](output/1_thau_cam/khao_sat.csv).

- **SV001:** Phần API được nộp sát hạn, gây xung đột khi ghép mã. Mình thức đêm xử lý để nhóm nộp kịp.
- **SV002:** Em được giao thiết lập CI/CD nhưng ngại hỏi khi chưa hiểu. Phần nộp chưa đúng quy ước nên em phải sửa ba lần.
- **SV003:** Em bận xử lý sự cố ở nơi làm thêm nên trễ phần việc nhóm. Khi bị nhắc trên nhóm chat, em chỉ xin lỗi vì sợ giải thích bị hiểu là viện cớ.
- **SV004:** Sát hạn, hai phần nộp cần làm lại. Tôi thức khuya sửa để nhóm kịp nộp và ngại báo giảng viên vì sợ mất đoàn kết.
- **SV005:** Một thành viên trễ hạn nên tôi phải thức đêm sửa thêm. Sau đó vẫn có người cho rằng cách xử lý thiếu công bằng.
- **SV006:** Một bạn quên làm biểu đồ đến sát hạn. Mình sửa luôn vì ngại nói nặng và muốn giữ quan hệ trong nhóm.
- **SV007:** Bạn phụ trách làm sạch dữ liệu báo xong nhưng sau đó không liên lạc được. Mình làm lại trong đêm cho kịp hạn.
- **SV008:** Một thành viên chưa làm phần đã nhận. Mình thức đêm làm giúp, rồi cả nhóm vẫn nhận cùng điểm.
- **SV009:** Hai phần được giao về sát hạn và còn lỗi, mình với trưởng nhóm phải sửa lại. Có lần mình cũng tự thêm tính năng mà chưa trao đổi nên nhóm phải bỏ thay đổi.
- **SV010:** Một bạn nộp phần báo cáo chép nguyên văn từ Wikipedia. Nhóm im lặng khi giảng viên hỏi và tôi phải viết lại phần đó.

### q13. Bạn muốn công cụ hỗ trợ làm việc nhóm làm gì?

- **SV001:** Mình muốn công cụ hỗ trợ ghép mã và dùng lịch sử commit làm căn cứ tính điểm thay vì chia đều.
- **SV002:** Em muốn công cụ hỗ trợ chia việc và ghi nhận ai đã làm phần nào để bớt phải đi nhắc.
- **SV003:** Em muốn công việc có thể sắp theo giờ rảnh và dấu vết thực hiện được ghi nhận tự động.
- **SV004:** Tôi muốn có bảng tổng hợp số lần sửa, lượng nội dung viết và thời gian họp để giảng viên có căn cứ xem xét.
- **SV005:** Tôi muốn công cụ ghi nhận ai làm gì và nhắc nhẹ khi việc bị chậm.
- **SV006:** Mình muốn công cụ tự nhắc việc trước hạn để không phải nhắc bạn nhiều lần.
- **SV007:** Mình muốn biết ai đang làm phần nào và được nhắc sớm, đỡ phải mở Notion hay dò lịch sử Git.
- **SV008:** Mình muốn có công cụ chia việc, nhắc hạn và ghi nhận hoạt động ngay trên nền tảng đang dùng.
- **SV009:** Mình muốn gợi ý lịch họp theo giờ rảnh, ghi nhận hoạt động, tổng hợp đóng góp và nhắc khi có tính năng mới ngoài kế hoạch.
- **SV010:** Tôi muốn công cụ ghi nhận đóng góp và giúp thống nhất định dạng khi ghép báo cáo.

---

<a id="phieu"></a>

## 4. Đủ 30 phiếu khảo sát theo mã

Trọn bộ 30 phiếu khảo sát (SV001–SV030) theo thứ tự Q1–Q13. Xem bảng dữ liệu gốc tại [output/1_thau_cam/khao_sat.csv](output/1_thau_cam/khao_sat.csv).

### Phiếu SV001

- **Q1:** Năm 3
- **Q2:** 2-3
- **Q3:** Thành viên tích cực
- **Q4:** Zalo/Messenger, Google Drive/Docs, Notion/Trello, GitHub
- **Q5:** 1
- **Q6:** 5
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Nhắn riêng nhắc nhở
- **Q9:** 5
- **Q10:** 4
- **Q11:** Commit GitHub, Lịch sử chỉnh sửa Google Docs/Drive
- **Q12:** Phần API được nộp sát hạn, gây xung đột khi ghép mã. Mình thức đêm xử lý để nhóm nộp kịp.
- **Q13:** Mình muốn công cụ hỗ trợ ghép mã và dùng lịch sử commit làm căn cứ tính điểm thay vì chia đều.

### Phiếu SV002

- **Q1:** Năm 1
- **Q2:** 1
- **Q3:** Làm đúng phần được giao
- **Q4:** Zalo/Messenger, Google Drive/Docs
- **Q5:** 2
- **Q6:** 3
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Im lặng làm thay
- **Q9:** 5
- **Q10:** 4
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Tin nhắn nhóm (AI chỉ tóm tắt)
- **Q12:** Em được giao thiết lập CI/CD nhưng ngại hỏi khi chưa hiểu. Phần nộp chưa đúng quy ước nên em phải sửa ba lần.
- **Q13:** Em muốn công cụ hỗ trợ chia việc và ghi nhận ai đã làm phần nào để bớt phải đi nhắc.

### Phiếu SV003

- **Q1:** Năm 3
- **Q2:** 2-3
- **Q3:** Ít tham gia
- **Q4:** Zalo/Messenger, GitHub, Google Drive/Docs
- **Q5:** 2
- **Q6:** 3
- **Q7:** Có người không làm hoặc làm trễ, Khó sắp lịch họp, Trễ deadline chung, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Im lặng làm thay
- **Q9:** 5
- **Q10:** 5
- **Q11:** Commit GitHub, Lịch sử chỉnh sửa Google Docs/Drive
- **Q12:** Em bận xử lý sự cố ở nơi làm thêm nên trễ phần việc nhóm. Khi bị nhắc trên nhóm chat, em chỉ xin lỗi vì sợ giải thích bị hiểu là viện cớ.
- **Q13:** Em muốn công việc có thể sắp theo giờ rảnh và dấu vết thực hiện được ghi nhận tự động.

### Phiếu SV004

- **Q1:** Năm 4 trở lên
- **Q2:** 2-3
- **Q3:** Thành viên tích cực
- **Q4:** Zalo/Messenger, Google Drive/Docs, Google Sheet/Excel phân công
- **Q5:** 2
- **Q6:** 5
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Im lặng làm thay
- **Q9:** 4
- **Q10:** 5
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive
- **Q12:** Sát hạn, hai phần nộp cần làm lại. Tôi thức khuya sửa để nhóm kịp nộp và ngại báo giảng viên vì sợ mất đoàn kết.
- **Q13:** Tôi muốn có bảng tổng hợp số lần sửa, lượng nội dung viết và thời gian họp để giảng viên có căn cứ xem xét.

### Phiếu SV005

- **Q1:** Năm 1
- **Q2:** 2-3
- **Q3:** Trưởng nhóm
- **Q4:** Notion/Trello, GitHub
- **Q5:** 3
- **Q6:** 3
- **Q7:** Khó sắp lịch họp, Không rõ ai đang làm gì, Trễ deadline chung
- **Q8:** Nhắn riêng nhắc nhở
- **Q9:** 4
- **Q10:** 4
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Commit GitHub, Tin nhắn nhóm (AI chỉ tóm tắt)
- **Q12:** Một thành viên trễ hạn nên tôi phải thức đêm sửa thêm. Sau đó vẫn có người cho rằng cách xử lý thiếu công bằng.
- **Q13:** Tôi muốn công cụ ghi nhận ai làm gì và nhắc nhẹ khi việc bị chậm.

### Phiếu SV006

- **Q1:** Năm 2
- **Q2:** 2-3
- **Q3:** Làm đúng phần được giao
- **Q4:** Zalo/Messenger, Google Drive/Docs
- **Q5:** 3
- **Q6:** 4
- **Q7:** Chia việc không đều, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Im lặng làm thay
- **Q9:** 5
- **Q10:** 4
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive
- **Q12:** Một bạn quên làm biểu đồ đến sát hạn. Mình sửa luôn vì ngại nói nặng và muốn giữ quan hệ trong nhóm.
- **Q13:** Mình muốn công cụ tự nhắc việc trước hạn để không phải nhắc bạn nhiều lần.

### Phiếu SV007

- **Q1:** Năm 4 trở lên
- **Q2:** 2-3
- **Q3:** Làm đúng phần được giao
- **Q4:** Zalo/Messenger, Google Drive/Docs, GitHub, Notion/Trello
- **Q5:** 3
- **Q6:** 3
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Khó chứng minh mức đóng góp khi chấm điểm, Trễ deadline chung
- **Q8:** Im lặng làm thay
- **Q9:** 4
- **Q10:** 4
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Commit GitHub, Tin nhắn nhóm (AI chỉ tóm tắt)
- **Q12:** Bạn phụ trách làm sạch dữ liệu báo xong nhưng sau đó không liên lạc được. Mình làm lại trong đêm cho kịp hạn.
- **Q13:** Mình muốn biết ai đang làm phần nào và được nhắc sớm, đỡ phải mở Notion hay dò lịch sử Git.

### Phiếu SV008

- **Q1:** Năm 1
- **Q2:** 2-3
- **Q3:** Làm đúng phần được giao
- **Q4:** Zalo/Messenger, Google Drive/Docs
- **Q5:** 2
- **Q6:** 4
- **Q7:** Chia việc không đều, Có người không làm hoặc làm trễ, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Im lặng làm thay
- **Q9:** 5
- **Q10:** 3
- **Q11:** Không cho truy cập gì
- **Q12:** Một thành viên chưa làm phần đã nhận. Mình thức đêm làm giúp, rồi cả nhóm vẫn nhận cùng điểm.
- **Q13:** Mình muốn có công cụ chia việc, nhắc hạn và ghi nhận hoạt động ngay trên nền tảng đang dùng.

### Phiếu SV009

- **Q1:** Năm 2
- **Q2:** 1
- **Q3:** Làm đúng phần được giao
- **Q4:** Zalo/Messenger, Notion/Trello, GitHub, Google Drive/Docs
- **Q5:** 3
- **Q6:** 2
- **Q7:** Có người không làm hoặc làm trễ, Khó sắp lịch họp, Mâu thuẫn ý kiến, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Nhắn riêng nhắc nhở
- **Q9:** 4
- **Q10:** 5
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Commit GitHub, Biên bản họp
- **Q12:** Hai phần được giao về sát hạn và còn lỗi, mình với trưởng nhóm phải sửa lại. Có lần mình cũng tự thêm tính năng mà chưa trao đổi nên nhóm phải bỏ thay đổi.
- **Q13:** Mình muốn gợi ý lịch họp theo giờ rảnh, ghi nhận hoạt động, tổng hợp đóng góp và nhắc khi có tính năng mới ngoài kế hoạch.

### Phiếu SV010

- **Q1:** Năm 4 trở lên
- **Q2:** Từ 4 trở lên
- **Q3:** Trưởng nhóm
- **Q4:** Zalo/Messenger, Google Drive/Docs
- **Q5:** 2
- **Q6:** 4
- **Q7:** Có người không làm hoặc làm trễ, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Im lặng làm thay
- **Q9:** 3
- **Q10:** 3
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive
- **Q12:** Một bạn nộp phần báo cáo chép nguyên văn từ Wikipedia. Nhóm im lặng khi giảng viên hỏi và tôi phải viết lại phần đó.
- **Q13:** Tôi muốn công cụ ghi nhận đóng góp và giúp thống nhất định dạng khi ghép báo cáo.

### Phiếu SV011

- **Q1:** Năm 4 trở lên
- **Q2:** 2-3
- **Q3:** Làm đúng phần được giao
- **Q4:** GitHub
- **Q5:** 2
- **Q6:** 4
- **Q7:** Có người không làm hoặc làm trễ, Không rõ ai đang làm gì
- **Q8:** Nhắn riêng nhắc nhở
- **Q9:** 2
- **Q10:** 3
- **Q11:** Commit GitHub
- **Q12:** Nhóm chia sẻ file nén qua Drive thay vì dùng Git. Mình phải xử lý xung đột và triển khai trong đêm.
- **Q13:** Mình muốn có lịch sử đóng góp và công cụ hỗ trợ cả nhóm theo một quy trình Git thống nhất.

### Phiếu SV012

- **Q1:** Năm 2
- **Q2:** 2-3
- **Q3:** Làm đúng phần được giao
- **Q4:** Zalo/Messenger, Google Drive/Docs
- **Q5:** 4
- **Q6:** 2
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Không rõ ai đang làm gì, Trễ deadline chung
- **Q8:** Nhắn riêng nhắc nhở
- **Q9:** 2
- **Q10:** 2
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Tin nhắn nhóm (AI chỉ tóm tắt)
- **Q12:** Nhóm quên tải bản cuối lên. Em phải thức tới hai giờ sáng để gửi lại.
- **Q13:** Em muốn công cụ tự nhắc gần hạn và cập nhật tiến độ trên Drive.

### Phiếu SV013

- **Q1:** Năm 2
- **Q2:** 2-3
- **Q3:** Ít tham gia
- **Q4:** Zalo/Messenger, Google Drive/Docs
- **Q5:** 3
- **Q6:** 1
- **Q7:** Có người không làm hoặc làm trễ, Trễ deadline chung
- **Q8:** Nhắc trong group chung
- **Q9:** 5
- **Q10:** 1
- **Q11:** Không cho truy cập gì
- **Q12:** Trưởng nhóm yêu cầu cập nhật Notion hằng ngày, nhưng buổi tối mình đang đi giao hàng. Bài nộp trễ một ngày và giảng viên vẫn nhận.
- **Q13:** Mình muốn AI làm phần bài để mình chỉ cần đứng tên trong báo cáo.

### Phiếu SV014

- **Q1:** Năm 2
- **Q2:** 2-3
- **Q3:** Trưởng nhóm
- **Q4:** Zalo/Messenger, Google Drive/Docs, Notion/Trello, GitHub, Google Sheet/Excel phân công
- **Q5:** 2
- **Q6:** 5
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Im lặng làm thay
- **Q9:** 5
- **Q10:** 5
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Commit GitHub, Biên bản họp
- **Q12:** Phần máy chủ nộp trễ và không qua kiểm tra. Mình phải sửa thêm cả phần giao diện nhưng vẫn chấm điểm giống nhau vì ngại mất hòa khí.
- **Q13:** Mình muốn tổng hợp commit, lượt duyệt mã và lịch sử tài liệu để tính điểm, đồng thời chặn ghép mã chưa qua kiểm tra.

### Phiếu SV015

- **Q1:** Năm 4 trở lên
- **Q2:** 2-3
- **Q3:** Làm đúng phần được giao
- **Q4:** Zalo/Messenger, Google Drive/Docs, GitHub
- **Q5:** 3
- **Q6:** 2
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Nhắn riêng nhắc nhở
- **Q9:** 5
- **Q10:** 3
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Commit GitHub
- **Q12:** Nhóm bắt cập nhật Notion sáng và tối. Việc đi lại và làm thêm khiến em khó theo lịch đó, dù đã giải thích với trưởng nhóm.
- **Q13:** Em muốn dùng lịch sử sửa file và commit để báo cáo đóng góp, bớt cập nhật tay và bớt phải tự chấm điểm bạn cùng nhóm.

### Phiếu SV016

- **Q1:** Năm 3
- **Q2:** Từ 4 trở lên
- **Q3:** Thành viên tích cực
- **Q4:** Zalo/Messenger, Google Drive/Docs, GitHub
- **Q5:** 2
- **Q6:** 4
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Im lặng làm thay
- **Q9:** 5
- **Q10:** 5
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Commit GitHub
- **Q12:** Trong nhóm năm người, hai bạn gánh phần lớn việc. Mình sửa lỗi, chỉnh lại API và viết lại báo cáo sát hạn, rồi cả nhóm được cùng điểm.
- **Q13:** Mình muốn công cụ xem lịch sử commit và chất lượng mã để tính điểm, đồng thời loại tên người không đóng góp.

### Phiếu SV017

- **Q1:** Năm 1
- **Q2:** 1
- **Q3:** Làm đúng phần được giao
- **Q4:** Zalo/Messenger, Google Drive/Docs
- **Q5:** 3
- **Q6:** 2
- **Q7:** Có người không làm hoặc làm trễ, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Nhắn riêng nhắc nhở
- **Q9:** 4
- **Q10:** 2
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive
- **Q12:** Em chưa gặp chuyện nào khiến em quá khó chịu. Thường em làm xong phần mình rồi tải lên Drive và báo cho nhóm.
- **Q13:** Em chỉ mong mọi người hoàn thành phần đã nhận đúng hạn.

### Phiếu SV018

- **Q1:** Năm 2
- **Q2:** 1
- **Q3:** Trưởng nhóm
- **Q4:** Zalo/Messenger, Google Drive/Docs, Google Sheet/Excel phân công
- **Q5:** 2
- **Q6:** 4
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Không rõ ai đang làm gì, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Nhắn riêng nhắc nhở
- **Q9:** 3
- **Q10:** 5
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Tin nhắn nhóm (AI chỉ tóm tắt), Biên bản họp
- **Q12:** Một phần việc bị bỏ dở nên tôi phải viết lại cả mô-đun sát hạn và vẫn phải lo báo cáo.
- **Q13:** Tôi muốn ghi nhận đóng góp, nhắc hạn và gợi ý phân công theo kỹ năng thể hiện qua lịch sử làm việc.

### Phiếu SV019

- **Q1:** Năm 3
- **Q2:** 2-3
- **Q3:** Thành viên tích cực
- **Q4:** Zalo/Messenger, Google Drive/Docs, GitHub
- **Q5:** 2
- **Q6:** 5
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Im lặng làm thay
- **Q9:** 5
- **Q10:** 5
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Commit GitHub
- **Q12:** Sau ca thực tập, em phải làm tiếp phần máy chủ vì bạn chưa đưa mã lên. Khi giảng viên hỏi, em ngại chỉ đích danh bạn.
- **Q13:** Em muốn một bảng đóng góp dựa trên lịch sử commit và sửa tài liệu để giảng viên xem được.

### Phiếu SV020

- **Q1:** Năm 4 trở lên
- **Q2:** 2-3
- **Q3:** Làm đúng phần được giao
- **Q4:** Zalo/Messenger, Google Drive/Docs
- **Q5:** 2
- **Q6:** 2
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Không rõ ai đang làm gì, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Nhắn riêng nhắc nhở
- **Q9:** 3
- **Q10:** 5
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Commit GitHub, Tin nhắn nhóm (AI chỉ tóm tắt)
- **Q12:** Phần API thường lỗi lúc chạy thử. Tôi đã hoàn thành giao diện nhưng vẫn phải dành thêm thời gian mỗi tối để sửa cho kịp demo.
- **Q13:** Tôi muốn ghi lại commit, chỉnh sửa tài liệu và tin nhắn liên quan để tính tỷ lệ đóng góp.

### Phiếu SV021

- **Q1:** Năm 3
- **Q2:** 2-3
- **Q3:** Trưởng nhóm
- **Q4:** Notion/Trello, GitHub, Google Sheet/Excel phân công, Zalo/Messenger
- **Q5:** 2
- **Q6:** 4
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Nhắn riêng nhắc nhở
- **Q9:** 4
- **Q10:** 5
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Commit GitHub, Biên bản họp
- **Q12:** Một bạn vắng suốt kỳ và đến gần ngày nộp mới hỏi ghi tên. Mình phải làm lại phần cơ sở dữ liệu trong đêm.
- **Q13:** Mình muốn có báo cáo từ lịch sử Git, tài liệu và thông tin tham gia họp để giảng viên có căn cứ xem xét.

### Phiếu SV022

- **Q1:** Năm 3
- **Q2:** 2-3
- **Q3:** Làm đúng phần được giao
- **Q4:** Zalo/Messenger, Google Drive/Docs, Notion/Trello
- **Q5:** 2
- **Q6:** 4
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Nhắc trong group chung
- **Q9:** 3
- **Q10:** 5
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Tin nhắn nhóm (AI chỉ tóm tắt), Biên bản họp
- **Q12:** Gần hạn, cả nhóm mới biết một phần việc vẫn chưa có. Mọi người thức đêm làm thay và mình ngại báo vì sợ ảnh hưởng điểm chung.
- **Q13:** Mình muốn bảng tỷ lệ đóng góp, nhắc hạn và có cách loại thành viên không làm phần việc.

### Phiếu SV023

- **Q1:** Năm 1
- **Q2:** 2-3
- **Q3:** Ít tham gia
- **Q4:** Zalo/Messenger, Google Drive/Docs
- **Q5:** 2
- **Q6:** 3
- **Q7:** Có người không làm hoặc làm trễ, Khó sắp lịch họp, Trễ deadline chung
- **Q8:** Im lặng làm thay
- **Q9:** 5
- **Q10:** 5
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Tin nhắn nhóm (AI chỉ tóm tắt)
- **Q12:** Hai bạn vắng buổi nộp. Em đi hơn một giờ tới trường để ghép file, rồi nộp trễ và bị trừ điểm.
- **Q13:** Em muốn được nhắc theo giờ rảnh và có báo cáo đóng góp cho giảng viên, gồm cả thời gian làm việc.

### Phiếu SV024

- **Q1:** Năm 3
- **Q2:** 2-3
- **Q3:** Làm đúng phần được giao
- **Q4:** Zalo/Messenger, Google Drive/Docs
- **Q5:** 2
- **Q6:** 4
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Không rõ ai đang làm gì, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Im lặng làm thay
- **Q9:** 5
- **Q10:** 4
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Tin nhắn nhóm (AI chỉ tóm tắt), Biên bản họp
- **Q12:** Một bạn gửi file thuyết trình trống sát hạn. Tôi phải làm lại sau khi xong phần mình và hôm sau đi làm thêm trong tình trạng mệt mỏi.
- **Q13:** Tôi muốn lưu ai đã chỉnh sửa gì và lúc nào để nhóm có căn cứ khi có bất đồng.

### Phiếu SV025

- **Q1:** Năm 3
- **Q2:** 2-3
- **Q3:** Trưởng nhóm
- **Q4:** Zalo/Messenger, Google Drive/Docs, Google Sheet/Excel phân công
- **Q5:** 3
- **Q6:** 4
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Khó sắp lịch họp, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Nhắn riêng nhắc nhở
- **Q9:** 4
- **Q10:** 5
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Biên bản họp
- **Q12:** Hai bạn ít phản hồi dù đã có bảng phân công và được nhắc. Đến lúc nộp báo cáo, các bạn mới hỏi về việc ghi tên.
- **Q13:** Tôi muốn tổng hợp hoạt động trên file, mã nguồn, buổi họp và tin nhắn theo tuần và theo việc, rồi xuất PDF có chữ ký số.

### Phiếu SV026

- **Q1:** Năm 4 trở lên
- **Q2:** 2-3
- **Q3:** Làm đúng phần được giao
- **Q4:** Zalo/Messenger, Google Drive/Docs
- **Q5:** 2
- **Q6:** 5
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Im lặng làm thay
- **Q9:** 5
- **Q10:** 4
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive
- **Q12:** Bạn phụ trách phân tích dữ liệu không trả lời gần hạn nên mình phải làm thay trong đêm. Mình ngại nói vì sợ mất lòng.
- **Q13:** Mình chỉ muốn một báo cáo rõ ràng từ Drive và GitHub, không cần thêm nhắc việc hay quản lý tiến độ.

### Phiếu SV027

- **Q1:** Năm 3
- **Q2:** 2-3
- **Q3:** Ít tham gia
- **Q4:** Zalo/Messenger, Google Drive/Docs
- **Q5:** 2
- **Q6:** 1
- **Q7:** Có người không làm hoặc làm trễ, Khó chứng minh mức đóng góp khi chấm điểm, Trễ deadline chung
- **Q8:** Không ghi tên người đó vào báo cáo
- **Q9:** 5
- **Q10:** 2
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive
- **Q12:** Lúc gần hạn và cả nhóm đã ngủ, mình vẫn ngồi làm phần mã của ba người.
- **Q13:** Mình muốn công cụ làm giúp phần đã giao để mình chỉ cần nộp bài.

### Phiếu SV028

- **Q1:** Năm 1
- **Q2:** 2-3
- **Q3:** Thành viên tích cực
- **Q4:** Zalo/Messenger, Google Drive/Docs, Notion/Trello
- **Q5:** 2
- **Q6:** 4
- **Q7:** Có người không làm hoặc làm trễ, Chia việc không đều, Không rõ ai đang làm gì
- **Q8:** Im lặng làm thay
- **Q9:** 2
- **Q10:** 5
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Commit GitHub, Biên bản họp
- **Q12:** Phần giao diện bị trễ nên tôi làm lại vào đêm cuối tuần. Tôi thấy cách chia việc như vậy thiếu công bằng.
- **Q13:** Tôi muốn cả nhóm xem được mức đóng góp cập nhật theo thời gian thực.

### Phiếu SV029

- **Q1:** Năm 2
- **Q2:** 2-3
- **Q3:** Làm đúng phần được giao
- **Q4:** Zalo/Messenger, Google Drive/Docs
- **Q5:** 3
- **Q6:** 2
- **Q7:** Có người không làm hoặc làm trễ, Khó sắp lịch họp, Trễ deadline chung
- **Q8:** Nhắn riêng nhắc nhở
- **Q9:** 4
- **Q10:** 4
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Biên bản họp
- **Q12:** Ca làm đổi sát giờ nên mình lỡ buổi họp. Sáng hôm sau mới biết các bạn đã làm giúp phần mình, nhưng cả nhóm vẫn trễ.
- **Q13:** Mình muốn nhắc hạn theo lịch làm thêm và cập nhật ngay khi có phần việc hoàn thành trên Drive.

### Phiếu SV030

- **Q1:** Năm 3
- **Q2:** 2-3
- **Q3:** Trưởng nhóm
- **Q4:** Zalo/Messenger, Google Drive/Docs, Google Sheet/Excel phân công
- **Q5:** 3
- **Q6:** 4
- **Q7:** Có người không làm hoặc làm trễ, Khó sắp lịch họp, Trễ deadline chung, Khó chứng minh mức đóng góp khi chấm điểm
- **Q8:** Nhắn riêng nhắc nhở
- **Q9:** 4
- **Q10:** 5
- **Q11:** Lịch sử chỉnh sửa Google Docs/Drive, Biên bản họp
- **Q12:** Hai bạn thường đọc mà không trả lời. Anh đã nhắc riêng, hẹn họp sớm và cuối cùng phải làm thêm phần mã. Lúc giảng viên hỏi, anh không có căn cứ rõ để giải thích.
- **Q13:** Anh muốn theo dõi chỉnh sửa Drive, commit, tóm tắt tin nhắn thành biên bản, nhắc tiến độ và xuất bảng đóng góp cuối kỳ.

---

<a id="kich-ban"></a>

## 5. Kịch bản phỏng vấn 6 phần

Hiểu cách sinh viên chia việc, theo dõi tiến độ và xử lý khi có người không đóng góp trong đồ án nhóm; tìm cảm xúc, động cơ và mâu thuẫn phía sau hành vi.

### 1. Giới thiệu

- Bạn giới thiệu sơ về mình nhé: năm mấy, ngành gì, ngoài học ra bạn hay làm gì?

### 2. Bắt đầu

- Học kỳ này bạn đang làm những đồ án nhóm nào? Nhóm thường bắt đầu như thế nào?
- Nhóm bạn chia việc ra sao? Ai là người chia?

### 3. Tạo tham khảo (kể ví dụ gần nhất)

- Kể mình nghe đồ án nhóm gần nhất từ lúc nhận đề đến lúc nộp. Lúc nào căng nhất?
- Lúc đó bạn cảm thấy thế nào? Bạn đã làm gì?

### 4. Tham quan tổng quát (đào sâu, tìm mâu thuẫn)

- Bạn từng phải làm thay phần của ai chưa? Vì sao bạn chọn làm thay thay vì nói ra?
- Bạn có từng báo giảng viên chưa? Điều gì khiến bạn báo hoặc không báo?
- Bạn theo dõi ai đang làm tới đâu bằng cách nào? Có khi nào không biết không?
- Nếu có một công cụ ghi lại ai làm gì, bạn thấy thoải mái hay khó chịu? Vì sao?

### 5. Suy ngẫm

- Theo bạn, một nhóm làm việc 'công bằng' trông như thế nào?
- Điều gì bạn ước giảng viên hoặc nhà trường làm khác đi?

### 6. Kết thúc

- Còn điều gì về chuyện làm nhóm mà mình chưa hỏi nhưng bạn muốn chia sẻ không?

---

<a id="phong-van"></a>

## 6. Tổng hợp phỏng vấn và trích dẫn

- Số buổi phỏng vấn: **10** · Kịch bản 6 phần (SV001–SV028)

| Mã | Tóm tắt | Trích dẫn tiêu biểu |
|---|---|---|
| SV001 | Phụ trách phần máy chủ và phải ghép lại mã sát hạn. Bạn thấy phần việc làm thêm chưa được thể hiện khi cả nhóm nhận cùng mức điểm. | “Mục tiêu của mình là giữ GPA trên 3,5 để xin học bổng năm sau.” |
| SV004 | Thường đứng ra xử lý phần việc còn vướng để nhóm kịp nộp. Bạn ưu tiên trao đổi trong nhóm và từng nhờ giảng viên khi không liên lạc được với một thành viên. | “Tôi chọn làm thay vì sợ nếu báo ra hoặc đối đầu thì nhóm sẽ mất uy tín.” |
| SV007 | Từng làm lại phần dữ liệu gần hạn và muốn giảm số lần phải kiểm tra tiến độ thủ công. | “Điểm cá nhân nên phản ánh đóng góp thật, không phải chia đều 100% cho cả nhóm.” |
| SV010 | Từng viết lại phần nghiên cứu trước hạn nộp. Bạn muốn cách chấm điểm phản ánh phần việc của từng người. | “Điểm nên tương xứng với phần mỗi người thực sự đóng góp.” |
| SV013 | Đi làm thêm buổi tối nên khó theo lịch cập nhật của nhóm. Bạn thấy việc bị nhắc thường xuyên tạo thêm áp lực. | “Lịch mình thất thường, nhìn số lần cập nhật dễ nghĩ mình không làm.” |
| SV016 | Từng tự sửa lại phần đăng nhập. Bạn muốn có cách từ chối làm thêm khi đã quá tải mà vẫn giữ được quan hệ với các bạn. | “Thật sự mình chỉ muốn có thể nói ‘không’ khi việc quá nhiều mà không lo mất bạn bè.” |
| SV019 | Từng sửa xung đột mã, làm phần cơ sở dữ liệu và chuẩn bị tài liệu gần hạn. Bạn muốn có nguồn để giảng viên đối chiếu đóng góp. | “Nếu công cụ tự ghi nhận được thì tốt.” |
| SV022 | Từng sửa lỗi sau giờ làm vì phần dữ liệu chỉ được chạy thử sát hạn. Bạn muốn nhóm phát hiện phần việc chậm sớm hơn. | “Ai làm nhiều hơn, chất lượng tốt hơn thì điểm cá nhân cũng nên phản ánh điều đó.” |
| SV025 | Dùng Google Sheet và tin nhắn để theo dõi tiến độ. Bạn đề xuất một mẫu chung và cách phản hồi giữa kỳ. | “Tôi muốn có mẫu quản lý chung cho đồ án nhóm, chẳng hạn bảng ghi việc, người phụ trách, hạn và ghi chú.” |
| SV028 | Muốn nhóm phân rõ trách nhiệm và lo việc hiển thị mọi hoạt động ngay lập tức có thể tạo áp lực. | “Không phải chia đều giờ làm; mà chia đều trách nhiệm kết quả.” |


### Chủ đề nổi bật từ khảo sát và phỏng vấn

- Phần việc chậm hoặc bỏ dở có thể dồn sang người khác khi gần hạn nộp.
- Một số người chọn xử lý trong nhóm vì ngại làm căng quan hệ hoặc ảnh hưởng kết quả chung.
- Có nhu cầu ghi nhận hoạt động tự động và có căn cứ đối chiếu khi đánh giá đóng góp.
- Thành viên muốn quy trình theo dõi đơn giản, ít phải nhập lại các việc đã làm.

Xem [bảng nối bằng chứng với quyết định thiết kế](#tu-bang-chung) và [10 biên bản phỏng vấn chi tiết](#bien-ban).

---

<a id="bien-ban"></a>

## 7. 10 biên bản phỏng vấn chi tiết

<a id="sv001"></a>

### Biên bản phỏng vấn SV001

**PV:** Khoa giới thiệu một chút về mình được không?

> **SV:** Mình học năm 3 ngành Kỹ thuật phần mềm. Ngoài giờ học mình thường ở thư viện hoặc ra quán net làm bài. Mình ở ký túc xá, không đi làm thêm. Mục tiêu của mình là giữ GPA trên 3,5 để xin học bổng năm sau. Dạo này mình chỉ ngủ khoảng bốn, năm tiếng mỗi ngày.

**PV:** Học kỳ này bạn làm đồ án nhóm nào? Cách chia việc có khác nhau giữa các nhóm không?

> **SV:** Mình có đồ án tốt nghiệp làm sớm với ba bạn thân và đồ án môn Phân tích thiết kế hệ thống với bốn bạn được ghép ngẫu nhiên. Ở nhóm bạn thân, mình phụ trách lập trình, chia việc theo cấu trúc hệ thống mình đã lên. Mình ghi việc trên Notion, để tài liệu trên Drive và nhắc hạn qua Zalo. Nhóm còn lại chưa ai đứng ra chia nên mình nhận luôn. Có vài bạn ít xuất hiện, không đưa mã lên, mình phải hỏi nhiều lần.

**PV:** Vì sao bạn thường đứng ra nhận phần đó?

> **SV:** Có lần hồi năm nhất hoặc năm hai mình để bạn khác điều phối. Gần nộp mới biết mã còn dở và ghép vào bị xung đột. Mình thức cả đêm sửa. Từ đó mình hay nhận phần máy chủ và lên cấu trúc trước cho yên tâm.

**PV:** Bạn kể cụ thể lần gần nhất việc ghép bài bị trục trặc được không?

> **SV:** Nhóm nhận đề tuần ba. Tuần bốn mình tạo kho mã, chuẩn bị cơ sở dữ liệu và thiết lập kiểm tra tự động. Mình lo API, đăng nhập và đưa bản chạy lên máy chủ. Ba bạn còn lại lo giao diện, báo cáo và các ca kiểm thử. Đến khoảng ba giờ sáng ngày nộp, phần giao diện được đưa thẳng vào nhánh chính, làm mã xung đột. Báo cáo sai định dạng, phần kiểm thử cũng chưa có gì. Mình sửa tới bảy giờ sáng rồi nộp đường dẫn GitHub và báo cáo trên Drive lúc 7 giờ 15.

**PV:** Sau khi nộp, bạn thấy thế nào? Có nói với nhóm không?

> **SV:** Lúc nộp mình chỉ thấy nhẹ người. Chiều thấy bạn đăng tin chúc mừng cả nhóm, mình hơi chán nhưng không nói gì. Cuối kỳ cả nhóm đều được 10 điểm. Mình ngại nói với thầy vì sợ ảnh hưởng tình bạn. Mình cũng cần giữ điểm và muốn có một đồ án tốt để đưa vào hồ sơ xin việc.

**PV:** Có lần nào bạn đã nhờ giảng viên hỗ trợ chưa?

> **SV:** Có một lần bạn lấy mã trên mạng và giảng viên phát hiện. Mình nói lại phần mình phụ trách vì sợ cả nhóm bị liên lụy. Còn những lần phần việc bị chậm, mình thường chọn làm giúp. Mới hôm qua mình viết thêm một phần cho bạn để kịp hạn sáng hôm sau. Tự làm mất khoảng một tiếng, ngồi tranh luận có khi còn lâu hơn.

**PV:** Khi không thấy ai cập nhật, bạn dựa vào đâu để biết họ đang làm?

> **SV:** Mình xem GitHub, Drive rồi hỏi trên Zalo. Có hai bạn không đưa mã lên suốt hai tuần, mình không biết họ đang làm trên máy hay chưa bắt đầu. Cuối kỳ họ gửi file nén qua Zalo, chạy không được nên mình phải viết lại.

**PV:** Bạn muốn công cụ ghi nhận đóng góp tới mức nào?

> **SV:** Mình muốn xem lịch sử thay đổi, ai sửa phần nào và lúc nào để có căn cứ nói chuyện. Nếu biến thành bảng theo dõi hiệu suất thì mọi người sẽ ngại thử hoặc chỉ chăm làm cho số liệu đẹp.

**PV:** Theo bạn, giảng viên có thể làm gì để đánh giá công bằng hơn?

> **SV:** Mình muốn tách rõ điểm nhóm và điểm cá nhân. Có thể xem chất lượng mã, mức đóng góp qua lịch sử thay đổi, phần báo cáo và phần kiểm thử hoặc trình bày. Mình cũng muốn có nhận xét chéo ẩn danh. Có dữ liệu mà lúc chấm không ai xem thì nó cũng chẳng giúp được mấy.

<a id="sv004"></a>

### Biên bản phỏng vấn SV004

**PV:** Bạn giới thiệu một chút về mình và những đồ án đang làm nhé.

> **SV:** Tôi là Ngân, học năm 4 ngành Hệ thống thông tin. Ngoài giờ học tôi đi dạy toán. Kỳ này tôi làm hai đồ án nhóm, một môn Lập trình web và một môn Phân tích hệ thống.

**PV:** Nhóm thường bắt đầu và chia việc thế nào?

> **SV:** Nhận đề xong nhóm lập nhóm Zalo rồi lên kế hoạch. Tôi hay đứng ra lập bảng Google Sheets, ghi người phụ trách, việc, hạn nộp và trạng thái. Tôi hỏi xem từng bạn muốn làm gì, rồi chia theo phần mỗi người có kinh nghiệm.

**PV:** Trong đồ án gần nhất, lúc nào bạn thấy khó nhất?

> **SV:** Ở đồ án Lập trình web, từ tuần bốn có một bạn ít trả lời và không cập nhật. Gần hạn phần giao diện vẫn còn lỗi. Tôi nhắn trong nhóm rằng mình sẽ sửa phần còn vướng, rồi nhờ mọi người xem lại bản trên Drive.

**PV:** Lúc đó bạn nghĩ gì khi nhận sửa?

> **SV:** Tôi bực vì phải bỏ thời gian nghỉ, nhưng lo nhất là nhóm không kịp nộp. Tôi chọn làm thay vì sợ nếu báo ra hoặc đối đầu thì nhóm sẽ mất uy tín.

**PV:** Có lúc nào bạn đã nhờ giảng viên hỗ trợ không?

> **SV:** Có một lần ở môn Phân tích hệ thống. Sau ba tuần, một bạn không dự họp và chưa gửi phần việc nào. Tôi nhắn riêng. Giảng viên trao đổi lại với nhóm và gợi ý cách xử lý.

<a id="sv007"></a>

### Biên bản phỏng vấn SV007

**PV:** Bảo giới thiệu một chút về mình nhé.

> **SV:** Mình học năm 4 ngành Khoa học dữ liệu. Ngoài giờ học mình dạy toán hai buổi mỗi tuần.

**PV:** Kỳ này bạn làm những đồ án nào? Nhóm chia việc ra sao?

> **SV:** Có Học máy, Dữ liệu lớn và đồ án tốt nghiệp. Nhóm thường rủ các bạn đã làm chung rồi lập nhóm Zalo. Người đứng ra chia việc dựa vào sở trường. Đồ án tốt nghiệp của mình có hai bạn làm sạch dữ liệu, một bạn làm mô hình, một bạn viết báo cáo, còn mình đưa bản chạy lên máy chủ và quản lý mã trên GitHub.

**PV:** Bạn kể lần gần nhất phải thay đổi cách chia việc được không?

> **SV:** Gần hạn ba ngày, bạn làm mô hình báo dữ liệu lỗi, bạn viết báo cáo lại bị ốm. Mình sửa dữ liệu trước rồi viết thêm phần kết quả. Lúc nhắn hỏi ai làm tiếp được thì đã hai giờ sáng, không ai còn thức. Mình làm đến năm giờ rồi đi ngủ.

**PV:** Bạn có thường nhận thêm việc như thế không?

> **SV:** Có. Kỳ trước một bạn bận thực tập nên không làm kịp biểu đồ. Mình nghĩ thôi tự làm hai, ba tiếng cho kịp, đỡ tranh cãi. Có lần nhận thêm quá nhiều, phần mình cũng bị trễ. Giờ mình nghĩ nên nói sớm khi thấy việc có nguy cơ chậm.

**PV:** Bạn đã từng báo giảng viên chưa?

> **SV:** Chưa. Mình chỉ nghĩ đến chuyện đó nếu một bạn mất liên lạc hẳn. Bình thường mình nhắn riêng hoặc cố xử lý trong nhóm, vì sợ ảnh hưởng điểm và sau này gặp nhau cũng ngại.

**PV:** Bạn theo dõi việc bằng cách nào?

> **SV:** Tối dạy xong mình xem Zalo, GitHub và lịch sử sửa trên Google Docs. Notion thì có khi cả mình cũng quên cập nhật. Gần hạn hỏi lại mới biết ai đã làm xong.

**PV:** Một công cụ như thế nào thì bạn muốn dùng?

> **SV:** Nếu tự lấy được lịch sử commit hoặc chỉnh sửa tài liệu thì đỡ công. Bắt mình mở thêm một chỗ để đánh dấu từng việc thì dễ quên lắm.

**PV:** Bạn mong điều gì thay đổi ở cách chấm?

> **SV:** Điểm cá nhân nên phản ánh đóng góp thật, không phải chia đều 100% cho cả nhóm. Có thể cho thành viên góp ý về nhau và xem thêm lịch sử công việc khi chấm.

<a id="sv010"></a>

### Biên bản phỏng vấn SV010

**PV:** Bạn có thể giới thiệu về mình và các đồ án đang làm không?

> **SV:** Tôi là Bảo, học năm 4 ngành Thương mại điện tử. Kỳ này tôi học tám môn, có bốn đồ án nhóm, gồm Phân tích dữ liệu lớn, Marketing số, Quản trị dự án và đồ án tốt nghiệp. Tôi không đi làm thêm, tập trung vào việc học và chuẩn bị đi xin việc.

**PV:** Bạn thường chia việc thế nào?

> **SV:** Tôi chia theo phần mỗi người làm tốt. Có một bảng Excel ghi người phụ trách, phần việc, trạng thái và hạn nội bộ sớm hơn hạn nộp hai ngày. Ai gặp vướng thì tôi muốn họ báo sớm để nhóm còn xử lý.

**PV:** Có lần nào bạn phải làm lại phần người khác gần hạn không?

> **SV:** Có. Một bạn nộp phần nghiên cứu chép nguyên văn từ Wikipedia, tôi phải viết lại vào đêm trước hạn. Lúc đó bực nhưng vẫn phải sửa cho kịp.

**PV:** Bạn có từng báo giảng viên về việc đó chưa?

> **SV:** Chưa. Gần đến giờ nộp rồi, tôi nghĩ giải quyết trong nhóm nhanh hơn.

**PV:** Bạn theo dõi tiến độ bằng cách nào?

> **SV:** Tôi xem Zalo vào sáng sớm và buổi tối, hỏi từng phần đã đến đâu và có cần giúp gì không. Nếu cần thì xem lịch sử sửa trên Drive.

**PV:** Bạn thấy thế nào nếu công cụ tự ghi nhận hoạt động?

> **SV:** Tôi thấy ổn. Có lịch sử để đối chiếu thì đỡ phải hỏi lại nhiều lần.

**PV:** Theo bạn, thế nào là chấm công bằng?

> **SV:** Điểm nên tương xứng với phần mỗi người thực sự đóng góp. Tôi mong có cách nhìn lại công việc trước khi chấm, thay vì chỉ xem sản phẩm cuối cùng.

**PV:** Còn điều gì bạn muốn đề xuất?

> **SV:** Một mẫu chung trên Drive, kèm cách nhắc hạn và gom đường dẫn qua Zalo, sẽ dễ dùng hơn bắt cả nhóm học thêm một công cụ mới.

<a id="sv013"></a>

### Biên bản phỏng vấn SV013

**PV:** Thịnh giới thiệu một chút về mình nhé.

> **SV:** Mình học năm 2 ngành Khoa học máy tính. Sáng mình đi xe buýt tới trường. Tối vài buổi trong tuần và cuối tuần mình đi giao hàng. Kỳ này có ba đồ án nhóm, hạn nộp dồn vào cuối kỳ.

**PV:** Nhóm thường bắt đầu và chia việc ra sao?

> **SV:** Đạt lập nhóm Zalo, đưa đề lên Drive rồi ghi tên từng người trên Notion. Mình thích nhận phần của mình rồi làm xong đưa lên Drive, nên thấy việc cập nhật mỗi ngày hơi rườm rà.

**PV:** Có khi nào lịch làm thêm khiến bạn khó cập nhật không?

> **SV:** Có. Đi làm về mình chỉ muốn ngủ, sáng đi xe buýt cũng khó làm tiếp. Có hôm được nhắc thì mình trả lời đang làm, thật ra chưa bắt đầu. Nhiều lúc mình làm vào hai, ba giờ sáng trước ngày nộp.

**PV:** Khi gấp, bạn thường làm thế nào?

> **SV:** Có lúc mình lấy mã từ bài cũ hoặc dùng ChatGPT để sửa lại trước khi nộp. Mình chủ yếu muốn bài chạy được để qua môn, vẫn có tên trong báo cáo.

**PV:** Bạn kể lại một lần nhóm ghép bài sát hạn được không?

> **SV:** Ở môn Lập trình web, mình chỉ còn ít thời gian trước hạn mới mở máy làm. Đêm nộp, phần mã bị xung đột khi ghép. Mình không quen dùng GitHub nên gửi file nén qua Zalo để Đạt ghép. Đạt bực và gọi cho mình. Mình nghe rồi để bạn xử lý tiếp.

**PV:** Có lúc nào bạn phải làm giúp người khác không?

> **SV:** Có, Lan bị ốm trước hạn nộp môn Cơ sở dữ liệu. Đạt nhờ mình làm thêm một phần báo cáo. Mình thấy làm luôn nhanh hơn tranh luận, cả nhóm cũng đỡ trễ.

**PV:** Bạn thường xem tiến độ của mọi người hoặc nhờ giảng viên can thiệp không?

> **SV:** Ít khi xem, trừ khi có người gọi tên trên Zalo. Mình chưa nghĩ đến chuyện báo giảng viên. Theo mình thì dễ khiến nhóm khó nói chuyện với nhau hơn.

**PV:** Bạn thấy sao nếu có công cụ tự theo dõi công việc?

> **SV:** Mình không thích nếu nó theo dõi sát giờ làm. Lịch mình thất thường, nhìn số lần cập nhật dễ nghĩ mình không làm. Mình muốn nhóm nhìn vào phần nộp được.

**PV:** Bạn mong cách tổ chức đồ án thay đổi thế nào?

> **SV:** Bớt số đồ án nhóm trong một kỳ, hoặc cho làm cá nhân hay nhóm hai người. Ai nhận việc thì nộp đúng hạn, gặp vấn đề báo nhau, không nhất thiết ngày nào cũng cập nhật.

<a id="sv016"></a>

### Biên bản phỏng vấn SV016

**PV:** Bạn giới thiệu một chút về mình và nhóm hiện tại nhé.

> **SV:** Mình là Nam, học năm 3 ngành Hệ thống thông tin. Kỳ này mình có nhiều môn làm nhóm, nặng nhất là một đồ án web quản lý sự kiện và một ứng dụng ghi lại việc ăn uống. Nhận đề xong nhóm lập Zalo để bàn ý tưởng.

**PV:** Nhóm chia việc thế nào?

> **SV:** Thường bạn chủ động nhất chia trong buổi họp đầu. Mình hay nhận phần máy chủ hoặc cơ sở dữ liệu vì đã quen làm.

**PV:** Bạn có nhớ lần nào phải làm thêm ngoài phần được giao không?

> **SV:** Có lần phần đăng nhập còn lỗi, mình tự viết lại API rồi đưa bản sửa lên GitHub. Lần khác một bạn phụ trách giao diện im lặng gần một tuần, mình cũng làm giúp vì ngại va chạm và sợ trễ.

**PV:** Có lúc nào bạn báo giảng viên không?

> **SV:** Một lần có bạn không trả lời trên Zalo hai tuần, mình nhắn riêng. Thầy bảo nhóm tự giải quyết. Sau đó mình ngại báo hơn vì sợ bị xem là đi mách.

**PV:** Bạn thường dựa vào đâu để biết người khác đã làm đến đâu?

> **SV:** Mình xem có tin nhắn mới không, rồi xem thời điểm sửa file trên Drive. Nếu ai im lặng lâu thì cũng chỉ đoán, không biết họ đang làm trên máy hay chưa làm.

**PV:** Nếu hệ thống cho nhóm xem lịch sử hoạt động, bạn thấy sao?

> **SV:** Có căn cứ thì mình yên tâm hơn về chuyện công bằng. Nhưng nếu lúc nào cũng đem ra so sánh ai làm nhiều, mình cũng ngại.

**PV:** Mong muốn lớn nhất của bạn là gì?

> **SV:** Thật sự mình chỉ muốn có thể nói ‘không’ khi việc quá nhiều mà không lo mất bạn bè.

<a id="sv019"></a>

### Biên bản phỏng vấn SV019

**PV:** Em kể về việc học và làm nhóm hiện tại nhé.

> **SV:** Em vừa học vừa thực tập toàn thời gian. Trong nhóm em hay nhận phần máy chủ, rồi ghép các phần lại trước khi nộp.

**PV:** Đồ án gần nhất vướng ở đoạn nào?

> **SV:** Tuần nộp mới có bạn đưa phần giao diện lên nhánh chính, làm mã bị xung đột. Phần cơ sở dữ liệu cũng chưa thấy đâu. Em phải sửa xung đột, viết thêm phần cơ sở dữ liệu rồi làm báo cáo và slide. Hai ngày cuối em ngủ rất ít.

**PV:** Sao lúc đó em chọn làm giúp?

> **SV:** Em bực nhưng không muốn cãi nhau. Có lần em nhắc một bạn nộp báo cáo, bạn ấy bảo nếu làm nhanh thì làm hết đi. Sau đó em thường tự làm phần còn thiếu để kịp nộp.

**PV:** Em có từng báo giảng viên không?

> **SV:** Chưa. Có bạn cùng lớp từng báo. Sau khi giảng viên gọi cả nhóm lên nói chuyện, bạn ấy bị mọi người tránh mặt. Em cũng ngại bị hỏi vì sao không báo sớm.

**PV:** Em theo dõi tiến độ thế nào?

> **SV:** Trên xe buýt em mở bảng Excel trên Drive xem mục trạng thái. Mọi người hay quên cập nhật, nên em xem thêm lịch sử commit. Nhiều lúc tới khi ghép mã mới biết còn thiếu phần nào.

**PV:** Khi ghép bài, nhóm dùng GitHub ra sao?

> **SV:** Bọn em hay đưa thẳng mã vào nhánh chính. Tạo yêu cầu để người khác duyệt thì ít ai xem, lúc gấp cũng không chờ được. Có xung đột mới ngồi sửa.

**PV:** Công cụ theo dõi cần làm gì để em muốn dùng?

> **SV:** Đơn giản thôi. Ai làm xong thì đưa lên Drive hoặc GitHub. Nếu công cụ tự ghi nhận được thì tốt. Phải nhập thêm ở Notion, Trello hay Jira thì em không có thời gian.

**PV:** Em muốn giảng viên xem gì khi chấm?

> **SV:** Em muốn có mốc kiểm tra giữa kỳ và xem thêm lịch sử công việc. Có môn cho chấm chéo, nhưng mọi người ngại cho điểm thấp nên lại chấm giống nhau.

<a id="sv022"></a>

### Biên bản phỏng vấn SV022

**PV:** Quyên giới thiệu một chút về mình nhé.

> **SV:** Mình học năm 3 ngành Khoa học dữ liệu. Ngoài giờ học mình làm ở quán cà phê khoảng hai mươi giờ một tuần. Tối về mình thường làm đồ án.

**PV:** Nhóm thường chia việc ra sao?

> **SV:** Giảng viên thường chia nhóm bốn, năm người. Mình ghi các phần thu thập dữ liệu, xử lý, làm mô hình và viết báo cáo lên Notion để mọi người chọn. Ai chưa phản hồi thì mình nhắc trên Zalo.

**PV:** Có lần nào phần đã giao bị trễ không?

> **SV:** Có lần mình với Lan chuẩn bị dữ liệu rồi gửi Nam. Gần hạn Nam mới chạy thử và báo lỗi. Hôm đó mình đi làm về lúc mười giờ tối, sửa tới ba giờ sáng.

**PV:** Bạn đã nói gì với nhóm lúc đó?

> **SV:** Mình bảo Nam làm được đến đâu thì làm, phần còn lại mình sửa cho kịp. Mình thấy bất công vì đã làm xong việc của mình mà vẫn phải làm thêm. Mình không báo thầy vì sợ cả nhóm bị ảnh hưởng điểm.

**PV:** Bạn có gặp chuyện tương tự ở môn khác chưa?

> **SV:** Có, ở môn Dữ liệu lớn. Một bạn nhận xử lý dữ liệu nhưng gần hạn vẫn chưa gửi. Mình nhắc mấy lần, cuối cùng tự làm để nhóm kịp nộp.

**PV:** Bạn thường phát hiện việc chậm như thế nào?

> **SV:** Mình xem Notion và GitHub. Có bạn không cập nhật, đến sát hạn mới đưa mã lên. Có lần đã quá hạn hai ngày mình mới biết phần báo cáo còn chưa bắt đầu.

**PV:** Bạn muốn công cụ tự ghi nhận hoạt động tới mức nào?

> **SV:** Nếu nhóm dùng để trao đổi thì mình ủng hộ. Nếu chỉ nhìn số lần sửa, có thể có người sửa vụn vặt để số đẹp. Nên có người đọc lại mã và xem phần việc có chạy được không.

**PV:** Theo bạn, nhóm làm việc công bằng là thế nào?

> **SV:** Mọi người nhận hạn phù hợp, báo sớm nếu vướng và có người kiểm tra trước khi nộp. Ai làm nhiều hơn, chất lượng tốt hơn thì điểm cá nhân cũng nên phản ánh điều đó.

**PV:** Bạn muốn bổ sung điều gì về cách tổ chức nhóm?

> **SV:** Mình muốn giữa kỳ có buổi xem từng người đang làm gì. Việc cũng nên chia theo khả năng. Có nhóm mặc định giao các bạn nữ làm báo cáo và slide, trong khi mình muốn làm mô hình.

<a id="sv025"></a>

### Biên bản phỏng vấn SV025

**PV:** Bạn đang học gì và kỳ này có những đồ án nào?

> **SV:** Tôi là Hưng, học năm 3 ngành Khoa học máy tính. Ngoài giờ học tôi dạy thêm toán. Kỳ này tôi làm ứng dụng quản lý tài chính cá nhân, mô hình dự báo thời tiết và một bài về giao thức mạng.

**PV:** Bạn thường tổ chức nhóm thế nào?

> **SV:** Tôi hay hẹn một buổi trao đổi trên Google Meet rồi chia việc theo phần mỗi người đã làm quen. Bảng Google Sheets ghi mô tả, phụ trách, thời gian và trạng thái để mọi người xem chung.

**PV:** Lúc nào bạn thấy căng nhất ở đồ án tài chính?

> **SV:** Nhóm có khoảng sáu tuần. Sang tuần thứ năm, giao diện xong rồi nhưng phần xử lý dữ liệu và kết nối với API ngân hàng giả vẫn còn lỗi. Tôi lo trễ nên hẹn một buổi làm chung để xử lý.

**PV:** Có khi nào bạn tự nhận phần của người khác không?

> **SV:** Có. Ở đồ án dự báo thời tiết, một bạn lỡ hạn xử lý dữ liệu mà không báo. Tôi làm thay để nhóm còn chạy mô hình. Tôi không muốn góp ý trước cả nhóm, vì nói không khéo lại làm bạn ấy khó trao đổi.

**PV:** Khi nào bạn thấy cần báo giảng viên?

> **SV:** Tôi từng báo một lần ở đồ án mạng máy tính. Hai bạn không phản hồi hơn hai ngày. Tôi đã nhắn và gọi mà vẫn không biết các bạn có đang làm hay không.

**PV:** Bình thường bạn kiểm tra tiến độ bằng cách nào?

> **SV:** Tôi xem Google Sheets và Zalo. Có bạn chỉ báo xong nhưng chưa gửi tệp, tôi phải hỏi lại. Nhóm càng đông thì việc đó càng mất thời gian.

**PV:** Công cụ tự ghi nhận có giúp được không?

> **SV:** Có, nếu nó cho tôi xem việc nào đang vướng và tổng hợp được tiến độ. Tôi cũng muốn mọi người biết thông tin nào được lưu và ai có thể xem.

**PV:** Bạn mong giảng viên hỗ trợ gì thêm?

> **SV:** Tôi muốn có mẫu quản lý chung cho đồ án nhóm, chẳng hạn bảng ghi việc, người phụ trách, hạn và ghi chú. Giữa kỳ có cách phản hồi kín thì nhóm dễ phát hiện việc chia chưa hợp lý.

<a id="sv028"></a>

### Biên bản phỏng vấn SV028

**PV:** Bạn giới thiệu một chút về mình nhé.

> **SV:** Mình là Đạt, học năm nhất ngành Kỹ thuật phần mềm. Ngoài giờ học mình tham gia câu lạc bộ lập trình. Kỳ này có đồ án Lập trình hướng đối tượng, Web cơ bản và một ứng dụng làm cùng câu lạc bộ.

**PV:** Bạn thường chia việc thế nào?

> **SV:** Nhóm lập Zalo và dùng Git để ghép mã. Mình ghi việc vào Notion, hỏi xem ai quen phần nào. Có bạn nhận giao diện, có bạn xử lý phần chạy phía máy chủ, mình lo ghép các phần và xem lại mã.

**PV:** Đồ án gần nhất gặp lỗi lúc nào?

> **SV:** Cuối tuần nộp bài, phần của một bạn thiếu hàm, bạn khác đưa mã nhầm nhánh. Bản tự động kiểm tra không chạy được. Còn khoảng mười hai tiếng nên mình sửa lại phần bị lỗi, chạy thử rồi đưa lên bản nộp.

**PV:** Lúc đó bạn chọn tự sửa vì sao?

> **SV:** Mình bực và lo điểm nhóm. Giải thích rồi đợi các bạn sửa sẽ lâu, nên mình tự làm để kịp. Chuyện này xảy ra vài lần rồi.

**PV:** Bạn từng nhờ giảng viên giải quyết chưa?

> **SV:** Chưa. Mình ngại ảnh hưởng điểm và quan hệ trong lớp. Với lỗi gần nửa đêm thì báo cũng không giúp chạy được bài ngay.

**PV:** Bạn theo dõi việc của các bạn bằng cách nào?

> **SV:** Mình có bảng chưa làm, đang làm và đã xong trên Notion. Tối mình nhắc ở Zalo và xem lịch sử commit. Có lúc không ai trả lời, đến lúc ghép mới thấy phần đó còn trống.

**PV:** Bạn có muốn mọi người xem được mọi hoạt động ngay lúc đó không?

> **SV:** Mình muốn có dữ liệu để giải thích khi cần. Nếu cứ sửa gì là cả nhóm thấy ngay, nhiều bạn sẽ ngại thử vì sợ người khác chê mã chưa tốt.

**PV:** Theo bạn, chia việc công bằng là thế nào?

> **SV:** Không phải chia đều giờ làm; mà chia đều trách nhiệm kết quả. Bạn nào gặp khó cần được giúp sớm. Mình muốn có mốc xem tiến độ giữa kỳ và tiêu chí chấm từng người rõ hơn.

---

<a id="xac-dinh"></a>

## 8. Xác định vấn đề

### Số liệu khảo sát nổi bật
- 33% chọn "Năm 3" ở câu "Bạn là sinh viên năm mấy?"
- 80% chọn "2-3" ở câu "Học kỳ này bạn có bao nhiêu môn có đồ án/bài tập nhóm?"
- 47% chọn "Làm đúng phần được giao" ở câu "Trong nhóm, bạn thường đóng vai trò nào?"
- 93% chọn "Zalo/Messenger" ở câu "Nhóm bạn dùng công cụ nào để phối hợp?"
- 3% chọn mức 4-5 (Rất hài lòng) cho câu "Bạn hài lòng thế nào với cách chia việc trong nhóm gần nhất?" (TB 2.4/5)
- 57% chọn mức 4-5 (Rất thường xuyên) cho câu "Bạn có thường phải làm thay phần việc của thành viên khác không?" (TB 3.4/5)
- 93% chọn "Có người không làm hoặc làm trễ" ở câu "Những khó khăn lớn nhất khi làm nhóm của bạn là gì?"
- 47% chọn "Im lặng làm thay" ở câu "Khi có thành viên không làm phần của mình, bạn thường làm gì?"
- 77% chọn mức 4-5 (Rất ngại) cho câu "Bạn ngại đến mức nào khi phải báo giảng viên về thành viên không đóng góp?" (TB 4.1/5)
- 73% chọn mức 4-5 (Rất muốn) cho câu "Bạn muốn có một công cụ tự động ghi nhận đóng góp của từng thành viên đến mức nào?" (TB 4.0/5)
- 90% chọn "Lịch sử chỉnh sửa Google Docs/Drive" ở câu "Bạn sẵn sàng cho công cụ đó truy cập dữ liệu nào?"

### Các cụm chủ đề

Các cụm chủ đề chính rút ra từ khảo sát và phỏng vấn:

| Chủ đề | Bằng chứng tiêu biểu |
|---|---|
| Việc trễ dồn sang người khác | Q12/SV001 kể về phần API được nộp sát hạn. Q12/SV003 nói về lần phải ở lại xử lý sự cố ở nơi làm nên trễ phần việc nhóm. [SV022](#sv022) phải sửa lại phần mô hình tới sáng. |
| Làm thay để giữ hòa khí | Q12/SV006 chọn tự sửa biểu đồ vì ngại nói nặng. [SV004](#sv004) ưu tiên trao đổi trong nhóm. [SV007](#sv007) xem báo giảng viên là phương án cuối cùng. |
| Muốn đối chiếu dấu vết công việc | Q13/SV003 muốn nhóm xem được lịch sử công việc. Q13/SV004 muốn có bảng tổng hợp mức tham gia. [SV016](#sv016) thấy dữ liệu hữu ích nhưng ngại bị so sánh. |
| Muốn điểm phản ánh phần việc | [SV010](#sv010) muốn điểm tương xứng với đóng góp. Q13/SV019 muốn giảng viên có nguồn để đối chiếu. [SV022](#sv022) nhấn mạnh cả khối lượng và chất lượng. |
| Công cụ cần dễ dùng | Q13/SV006 muốn nhắc hạn tự động. [SV007](#sv007) hay quên cập nhật ở nhiều nơi. [SV019](#sv019) muốn ghi nhận từ Drive và GitHub để không phải nhập lại. |

Tra chi tiết từng mã tại [30 phiếu khảo sát](#phieu) và [10 biên bản phỏng vấn](#bien-ban).

### Observation → Finding → Insight
| Observation | Finding | Insight |
|---|---|---|
| Nhiều sinh viên mô tả việc phải thức đêm sửa code hoặc hoàn thành công việc của thành viên không đóng góp. | Việc không làm phần được giao có thể dẫn đến gánh nặng làm thay không công bằng và mức căng thẳng cao. | Không có cách minh bạch để xác định đóng góp thực tế, sinh viên cảm thấy bị ép làm thay và không có cơ chế bảo vệ bản thân. |
| Sinh viên thường bày tỏ nỗi sợ xung đột và không dám báo giảng viên về thành viên không làm việc. | Sợ ảnh hưởng quan hệ nhóm và bị coi là người khó chịu khiến họ im lặng và chấp nhận làm thay. | Cần một giải pháp tự động, ít can thiệp để hiện thị đóng góp mà không yêu cầu sinh viên phải đối mặt trực tiếp. |

### Pain points
| Loại | Mô tả |
|---|---|
| Bối cảnh | Thành viên không làm hoặc làm trễ gây gánh nặng làm thay cho người khác, dẫn đến việc phải thức đêm sửa code hoặc hoàn thành công việc của người khác. |
| Cảm xúc | Sợ xung đột, im lặng, không dám báo giảng viên hoặc bạn bè về thành viên không đóng góp vì lo ảnh hưởng quan hệ và bị coi là người khó chịu. |
| Chức năng | Thiếu công cụ tự động ghi nhận đóng góp thực tế (lịch sử chỉnh sửa Drive/GitHub) khiến việc xác định ai làm gì dựa vào cảm nhận chủ quan. |
| Bối cảnh | Điểm nhóm được chia đều bất chấp mức độ đóng góp thực tế, tạo cảm giác không công bằng và giảm động lực đóng góp. |
| Cảm xúc | Lo lắng và căng thẳng khi phải làm thêm việc của người khác mà không có bằng chứng để bảo vệ bản thân. |
| Chức năng | Công cụ quản lý dự án phức tạp (Notion, Trello, Jira) đòi hỏi thời gian học và cập nhật thủ công, làm tăng gánh nặng thay vì giảm. |
| Bối cảnh | Thiếu cơ chế kiểm tra giữa kỳ hoặc phản hồi ẩn danh để phát hiện sớm vấn đề không đóng góp. |

### Needs
- Nhận biết đóng góp thực tế của mỗi thành viên
- Giảm áp lực làm thay vì không có bằng chứng bảo vệ
- Tạo môi trường an toàn để phản hồi mà không sợ đối đầu
- Đảm bảo điểm số phản ánh đóng góp thực tế
- Giảm gánh nặng quản lý thủ công bằng cách tự động hóa
- Tích hợp với công cụ mà sinh viên đã dùng (Zalo, Drive, GitHub)

### Insights
- **Khi thành viên không làm việc, những thành viên khác cảm thấy phải làm thay và lo lắng.** — mâu thuẫn: Sợ xung đột khiến họ im lặng và không báo cáo. · bằng chứng: Nhiều trích dẫn mô tả việc thức đêm sửa code của người khác và sợ báo giảng viên.
- **Sinh viên muốn công cụ minh bạch ghi nhận đóng góp tự động.** — mâu thuẫn: Các công cụ hiện tại đòi hỏi nhập tay hoặc phức tạp, làm tăng gánh nặng. · bằng chứng: Các câu hỏi về muốn tự ghi nhận hoạt động file, và muốn công cụ đơn giản tích hợp Zalo/Drive.
- **Điểm nhóm chia đều làm giảm cảm giác công bằng và động lực.** — mâu thuẫn: Sinh viên muốn điểm số phản ánh đóng góp thực tế. · bằng chứng: Các phản hồi về muốn chia điểm theo đóng góp, và sự không công bằng khi mọi người cùng điểm.
- **Sinh viên sợ đối đầu khi phải chỉ ra thành viên không đóng góp.** — mâu thuẫn: Họ muốn giải quyết vấn đề mà không làm mất uy tín nhóm. · bằng chứng: Trích dẫn về im lặng, không dám ép, sợ bị coi là người khó chịu.

### 10 hiểu biết quan trọng nhất
1. Việc làm thay diễn ra phổ biến, gây gánh nặng và căng thẳng cho người gánh việc.
2. Sợ đối đầu khiến sinh viên im lặng không báo cáo vấn đề.
3. Sinh viên muốn công cụ tự động ghi nhận đóng góp từ GitHub, Drive, video.
4. Điểm nhóm chia đều được coi là không công bằng.
5. Cần cơ chế điểm cá nhân dựa trên đóng góp thực tế.
6. Công cụ phải đơn giản, tích hợp với Zalo/Drive, không cần học phức tạp.
7. Cần cảnh báo tự động khi thành viên chậm tiến độ.
8. Muốn báo cáo đóng góp rõ ràng để giảng viên chấm công bằng.
9. Sinh viên căng thẳng khi phải làm thêm việc mà không có bằng chứng bảo vệ.
10. Cần cơ chế phản hồi ẩn danh hoặc mốc kiểm tra giữa kỳ để can thiệp sớm.

### Nguyên tắc thiết kế
- Ghi nhận dấu vết hoạt động từ GitHub và Drive khi người dùng cấp quyền cho nguồn đã liên kết. Tin nhắn nhóm nằm ngoài phạm vi thu thập.
- Chỉ hiển thị thông tin nhóm cần để phối hợp, ưu tiên nhắc riêng và giữ số liệu hoạt động ở mức bằng chứng.
- Hỗ trợ quyết định công bằng: Xuất ra báo cáo đóng góp rõ ràng để giảng viên và nhóm sử dụng trong chấm điểm và phản hồi.

### POV (Problem Statement)
> Sinh viên hay phải gánh việc trong đồ án nhóm cần được ghi nhận công sức công bằng mà không phải tự đi nhắc hay tố bạn, bởi vì họ muốn giữ hòa khí và bảo vệ kết quả chung nên thường im lặng làm thay dù cảm thấy bất công.

| Phép kiểm tra | Đánh giá |
|---|---|
| Lấy người dùng làm trung tâm | Tập trung vào trải nghiệm và nhu cầu của sinh viên khi làm việc nhóm. |
| Có bằng chứng | Có câu khảo sát và tình huống phỏng vấn làm căn cứ. Xem bảng các cụm chủ đề để đối chiếu. |
| Cụ thể | Xác định rõ đối tượng (sinh viên hay gánh việc), nhu cầu (được ghi nhận công bằng mà không phải tố bạn) và nguyên nhân (muốn giữ hòa khí, bảo vệ kết quả chung). |
| Mở cho nhiều giải pháp | Không quy định một giải pháp cụ thể, để không gian cho các hướng thiết kế đa dạng. |
| Có thể hành động | Gợi ý các bước thiết kế cụ thể như thu thập dữ liệu tự động và cung cấp báo cáo minh bạch. |

### How Might We
1. Làm thế nào để bằng chứng đóng góp tự xuất hiện, để không ai phải là người lên tiếng một mình?
2. Làm thế nào để nhóm nhận biết sớm công việc đang chậm hoặc thiếu đóng góp mà không khiến thành viên cảm thấy bị giám sát?
3. Làm thế nào để những dạng đóng góp khác nhau được thể hiện đủ rõ để cả nhóm cùng xác nhận công bằng?

**Chọn HMW số 1** — Câu HMW thứ nhất chạm đúng mâu thuẫn cốt lõi: sinh viên cần bằng chứng công bằng nhưng không muốn trở thành người công khai tố bạn hoặc phá vỡ hòa khí nhóm.

### Empathy Map
![empathy](output/2_xac_dinh_van_de/empathy_map.png)

| Nói | Nghĩ | Làm | Cảm thấy |
|---|---|---|---|
| SV001 kể rằng điểm nhóm được chia đều và bạn ngại báo giảng viên vì sợ ảnh hưởng quan hệ. | Lo lắng về GPA và học bổng nên chấp nhận gánh thêm việc để đảm bảo kết quả. | Thức trắng đêm (đến 3-4h sáng) để sửa mã nguồn, lỗi khi ghép bài hoặc viết lại toàn bộ phần của thành viên khác. | Bực bội, ức chế khi gặp 'người không làm phần đã nhận' nhưng không thể lên tiếng. |
| Tôi chọn làm thay vì sợ nếu báo ra hoặc đối đầu thì nhóm sẽ mất uy tín, điểm có thể bị trừ và tôi không muốn bị coi là người khó đối xử. (SV004) | Cảm thấy bất công khi nỗ lực cá nhân không được ghi nhận tương xứng với điểm số. | Sử dụng Zalo, Google Drive, Notion, GitHub để phân công và theo dõi tiến độ. | Áp lực, kiệt sức vì vừa phải hoàn thành phần mình vừa phải gánh phần người khác. |
| “Nếu công cụ tự ghi nhận được thì tốt, để giảng viên có căn cứ xem xét.” (SV019) | Ngại va chạm, sợ bị đánh giá là 'kẻ mách lẻo' hoặc làm mất đoàn kết nhóm. | Nhắc nhở nhẹ nhàng trên nhóm Zalo nhưng khi không hiệu quả thì âm thầm làm thay. | Tội lỗi (đối với người bận rộn nhưng trễ deadline) hoặc thờ ơ (đối với người ít tham gia). |
| “Điểm nên tương xứng với phần mỗi người thực sự đóng góp, không nên chia đều.” (SV010) | Muốn có một công cụ khách quan làm bằng chứng thay vì phải tự mình đối đầu với bạn bè. | Copy code từ mạng hoặc dùng ChatGPT để đối phó với deadline khi không có thời gian làm thật. | Lo sợ về sự xung đột trong mối quan hệ bạn bè sau đồ án. |
| Lịch mình thất thường, nhìn số lần cập nhật dễ nghĩ mình không làm. (SV013) | Một số thành viên coi việc có người gánh thêm việc là điều hiển nhiên để tối ưu hóa thời gian cá nhân. | Gửi tin nhắn riêng cho giảng viên trong trường hợp cực đoan khi thành viên hoàn toàn biến mất. | Hụt hẫng khi giảng viên chỉ chấm điểm sản phẩm cuối cùng mà bỏ qua quá trình đóng góp. |

### Persona: Ngân - Người Gánh Team Tận Tụy (22 tuổi, Năm 4, Hệ thống thông tin)
> “Tôi chọn làm thay vì sợ nếu báo ra hoặc đối đầu thì nhóm sẽ mất uy tín”

Là sinh viên giỏi, thường đảm nhận vai trò trưởng nhóm. Có xu hướng cầu toàn và chịu trách nhiệm cao với kết quả chung của nhóm.

- **Mục tiêu:** Đạt GPA cao để giữ học bổng; Đảm bảo sản phẩm cuối cùng đạt chuẩn chất lượng; Tìm cách ghi nhận đóng góp công bằng mà không gây xung đột
- **Khó khăn:** Quá tải công việc do làm thay phần của thành viên ít tham gia; Thiếu công cụ chứng minh đóng góp thực tế với giảng viên; Áp lực tâm lý khi phải đóng vai 'người tốt' trong khi cảm thấy bất công
- **Hành vi:** Lập bảng phân công chi tiết trên Google Sheets; Nhắc nhở tiến độ hàng ngày qua Zalo; Âm thầm sửa lỗi và hoàn thiện bài vào đêm cuối trước deadline
- **Công cụ:** Zalo, Google Drive, Google Sheets
- **Động cơ:** Trách nhiệm với vai trò trưởng nhóm và nỗi sợ bị trừ điểm chung.

### Persona: Thịnh - Người Tối Ưu Hóa Nỗ Lực (19 tuổi, Năm 2, Khoa học máy tính)
> “Lịch mình thất thường, nhìn số lần cập nhật dễ nghĩ mình không làm.”

Sinh viên làm thêm nhiều giờ (shipper), coi trọng việc qua môn hơn là điểm số tuyệt đối. Thấy các công cụ quản lý rườm rà là sự kiểm soát.

- **Mục tiêu:** Qua môn với điểm C trở lên để không phải học lại; Giảm thiểu thời gian dành cho các thủ tục quản lý nhóm; Hoàn thành phần việc ở mức tối thiểu để được chấp nhận
- **Khó khăn:** Thời gian biểu không ổn định do làm part-time; Không thành thạo các công cụ phối hợp như GitHub, Notion; Cảm thấy bị áp lực bởi sự giám sát của trưởng nhóm
- **Hành vi:** Chỉ mở Zalo khi có thông báo @ tên; Làm bài vào 2-3h sáng trước ngày nộp; Nộp file zip qua Zalo thay vì commit lên GitHub để tránh xung đột mã
- **Công cụ:** Zalo, Google Drive
- **Động cơ:** Ưu tiên thời gian cho việc làm thêm và sinh hoạt cá nhân, muốn hoàn thành phần việc ở mức tối thiểu mà ít thủ tục.

### Journey Map
![journey](output/2_xac_dinh_van_de/journey_map.png)

| Giai đoạn | Hành động | Suy nghĩ | Cảm xúc | Điểm đau | Cơ hội |
|---|---|---|---|---|---|
| Hình thành nhóm | Chia nhóm ngẫu nhiên hoặc rủ bạn thân, tạo group Zalo. | Hy vọng gặp được đồng đội cùng chí hướng và năng lực. | 1 | Sự mơ hồ về năng lực thực tế của các thành viên. | Thiết lập quy tắc chung về đóng góp ngay từ đầu. |
| Phân công công việc | Họp khởi động, chia task dựa trên thế mạnh, ghi vào Sheet/Notion. | Kế hoạch có vẻ ổn, mọi người đều đồng ý với phần việc của mình. | 1 | Một số thành viên nhận việc quá sức hoặc nhận việc chỉ để 'có tên'. | Sử dụng template phân công chuẩn hóa từ giảng viên. |
| Triển khai (Giữa kỳ) | Làm việc độc lập, cập nhật tiến độ (hoặc im lặng), nhắc nhở qua Zalo. | Tại sao bạn kia không trả lời tin nhắn? Liệu họ có đang làm không? | 0 | Sự im lặng kéo dài của các 'người không làm phần đã nhận' gây lo lắng cho người gánh thêm việc. | Thiết lập mốc kiểm tra giữa kỳ bắt buộc để demo tiến độ. |
| Khủng hoảng (Sát deadline) | Phát hiện code lỗi/thiếu, lỗi khi ghép mã, thức trắng đêm làm thay. | Không thể tin được là họ nộp file rác lúc này! Mình phải tự làm hết thôi. | -2 | Kiệt sức về thể chất và phẫn nộ về tinh thần. | Công cụ tự động track commit/edit để cảnh báo sớm sự trì trệ. |
| Nộp bài và Chấm điểm | Nộp sản phẩm cuối, nhận điểm nhóm chia đều. | Lại chia đều 10/10. Thật không công bằng cho công sức mình bỏ ra. | -1 | Cảm giác bị lợi dụng và thất vọng về hệ thống đánh giá của nhà trường. | Áp dụng cơ chế chấm điểm cá nhân dựa trên log đóng góp thực tế. |

### Quan sát POEMS
| Thành phần | Ghi nhận |
|---|---|
| People | Những 'siêu nhân' gánh thêm việc kiệt sức và những 'bóng ma' im lặng đến ngày nộp bài. |
| Objects | Những dòng commit GitHub lúc 3 giờ sáng và những file 'final_final_v2' trên Drive. |
| Environment | Phòng trọ đêm khuya, quán net, thư viện và những group Zalo đầy thông báo chưa đọc. |
| Messages | Những lời hứa 'đang làm' và những lời xin lỗi 'mình ốm' sát giờ G. |
| Services | Zalo để hối thúc, GitHub để lưu trữ, và bảng điểm chia đều đầy bất công. |

### Bên liên quan (Stakeholders)
| Bên liên quan | Vai trò | Mối quan tâm |
|---|---|---|
| Sinh viên gánh thêm việc | Người điều phối và thực hiện chính | Sự công bằng trong điểm số, giảm tải áp lực công việc. |
| Thành viên ít tham gia | Thành viên thụ động | Hoàn thành môn học với thời gian tối thiểu, tránh áp lực bị nhắc nhở công khai. |
| Giảng viên | Người hướng dẫn và đánh giá | Chất lượng sản phẩm cuối cùng, quản lý lớp học hiệu quả. |
| Nhà trường/Khoa | Đơn vị quản lý đào tạo | Chuẩn đầu ra của sinh viên, uy tín chất lượng đào tạo. |

---

<a id="y-tuong"></a>

## 9. Lên ý tưởng

### 1. Brainstorm (30 ý tưởng)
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
- Tạo dashboard hiển thị bản đồ nhiệt hoạt động theo ngày/giờ cho mỗi thành viên
- Phát triển extension Chrome tự động ghi lại thời gian mở tài liệu liên quan đến môn học trên trình duyệt
- Áp dụng hệ thống huy hiệu nhỏ trong LMS (Moodle) khi thành viên đạt ngưỡng đóng góp nhất định
- Gửi báo cáo tuần tự động qua email cho giảng viên và toàn bộ nhóm mà không cần thành viên nào phải yêu cầu
- Đặt mã QR tại phòng học để sinh viên quét khi bắt đầu và kết thúc buổi làm việc nhóm
- Thêm chế độ ẩn danh trong bảng tổng quan để giảm áp lực xã hội khi xem tình hình chung
- Phát triển trò chơi nội bộ đổi hoạt động thành điểm kinh nghiệm và huy hiệu để khuyến khích tham gia
- Cung cấp màn hình lịch sử hoạt động cho từng file để giảng viên xem ai đã tác động và vào thời điểm nào
- Tích hợp hệ thống nhận diện khuôn mặt khi sinh viên vào phòng làm việc nhóm để ghi lại thời gian xuất hiện
- Tạo bản đồ rủi ro nhóm dựa trên việc trễ, bị chặn và chờ duyệt lâu, kèm giải thích thay vì chấm điểm thành viên
**Tương lai**
- Sử dụng công cụ theo dõi thời gian mã nguồn mở như Toggl, tích hợp qua API để ghi thời gian làm việc trên các tài liệu cụ thể
- Áp dụng AI phân tích nội dung commit để xác định mức độ đóng góp kỹ thuật (độ phức tạp, sửa lỗi, thêm tính năng)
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

### 2. Ý tưởng 'ngớ ngẩn' → đảo thành ý hay
| Ý tưởng ngớ ngẩn | Rút ra |
|---|---|
| Đánh dấu mỗi thành viên bằng màu sắc phát sáng trên áo khi họ tham gia làm việc, mọi người có thể nhìn thấy ngay ai đang ‘đi làm’ | Tạo cảm giác được công nhận ngay lập tức mà không cần công cụ theo dõi phức tạp, tăng động lực trực quan. |
| Áp dụng hệ thống điểm thưởng hoàn tiền: mỗi đóng góp được đổi thành điểm có thể rút tiền mặt nhỏ qua ví điện tử, khả năng nhận tiền trực tiếp. | Chuyển đóng góp thành một hình thức ghi nhận rõ ràng, làm giảm cảm giác công sức bị chiếm dụng. |

### 3. Kỹ thuật đảo ngược vấn đề
**Câu hỏi đảo ngược:** Điều gì xảy ra nếu cố tình che toàn bộ dữ liệu đóng góp để giảm áp lực và chỉ dựa vào niềm tin?
| Ý tiêu cực | Đảo thành tích cực |
|---|---|
| Sinh viên cảm thấy mất kiểm soát, lo lắng không biết ai công thực sự. | Giảm căng thẳng và áp lực giám sát, sinh viên thoải mái sáng tạo hơn. |
| Các thành viên có thể lợi dụng sự không minh bạch để thoải mái không làm việc mà không bị phát hiện. | Tín tưởng và trách nhiệm cá nhân được thúc đẩy khi không có sự giám sát. |
| Giảng viên thiếu căn cứ cụ thể để chấm điểm công bằng, dẫn đến tranh chấp. | Thời gian dành cho công việc thực tế tăng vì không cần phải nhập liệu hoặc kiểm tra báo cáo. |

### 4. Yêu cầu vs Ý tưởng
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
- TeamPulse tạo timeline metadata Drive/GitHub, gắn với nhiệm vụ và dùng quy trình gửi duyệt–xác nhận để tính tiến độ.
- Bot nhắc riêng trước hạn và bảng sức khỏe nhóm giải thích việc sắp hạn, trễ, bị chặn hoặc chờ duyệt lâu.
- Báo cáo đóng góp cuối kỳ tổng hợp nhiệm vụ đã xác nhận, bằng chứng liên quan và ý kiến không đồng thuận để giảng viên xem xét.

### 5. SCAMPER
| Chữ | Câu hỏi | Ý tưởng |
|---|---|---|
| S - Thay thế | Thay thế việc nhập tay thời gian làm việc bằng dữ liệu tự động từ các công cụ đã dùng? | Thay bảng check-in thủ công bằng metadata hoạt động Drive/GitHub và bước xác nhận của con người. |
| C - Kết hợp | Kết hợp bằng chứng máy với quyết định của con người như thế nào? | Ghép timeline Drive/GitHub với quy trình gửi duyệt, yêu cầu sửa và xác nhận nhiệm vụ. |
| A - Thích ứng | Có thể thích ứng cách kiểm soát tín hiệu rủi ro từ lĩnh vực khác không? | Dùng màu cảnh báo kiểu Andon cho việc trễ hoặc bị chặn, luôn kèm nguyên nhân và không xếp hạng người. |
| M - Điều chỉnh | Điều chỉnh cách hiển thị để giảm cảm giác bị giám sát như thế nào? | Chỉ hiển thị tiến độ nhiệm vụ đã xác nhận và rủi ro cần hành động, không hiện bảng đếm hoạt động cạnh tranh. |
| P - Dùng vào việc khác | Có thể dùng lịch sử xác nhận vào việc gì khác ngoài theo dõi tiến độ? | Dùng lịch sử thao tác để giải thích thay đổi phân công và hỗ trợ giảng viên xem xét khi có tranh chấp. |
| E - Loại bỏ | Loại bỏ việc hiển thị tên thành viên trong biểu đồ khi nhóm chọn chế độ ẩn danh? | Biểu đồ chỉ hiện biểu tượng và số liệu, không có tên khi chế độ ẩn danh bật. |
| R - Sắp xếp lại | Sắp xếp lại ưu tiên hiển thị để nhóm thấy điều cần xử lý trước? | Đưa việc sắp hạn, bị chặn và chờ duyệt lên đầu; phần bằng chứng chi tiết nằm trong từng nhiệm vụ. |

### 6. Cảm hứng từ sự tương đồng
| Lĩnh vực | Họ làm gì | Áp dụng |
|---|---|---|
| Công nghiệp sản xuất | Hệ thống Andon dùng tín hiệu trực quan để báo sự cố trên dây chuyền mà không cần một người liên tục lên tiếng. | Áp dụng tín hiệu kiểu Andon: khi công việc có rủi ro, bảng nhóm hiện biểu tượng vàng để nhắc mà không công khai chỉ trích cá nhân. |
| Game giáo dục | Nhiều trò chơi giáo dục dùng thanh tiến độ để người chơi thấy tiến trình mà không cần bảng xếp hạng công khai. | Thanh tiến độ đóng góp cá nhân hiển thị riêng trên thiết bị của mỗi sinh viên, chỉ giảng viên có thể xem tổng hợp. |

### 7. Đánh giá & Dot voting

Quy ước bỏ phiếu: nhóm 6 thành viên cùng chấm điểm và bỏ phiếu chọn các tính năng ưu tiên (mỗi thành viên có 10 phiếu, tối đa 2 phiếu cho một ý tưởng; tổng 60 phiếu).

| Ý tưởng | Mong muốn | Khả thi | Bền vững | Phiếu |
|---|---|---|---|---|
| Timeline tự động ghi metadata hoạt động từ Google Drive và GitHub | 5 | 4 | 4 | 8 |
| Quy trình người phụ trách gửi duyệt và thành viên khác xác nhận nhiệm vụ | 4 | 5 | 4 | 7 |
| Bot nhắc việc riêng trước hạn, không công khai phê bình thành viên | 4 | 4 | 5 | 7 |
| Bảng sức khỏe nhóm hiển thị tiến độ đã xác nhận và rủi ro kèm lý do | 4 | 3 | 3 | 6 |
| Cho phép bổ sung bằng chứng thủ công cho thuyết trình, họp và liên hệ giảng viên | 5 | 4 | 5 | 8 |
| AI gợi ý chia việc rồi để cả nhóm chỉnh sửa và chốt trong ba phút | 5 | 4 | 4 | 6 |
| Báo cáo cuối kỳ tổng hợp nhiệm vụ, bằng chứng và xác nhận của nhóm | 5 | 4 | 5 | 9 |
| Lịch sử thao tác và cơ chế ghi ý kiến không đồng thuận để xử lý tranh chấp | 5 | 4 | 5 | 9 |

![ma trận](output/3_len_y_tuong/ma_tran_y_tuong.png)

### 8. Giải pháp chốt: TeamPulse – “Công sức tự lên tiếng – không ai phải 'tố' ai.”
TeamPulse là ứng dụng web tự động ghi nhận bằng chứng hoạt động của từng thành viên trên Google Drive và GitHub mà không yêu cầu check-in hằng ngày. Hoạt động chỉ cho biết có tác động lên tài nguyên; nhiệm vụ chỉ được tính hoàn thành sau khi người phụ trách gửi duyệt và một thành viên khác xác nhận. Hệ thống cho phép bổ sung đóng góp không có dấu vết số, nhắc việc riêng và tạo báo cáo cuối kỳ để cả nhóm cùng xác nhận.

**Lý do chọn:** Hai cụm tính năng nhận phiếu cao nhất (9 phiếu: *Báo cáo đóng góp cuối kỳ* và *Lịch sử thao tác / xử lý tranh chấp*) cùng các tính năng đạt 7–8 phiếu (*ghi nhận hoạt động Drive/GitHub, xác nhận chéo, nhắc việc riêng, bổ sung bằng chứng thủ công*) đều nằm ở góc trên-phải của ma trận Mong muốn × Khả thi và được tích hợp thành giải pháp tổng thể **TeamPulse**, giải quyết trực tiếp mâu thuẫn cốt lõi mà không bắt sinh viên check-in hằng ngày hay tự lên tiếng tố bạn.

| Tính năng | Mô tả | Giải quyết |
|---|---|---|
| Tự động ghi nhận hoạt động Drive & GitHub | Đọc metadata ai sửa file, lúc nào qua Google Drive Activity API và GitHub API; không đọc nội dung file. | Khó chứng minh mức đóng góp; sợ phải nhắc hoặc tố bạn. |
| Bot nhắc việc riêng (Email/Web; mở rộng Zalo sau MVP) | Gửi nhắc nhở riêng cho người phụ trách trước hạn 2 ngày và 1 ngày qua Email/thông báo trình duyệt (kênh Zalo mở rộng sau MVP); không công khai bình luận. | Sợ check-in hằng ngày; lo lắng quên việc và cảm giác bị giám sát. |
| Bảng Sức khỏe nhóm (xanh/vàng/đỏ) | Hiển thị tiến độ chung của nhóm dựa trên nhiệm vụ đã được xác nhận, không hiện số commit hoặc xếp hạng. | Áp lực giám sát cao; muốn thông tin thấp can thiệp mà vẫn biết tình hình toàn bộ. |
| Báo cáo đóng góp cuối kỳ tự động PDF | Tổng hợp nhiệm vụ đã xác nhận và metadata hoạt động liên quan; cho phép mỗi thành viên bổ sung bằng chứng không có dấu vết số như thuyết trình hoặc họp. Thành viên có thể gửi ý kiến không đồng thuận riêng; sau khi nhóm xem xét, hệ thống xuất PDF nộp giảng viên. | Sợ đối đầu; cần bằng chứng minh bạch để giảng viên chấm điểm công bằng. |
| AI gợi ý việc và gắn file khi khởi tạo nhóm | Trưởng nhóm dán đề bài, LLM tách ra danh sách việc, đề xuất người làm và hạn chót, mỗi việc được gắn với file/thư mục Drive hoặc nhánh GitHub; nhóm chỉnh sửa và chốt trong 3 phút. | Tốn thời gian chia việc thủ công và khó liên kết nhiệm vụ với tài liệu cụ thể. |

**Khác biệt:** So với Trello/Notion/Zalo, TeamPulse không yêu cầu thành viên tự cập nhật tiến độ; thay vào đó, hệ thống tự động thu thập dữ liệu từ hoạt động thực trên Drive/GitHub, tạo báo cáo đóng góp đã được nhóm xác nhận để nộp giảng viên, và không đọc tin nhắn nhóm hoặc thực hiện check‑in hằng ngày.
**Công nghệ:** Google Drive Activity API, GitHub API, LLM (GPT-4o-mini) để trích xuất việc từ đề bài, React + TypeScript (PWA) cho giao diện web di động, Firebase Firestore lưu trạng thái nhiệm vụ và lịch sử nhắc nhở, dịch vụ gửi email (SendGrid) và thông báo trình duyệt cho nhắc việc riêng (Zalo OA mở rộng sau MVP)

#### Nguyên tắc thiết kế (Cố ý KHÔNG làm)
- Không đọc nội dung file hay tin nhắn nhóm (chỉ đọc metadata ai sửa file nào, lúc nào).
- Không tự chấm điểm theo số dòng code hay số commit, vì các chỉ số này dễ bị gian lận và không phản ánh chất lượng.
- Không xếp hạng thành viên.
- Không bắt check-in hằng ngày.
- Không bắt cài ứng dụng mới (dùng web di động, đăng nhập bằng Google).

### Mô hình kinh doanh
| Thành phần | Nội dung |
|---|---|
| Khách hàng mục tiêu | Sinh viên nhóm đồ án (miễn phí); Giảng viên/Khoa (trả phí để theo dõi nhiều nhóm, tích hợp Moodle) |
| Giá trị mang lại | Minh bạch đóng góp tự động, giảm xung đột, tiết kiệm thời gian chấm điểm và bảo vệ hòa khí trong nhóm. |
| Kênh tiếp cận | Web app truy cập trực tiếp qua trình duyệt; Plugin tích hợp Moodle cho giảng viên; Giới thiệu qua phòng lab CNTT và buổi đầu môn học |
| Nguồn doanh thu | Miễn phí cho sinh viên; phí gói khoa/giảng viên theo học kỳ hoặc theo năm |
| Cấu trúc chi phí | Phát triển và duy trì web app; hạ tầng cloud/Firebase; chi phí API; hỗ trợ người dùng |
| Đối tác chính | Phòng CNTT trường đại học (tích hợp Moodle); nhà cung cấp dịch vụ gửi thông báo qua Email (và Zalo OA ở giai đoạn sau MVP) |

#### Rủi ro
| Rủi ro | Giảm thiểu |
|---|---|
| Lo ngại về quyền riêng tư khi đọc hoạt động Drive/GitHub | Chỉ đọc metadata ai sửa, lúc nào; không đọc nội dung file hay tin nhắn. Yêu cầu cấp quyền rõ ràng từ mỗi người dùng và cung cấp tùy chọn tắt kết nối Drive/GitHub. |
| Nhóm không dùng Drive/Git (gửi file .zip cho nhau) | Cho phép đính kèm link hoặc tải file thủ công làm bằng chứng; mở rộng tương thích với Dropbox/OneDrive qua API tương tự trong phiên bản sau. |
| Người ít làm cảm thấy bị soi hoặc áp lực | Chỉ hiển thị trạng thái việc (done/late) mà không bình luận, không xếp hạng thành viên. Nhắc nhở được gửi riêng và có tùy chọn ẩn danh trong báo cáo cuối kỳ. |

### 9. Bảng thông tin ý tưởng
| Vấn đề | Phương châm | Giải pháp | Lợi ích |
|---|---|---|---|
| Sinh viên thường phải gánh việc trong đồ án nhóm mà không thể chứng minh công sức công bằng; họ sợ nhắc hoặc tố bạn vì muốn giữ hòa khí và thường im lặng làm thay, dẫn đến cảm giác bất công và giảm động lực. | Thu thập dữ liệu đóng góp tự động từ các nguồn mà sinh viên đã sử dụng (Google Drive, GitHub) mà không yêu cầu nhập tay; cung cấp thông tin thấp can thiệp qua bảng sức khỏe nhóm và nhắc việc riêng; tạo báo cáo đóng góp cuối kỳ sau khi nhóm xác nhận để nộp giảng viên. | TeamPulse tự động ghi nhận ai có hoạt động trên file nào, lúc nào qua Drive Activity API và GitHub API; AI gợi ý việc và gắn nguồn bằng chứng khi khởi tạo nhóm; bot nhắc việc riêng; tiến độ chỉ tính nhiệm vụ đã được người khác xác nhận; báo cáo cuối kỳ cho phép bổ sung bằng chứng ngoài hệ thống và ghi nhận ý kiến không đồng thuận. | Giảm gánh nặng phải tự nhắc hoặc tố bạn; cung cấp bằng chứng minh bạch để giảng viên chấm điểm công bằng; hạn chế cảm giác bị giám sát; tiết kiệm thời gian chia việc và bảo vệ hòa khí nhóm. |

### 10. Storyboard 6 khung
| Khung | Cảnh | Lời thoại | Cảm xúc |
|---|---|---|---|
| 1 | Phòng học, nhóm sinh viên (Ngân, Thịnh và hai bạn) bắt đầu đồán môn, nhìn đề bài với bối rối về việc chia công việc. | Ngân: "Lần này chúng ta phải chia việc sao cho công bằng, nhưng tôi không muốn phải cứ nhắc mọi người." Thịnh: "Tôi cũng lo nếu mình làm nhiều thì sẽ bị chỉ trích." | Lo lắng, không chắc chắn |
| 2 | Trong quá trình làm việc, Ngân phải âm thầm thức đêm làm thay phần của Thịnh khi gần hạn vì Thịnh bận làm thêm; Ngân thấy bất công nhưng ngại lên tiếng. | Ngân (nghĩ trong lòng): "Mình gánh thêm việc nhưng không ai biết." Ngân (định nhắn nhóm rồi thôi): "..." | Bất lực, cảm giác không được công nhận |
| 3 | Ngân mở TeamPulse trên điện thoại, dán đề bài vào ô nhập; AI gợi ý danh sách việc, đề xuất người làm và gán file/thư mục Drive hoặc nhánh GitHub; nhóm chỉnh sửa và chốt trong 3 phút. | AI: "Đề xuất: 1. Nghiên cứu tài liệu – Thịnh – file Drive ‘Nghiên cứu’. 2. Viết mã – Ngân – nhánh GitHub ‘frontend’..." Ngân: "Được, chúng ta chấp nhận." | Nhẹ nhõm, cảm thấy được hỗ trợ |
| 4 | Trong tuần làm việc, TeamPulse nền tảng ghi nhận tự động mỗi khi Thịnh commit code hoặc Ngân chỉnh sửa file Drive; khi một việc sắp tới hạn, bot gửi nhắc nhở riêng qua email cho Thịnh. | Bot (email): "Nhắc nhở: Việc ‘Viết mã’ còn 2 ngày tới hạn. Vui lòng kiểm tra." Thịnh (đọc email): "Cảm ơn, mình sẽ làm ngay." | An tâm, cảm thấy được nhắc nhẹ mà không bị áp lực |
| 5 | Cuối kỳ, TeamPulse tạo báo cáo đóng góp PDF; mỗi thành viên xem phần của mình, bổ sung bằng chứng thuyết trình và họp; nhóm đồng ý và xuất file; có tùy chọn ẩn danh nếu không đồng ý. | Ngân: "Phần việc của mình đã được xác nhận và có các hoạt động liên quan." Thịnh: "Tôi thêm phần thuyết trình vào mục bằng chứng khác." Cả nhóm: "Đồng ý." | Thỏa mãn, cảm thấy được công nhận |
| 6 | Giảng viên nhận báo cáo PDF từ TeamPulse, chấm điểm dựa trên mức đóng góp minh bạch; nhóm duy trì hòa khí và cảm thấy công bằng trong quá trình học tập. | Giảng viên: "Báo cáo thể hiện rõ nhiệm vụ, bằng chứng và lịch sử xác nhận để tôi xem xét." Nhóm (cười): "Cuối cùng công sức của mọi người đã được trình bày rõ." | Công bằng, nhẹ nhõm và được ghi nhận |

---

<a id="prototype"></a>

## 10. Nguyên mẫu TeamPulse

Mở [prototype HTML](output/4_prototype/index.html) và thêm `?v=1` hoặc `?v=2` ở cuối địa chỉ. [Kịch bản NV1–NV3](test_plan.yaml) mô tả những thao tác cần thử ở mỗi phiên bản.

![V1 wireframe](output/4_prototype/anh/v1_tong_quan.png)

![V2 nguyên mẫu cải tiến](output/4_prototype/anh/v2_tong_quan.png)

### So sánh thao tác NV1–NV3 giữa V1 và V2

| Nhiệm vụ | V1 wireframe | V2 nguyên mẫu cải tiến |
|---|---|---|
| NV1 · Chia việc | M1 → M2 → M3. Dán đề bài và chốt giao việc được; M3 chưa có thao tác đổi người hoặc gắn nguồn. | Dán đề bài, mở gợi ý, đổi người, gắn nguồn Drive/GitHub và chốt giao việc ngay tại M3. |
| NV2 · Xem việc & gửi duyệt | M1 → menu ☰ → M4. Xem được màn Việc của tôi; chưa có thao tác Gửi duyệt. | M1 → tab Việc của tôi (M4). Xem hoạt động tự ghi nhận, bấm **Gửi duyệt** và chuyển sang **Chờ duyệt**. |
| NV3 · Bảng đóng góp & bằng chứng | Menu ☰ → Báo cáo → Đóng góp. Thêm được bằng chứng mẫu và gửi nhóm xác nhận; chưa có phản hồi ẩn danh. | Tab Đóng góp (M5) → **+ Thêm bằng chứng khác** → gửi nhóm xác nhận; có tùy chọn **Không đồng ý (ẩn danh)** và khóa nút xuất khi chưa đủ xác nhận. |

Xem quy trình kịch bản đầy đủ tại [test_plan.yaml](test_plan.yaml) và đặc tả nghiệp vụ tại [SPEC.md](SPEC.md).

---

<a id="thu-nghiem-v1"></a>

## 11. Thử nghiệm V1

- Số người thử nghiệm: **10** (chi tiết từng lượt xem tại [ket_qua_test_v1.csv](output/5_thu_nghiem/ket_qua_test_v1.csv))
- Điểm SUS trung bình: **31.2/100** → F (kém) (thấp nhất 25, cao nhất 38)
- Mức độ muốn dùng: **2.3/5**

**Lưu ý phạm vi chấm V1 & V2:** Cả hai vòng V1 và V2 đều được chấm trên cùng kịch bản đầy đủ NV1–NV3 (gồm đổi người/gắn file ở M3 và gửi duyệt ở M4). Ở V1, do bản wireframe chưa hỗ trợ các thao tác này và menu 3 cấp khó tìm, tỷ lệ tự hoàn thành chỉ đạt 37%; sang V2 khi bổ sung đủ thao tác thì tỷ lệ tự hoàn thành tăng lên 87%.

- Tỷ lệ tự hoàn thành (không cần gợi ý): **11/30 (37%)** · Cần gợi ý: **13/30 (43%)** · Không hoàn thành: **6/30 (20%)**

### Kết quả theo nhiệm vụ
| Nhiệm vụ | Hoàn thành | Cần gợi ý | Thất bại | Thời gian TB |
|---|---|---|---|---|
| NV1: Dán đề bài để AI chia việc, đổi người làm một việc, gắn việc 'Viết chương 2' với file Drive, rồi chốt giao việc | 2 | 5 | 3 | 98s |
| NV2: Xem TeamPulse đã tự ghi nhận hoạt động file chưa, rồi gửi một việc để thành viên khác duyệt | 4 | 4 | 2 | 54s |
| NV3: Mở bảng đóng góp, thêm bằng chứng 'thuyết trình giữa kỳ' cho phần của bạn, rồi gửi cả nhóm xác nhận | 5 | 4 | 1 | 86s |

![nhiệm vụ](output/5_thu_nghiem/bieu_do_test_v1.png)

### Vấn đề chính & đề xuất
| Vấn đề | Số người | Mức độ | Đề xuất |
|---|---|---|---|
| Nút "Chia việc" không dễ thấy (vị trí, kích thước). | 8 | Cao | Thêm nút "Chia việc" dạng button nổi bật ở trang nhóm hoặc tab dưới, kích thước đủ lớn, vị trí cố định. |
| Menu điều hướng sâu (3 cấp) và thiếu thanh tab dưới cùng. | 8 | Trung bình | Thêm thanh tab dưới cùng 4 mục chính (Trang nhóm, Việc của tôi, Báo cáo, Cài đặt) để thay thế menu hamburger, làm giảm bước truy cập. |
| Nút (+ Thêm bằng chứng khác) nhỏ, không rõ và thiếu tùy chọn "Không đồng ý (ẩn danh)". | 6 | Trung bình | Tăng kích thước nút (+ Thêm bằng chứng khác) và làm nổi bật, đồng thời thêm nút "Không đồng ý (ẩn danh)" ngay cạnh "Gửi nhóm xác nhận". |
| M3 không cho đổi người phụ trách hoặc gắn file ngay, phải vào từng việc sau khi chốt. | 4 | Cao | Cho phép đổi người phụ trách và gắn file ngay tại M3 (trước khi chốt), hiển thị các nút "Đổi người" và "Đính kèm file". |
| Thiếu bộ lọc/sắp xếp và thông báo đẩy. | 5 | Thấp | Thêm filter và sắp xếp cho danh sách việc và bảng đóng góp, và triển khai thông báo push khi có cập nhật từ thành viên. |

### Điểm người dùng thích
- Tự động nhận và ghi nhận file từ Drive/GitHub.
- Gửi duyệt nhanh (một cú bấm).
- Giao diện trực quan, hiển thị hoạt động rõ ràng.

### Feedback Capture Grid
| ➕ Thích | Δ Cần cải thiện |
|---|---|
| • Tự động ghi nhận hoạt động từ Drive & GitHub, không phải check-in hằng ngày.<br>• AI gợi ý chia việc từ đề bài giúp tiết kiệm thời gian ban đầu.<br>• Cơ chế "hoạt động ≠ hoàn thành" + xác nhận chéo hạn chế tình trạng ỷ lại.<br>• Progress bar và màu trạng thái giúp nắm tình hình nhóm nhanh.<br>• Có luồng tổng hợp đóng góp cuối kỳ để nộp giảng viên. | • Thiếu thanh tab dưới cùng (bottom tab bar); menu ☰ lồng 3 cấp quá sâu.<br>• Nút "Chia việc" đặt ở cuối trang bằng chữ nhỏ, rất dễ bỏ lỡ.<br>• M3 chưa cho đổi người làm và gắn file trực tiếp trước khi chốt.<br>• Nút "+ Thêm bằng chứng" nhỏ và thiếu tùy chọn "Không đồng ý (ẩn danh)".<br>• Cần thêm tooltip/hướng dẫn ngắn cho người dùng lần đầu. |

| ❓ Câu hỏi | 💡 Ý tưởng mới |
|---|---|
| • Khi AI gợi ý việc xong, có chỉnh sửa tên/hạn/người làm ngay trên M3 được không?<br>• Cơ chế xác nhận chéo quy định bao nhiêu người duyệt trong nhóm 5 người?<br>• Hệ thống nhận diện hoạt động GitHub theo commit, branch hay PR?<br>• Có thể đổi người làm cho nhiều việc cùng lúc hoặc xuất báo cáo theo tuần không?<br>• Có hỗ trợ thông báo đẩy (push notification) khi sắp đến hạn không? | • Thêm thanh tab dưới 4 mục (Trang nhóm / Việc của tôi / Báo cáo / Cài đặt).<br>• Tích hợp Google Calendar tự tạo mốc deadline và nhắc việc cá nhân.<br>• Cho phép đính kèm ghi âm ngắn/ảnh làm bằng chứng cho buổi thuyết trình.<br>• Thêm thao tác vuốt nhanh trên từng việc ở M4 để gửi duyệt hoặc gắn file.<br>• Cho phép xuất báo cáo đóng góp định dạng chuẩn kèm tùy chọn phản hồi ẩn danh. |
### Trích lời 'nói to' khi làm nhiệm vụ
- SV003 (NV1): “À, chỗ nút AI nằm ở đâu ạ? Em cuộn xuống mới thấy ạ.”
- SV006 (NV1): “À, mình tìm nút chia việc không thấy cả...”
- SV009 (NV1): “Nút 'Chia việc' để ở cuối trang chữ nhỏ quá, mình lướt qua mấy lần mới thấy. Sang M3 bấm hoài vào tên người làm mà không đổi được, tưởng bị lỗi. Nếu chưa hỗ trợ đổi trực tiếp thì nên làm rõ hoặc cho chỉnh ngay tại màn hình này luôn.”
- SV012 (NV1): “à sao không thấy nút chia việc à”
- SV015 (NV1): “À, nút này ở đâu vậy?”
- SV018 (NV1): “Chức năng này còn mockup à? Đổi người làm không được, gắn file Drive cũng không được, để tôi chốt luôn cho đỡ mất thời gian.”
- SV021 (NV1): “À, ra là link chữ ở dưới cùng à... Mình tưởng là nút bấm. Và M3 này sao không cho đổi người, không cho gắn file ngay? Phải chốt xong mới vào sửa à?”
- SV024 (NV1): “À, nút Chia việc ở cuối trang à?”

### Kết luận
Người dùng đánh giá cao tính năng tự động hóa file và giao diện trực quan, nhưng vẫn gặp khó khăn trong việc định vị nút chính và tùy chọn quan trọng. Cải thiện điều hướng và bổ sung các trạng thái giao diện sẽ làm tăng tính sử dụng và thuyết phục người dùng dùng app này.

---

<a id="thu-nghiem-v2"></a>

## 12. Thử nghiệm V2

- Số người thử nghiệm: **10** (chi tiết từng lượt xem tại [ket_qua_test_v2.csv](output/5_thu_nghiem/ket_qua_test_v2.csv))
- Điểm SUS trung bình: **56.8/100** → D (dưới trung bình) (thấp nhất 32, cao nhất 70)
- Mức độ muốn dùng: **3.1/5**

- Tỷ lệ tự hoàn thành (không cần gợi ý): **26/30 (87%)** · Cần gợi ý: **4/30 (13%)** · Không hoàn thành: **0/30 (0%)**

### Kết quả theo nhiệm vụ
| Nhiệm vụ | Hoàn thành | Cần gợi ý | Thất bại | Thời gian TB |
|---|---|---|---|---|
| NV1: Dán đề bài để AI chia việc, đổi người làm một việc, gắn việc 'Viết chương 2' với file Drive, rồi chốt giao việc | 8 | 2 | 0 | 58s |
| NV2: Xem TeamPulse đã tự ghi nhận hoạt động file chưa, rồi gửi một việc để thành viên khác duyệt | 9 | 1 | 0 | 37s |
| NV3: Mở bảng đóng góp, thêm bằng chứng 'thuyết trình giữa kỳ' cho phần của bạn, rồi gửi cả nhóm xác nhận | 9 | 1 | 0 | 37s |

![nhiệm vụ](output/5_thu_nghiem/bieu_do_test_v2.png)

### Vấn đề chính & đề xuất
| Vấn đề | Số người | Mức độ | Đề xuất |
|---|---|---|---|
| Vị trí và kích thước các nút chính (AI gợi ý, thêm bằng chứng, gửi duyệt) không rõ ràng, khiến người dùng gặp khó khăn trong việc tìm chúng. | 6 | Cao | Tăng kích thước nút, thêm nhãn rõ ràng và đặt ở vị trí dễ thấy hơn. |
| Thiếu hướng dẫn cho người dùng mới, như tooltip hoặc hướng dẫn ngắn, gây nhầm lẫn. | 4 | Trung bình | Thêm tooltip giải thích nhanh khi lần đầu dùng và hướng dẫn 1 phút. |
| Quá trình đính kèm file phức tạp với nhiều bước, biểu tượng nhỏ và thời gian tải chậm. | 6 | Trung bình | Tối ưu quy trình, cho phép kéo thả file và cải thiện tốc độ tải. |
| Thông báo nhanh (toast) ngắn và trạng thái màu (Xanh/Vàng/Đỏ) không rõ ràng, khiến người dùng bỏ lỡ thông báo. | 3 | Thấp | Làm dài thời gian hiện toast và thêm tooltip giải thích trạng thái. |
| Tab điều hướng bị gián đoạn khi sử dụng, ảnh hưởng đến trải nghiệm liên tục. | 3 | Thấp | Rút gọn tab để giảm gián đoạn. |

### Điểm người dùng thích
- Tính năng AI gợi ý việc được nhiều người dùng đánh giá cao và giúp phân công công việc hiệu quả.
- Tự động ghi nhận hoạt động file và tiến độ làm việc giúp theo dõi dễ dàng và minh bạch.
- Ứng dụng tổng thể tiện lợi cho việc quản lý và hợp tác nhóm, đặc biệt với giao diện mockup hi‑fi.

### Feedback Capture Grid
| ➕ Thích | Δ Cần cải thiện |
|---|---|
| • Thanh tab dưới cùng (Nhóm / Việc của tôi / Đóng góp) dễ chuyển đổi.<br>• Nút "+ Chia việc" luôn hiển thị rõ ràng ở màn hình chính.<br>• Chip người làm, hạn chót và file Drive/GitHub hiển thị trực quan ngay tại M3.<br>• Nút "+ Thêm bằng chứng khác" và tùy chọn "Không đồng ý (ẩn danh)" rõ ràng hơn V1.<br>• Giao diện có màu sắc, trạng thái và thông báo nhanh (toast) xác nhận nhanh. | • Nút "AI gợi ý việc" và "+ Thêm bằng chứng khác" cần nổi bật hơn nữa.<br>• Quy trình gắn file từ Drive/GitHub cần gọn hơn, hỗ trợ kéo-thả hoặc tải từ máy.<br>• Thông báo nhanh (toast) biến mất hơi nhanh, nên hiển thị lâu hơn để kịp đọc.<br>• Cần tooltip giải thích nhanh cho người mới về màu trạng thái (Xanh/Vàng/Đỏ).<br>• Cần thông báo rõ khi thành viên khác xác nhận việc đã gửi duyệt. |

| ❓ Câu hỏi | 💡 Ý tưởng mới |
|---|---|
| • AI gợi ý việc dựa trên tiêu chí nào để phân công người làm?<br>• Tự ghi nhận tiến độ tính theo việc đã xác nhận hay theo số lần chỉnh sửa?<br>• Nếu dùng tùy chọn "Không đồng ý (ẩn danh)" thì giảng viên sẽ xem thông tin gì?<br>• Việc không có file số thì người phụ trách gửi duyệt như thế nào?<br>• Có thể tùy chỉnh màu trạng thái hoặc xuất báo cáo theo tuần không? | • Thêm chế độ tập trung tắt thông báo khi đang làm việc sâu.<br>• Cho phép đánh dấu nhiệm vụ ưu tiên và bình luận trực tiếp trên từng việc.<br>• Tích hợp lịch cá nhân để gợi ý thời gian rảnh khi phân công/họp nhóm.<br>• Cho phép xem trước file Drive trực tiếp trong ứng dụng.<br>• Mở rộng kênh nhắc hạn tự động (như Zalo/Email tùy chọn) ở giai đoạn sau MVP. |
### Trích lời 'nói to' khi làm nhiệm vụ
- SV003 (NV1): “Em dán đề bài rồi nhấn AI gợi ý việc ạ”
- SV006 (NV1): “Mình thấy vậy thôi, để AI chia xong nha!”
- SV009 (NV1): “À, mình nghĩ chúng ta có thể thử thêm chức năng này thì hay lắm, anh em xem lại nhé.”
- SV012 (NV1): “À, nút AI ở đâu ạ?”
- SV015 (NV1): “Giao diện này dễ nhìn hơn bản trước, mình dán đề bài rồi chỉnh người làm ngay được.”
- SV018 (NV1): “Đổi người làm và gắn file trực tiếp ở M3 nhanh hơn hẳn, đỡ phải mở từng việc.”
- SV021 (NV1): “Ôi, AI gợi ý việc này OK lắm, mình chỉ cần đổi người làm và gắn file thôi!”
- SV024 (NV1): “Mình sẽ bấm vào tab Việc của tôi, dán đề bài, bấm AI gợi ý, chọn người làm, gắn file, chốt.”

### Kết luận
TeamPulse là một ứng dụng hữu ích với các tính năng cơ bản được hiểu rõ, nhưng cần cải thiện giao diện để các nút và hướng dẫn rõ ràng hơn. Việc tối ưu vị trí nút, quy trình đính kèm file và thông báo sẽ giúp người dùng mới làm quen dễ dàng hơn. Tổng thể, app có tiềm năng cao nhưng cần tinh chỉnh để trải nghiệm mượt mà hơn.
