function taoFormKhaoSat() {
  var form = FormApp.create("Khảo sát: Trải nghiệm làm đồ án nhóm của sinh viên");
  form.setDescription("Khảo sát phục vụ đồ án môn Tư duy thiết kế (UIT). Ẩn danh, mất khoảng 4 phút.");
  form.setProgressBar(true);
  form.addMultipleChoiceItem().setTitle("Bạn là sinh viên năm mấy?").setChoiceValues(["Năm 1", "Năm 2", "Năm 3", "Năm 4 trở lên"]).setRequired(true);
  form.addMultipleChoiceItem().setTitle("Học kỳ này bạn có bao nhiêu môn có đồ án/bài tập nhóm?").setChoiceValues(["0", "1", "2-3", "Từ 4 trở lên"]).setRequired(true);
  form.addMultipleChoiceItem().setTitle("Trong nhóm, bạn thường đóng vai trò nào?").setChoiceValues(["Trưởng nhóm", "Thành viên tích cực", "Làm đúng phần được giao", "Ít tham gia"]).setRequired(true);
  form.addCheckboxItem().setTitle("Nhóm bạn dùng công cụ nào để phối hợp?").setChoiceValues(["Zalo/Messenger", "Google Drive/Docs", "Notion/Trello", "GitHub", "Google Sheet/Excel phân công", "Không dùng gì cụ thể"]).setRequired(true);
  form.addScaleItem().setTitle("Bạn hài lòng thế nào với cách chia việc trong nhóm gần nhất?").setBounds(1, 5).setLabels("Rất không hài lòng", "Rất hài lòng").setRequired(true);
  form.addScaleItem().setTitle("Bạn có thường phải làm thay phần việc của thành viên khác không?").setBounds(1, 5).setLabels("Chưa bao giờ", "Rất thường xuyên").setRequired(true);
  form.addCheckboxItem().setTitle("Những khó khăn lớn nhất khi làm nhóm của bạn là gì?").setChoiceValues(["Có người không làm hoặc làm trễ", "Chia việc không đều", "Không rõ ai đang làm gì", "Khó sắp lịch họp", "Trễ deadline chung", "Mâu thuẫn ý kiến", "Khó chứng minh mức đóng góp khi chấm điểm"]).setRequired(true);
  form.addMultipleChoiceItem().setTitle("Khi có thành viên không làm phần của mình, bạn thường làm gì?").setChoiceValues(["Nhắn riêng nhắc nhở", "Nhắc trong group chung", "Báo giảng viên", "Im lặng làm thay", "Không ghi tên người đó vào báo cáo"]).setRequired(true);
  form.addScaleItem().setTitle("Bạn ngại đến mức nào khi phải báo giảng viên về thành viên không đóng góp?").setBounds(1, 5).setLabels("Không ngại", "Rất ngại").setRequired(true);
  form.addScaleItem().setTitle("Bạn muốn có một công cụ tự động ghi nhận đóng góp của từng thành viên đến mức nào?").setBounds(1, 5).setLabels("Không muốn", "Rất muốn").setRequired(true);
  form.addCheckboxItem().setTitle("Bạn sẵn sàng cho công cụ đó truy cập dữ liệu nào?").setChoiceValues(["Lịch sử chỉnh sửa Google Docs/Drive", "Commit GitHub", "Tin nhắn nhóm (AI chỉ tóm tắt)", "Biên bản họp", "Không cho truy cập gì"]).setRequired(true);
  form.addParagraphTextItem().setTitle("Kể lại một lần làm nhóm khiến bạn bực nhất. Chuyện gì đã xảy ra?").setRequired(false);
  form.addParagraphTextItem().setTitle("Nếu có 'cây đũa thần' cho việc làm nhóm, bạn muốn nó làm gì?").setRequired(false);
  Logger.log('Link điền form: ' + form.getPublishedUrl());
  Logger.log('Link chỉnh sửa: ' + form.getEditUrl());
}

function taoFormTest() {
  var form = FormApp.create("Thử nghiệm prototype TeamPulse");
  form.setDescription("Mở prototype: prototype/index.html  (thay bằng link Figma khi có). Làm lần lượt từng nhiệm vụ, sau đó trả lời. Mất khoảng 7 phút.");
  form.setProgressBar(true);
  form.addMultipleChoiceItem().setTitle('Bạn là sinh viên năm mấy?').setChoiceValues(['Năm 1','Năm 2','Năm 3','Năm 4 trở lên']).setRequired(true);
  form.addPageBreakItem().setTitle("NV1: Dán đề bài để AI chia việc, đổi người làm một việc, gắn việc 'Viết chương 2' với file Drive, rồi chốt giao việc");
  form.addMultipleChoiceItem().setTitle("Kết quả NV1").setChoiceValues(["Hoàn thành", "Hoàn thành nhưng cần gợi ý", "Không hoàn thành"]).setRequired(true);
  form.addTextItem().setTitle("Thời gian NV1 (giây, ước lượng)");
  form.addParagraphTextItem().setTitle("Bạn bị vướng ở đâu khi làm NV1?");
  form.addPageBreakItem().setTitle("NV2: Xem TeamPulse đã tự ghi nhận hoạt động file chưa, rồi gửi một việc để thành viên khác duyệt");
  form.addMultipleChoiceItem().setTitle("Kết quả NV2").setChoiceValues(["Hoàn thành", "Hoàn thành nhưng cần gợi ý", "Không hoàn thành"]).setRequired(true);
  form.addTextItem().setTitle("Thời gian NV2 (giây, ước lượng)");
  form.addParagraphTextItem().setTitle("Bạn bị vướng ở đâu khi làm NV2?");
  form.addPageBreakItem().setTitle("NV3: Mở bảng đóng góp, thêm bằng chứng 'thuyết trình giữa kỳ' cho phần của bạn, rồi gửi cả nhóm xác nhận");
  form.addMultipleChoiceItem().setTitle("Kết quả NV3").setChoiceValues(["Hoàn thành", "Hoàn thành nhưng cần gợi ý", "Không hoàn thành"]).setRequired(true);
  form.addTextItem().setTitle("Thời gian NV3 (giây, ước lượng)");
  form.addParagraphTextItem().setTitle("Bạn bị vướng ở đâu khi làm NV3?");
  form.addPageBreakItem().setTitle('Đánh giá chung (SUS)');
  form.addScaleItem().setTitle("SUS1. Tôi nghĩ tôi sẽ muốn dùng sản phẩm này thường xuyên.").setBounds(1, 5).setLabels('Rất không đồng ý', 'Rất đồng ý').setRequired(true);
  form.addScaleItem().setTitle("SUS2. Tôi thấy sản phẩm phức tạp không cần thiết.").setBounds(1, 5).setLabels('Rất không đồng ý', 'Rất đồng ý').setRequired(true);
  form.addScaleItem().setTitle("SUS3. Tôi thấy sản phẩm dễ sử dụng.").setBounds(1, 5).setLabels('Rất không đồng ý', 'Rất đồng ý').setRequired(true);
  form.addScaleItem().setTitle("SUS4. Tôi nghĩ tôi cần người kỹ thuật hỗ trợ mới dùng được.").setBounds(1, 5).setLabels('Rất không đồng ý', 'Rất đồng ý').setRequired(true);
  form.addScaleItem().setTitle("SUS5. Các chức năng được kết hợp với nhau hợp lý.").setBounds(1, 5).setLabels('Rất không đồng ý', 'Rất đồng ý').setRequired(true);
  form.addScaleItem().setTitle("SUS6. Tôi thấy sản phẩm có quá nhiều chỗ không nhất quán.").setBounds(1, 5).setLabels('Rất không đồng ý', 'Rất đồng ý').setRequired(true);
  form.addScaleItem().setTitle("SUS7. Tôi nghĩ hầu hết mọi người sẽ học dùng sản phẩm này rất nhanh.").setBounds(1, 5).setLabels('Rất không đồng ý', 'Rất đồng ý').setRequired(true);
  form.addScaleItem().setTitle("SUS8. Tôi thấy sản phẩm rất rườm rà, khó thao tác.").setBounds(1, 5).setLabels('Rất không đồng ý', 'Rất đồng ý').setRequired(true);
  form.addScaleItem().setTitle("SUS9. Tôi thấy tự tin khi dùng sản phẩm.").setBounds(1, 5).setLabels('Rất không đồng ý', 'Rất đồng ý').setRequired(true);
  form.addScaleItem().setTitle("SUS10. Tôi phải học nhiều thứ trước khi dùng được sản phẩm.").setBounds(1, 5).setLabels('Rất không đồng ý', 'Rất đồng ý').setRequired(true);
  form.addPageBreakItem().setTitle('Góp ý (Feedback Capture Grid)');
  form.addParagraphTextItem().setTitle('➕ Điều bạn THÍCH ở prototype này là…');
  form.addParagraphTextItem().setTitle('Δ Bạn ước prototype này có thể / cần cải thiện…');
  form.addParagraphTextItem().setTitle('❓ Câu hỏi bạn còn thắc mắc');
  form.addParagraphTextItem().setTitle('💡 Nếu prototype này … thì sao? (ý tưởng mới)');
  form.addScaleItem().setTitle('Bạn muốn dùng sản phẩm này cho đồ án nhóm tới đến mức nào?').setBounds(1, 5).setLabels('Không muốn', 'Rất muốn').setRequired(true);
  Logger.log('Link điền form: ' + form.getPublishedUrl());
  Logger.log('Link chỉnh sửa: ' + form.getEditUrl());
}
