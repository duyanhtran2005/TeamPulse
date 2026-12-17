"""Sinh Google Apps Script tạo Google Form (1 cú click):
- taoFormKhaoSat(): form khảo sát từ form.yaml
- taoFormTest():    form thử nghiệm prototype (nhiệm vụ + SUS + Feedback Grid) từ test_plan.yaml
Cách dùng: script.google.com → Dự án mới → dán code → chọn hàm → Chạy → xem link trong Nhật ký."""
import json

from .usability import KQ, SUS


def _j(x):
    return json.dumps(x, ensure_ascii=False)


def build(form, plan=None):
    js = ["function taoFormKhaoSat() {",
          f"  var form = FormApp.create({_j(form['ten_form'])});",
          f"  form.setDescription({_j(form.get('mo_ta', ''))});",
          "  form.setProgressBar(true);"]
    for q in form["cau_hoi"]:
        t = _j(q["tieu_de"])
        req = "true" if q["loai"] != "text" else "false"
        if q["loai"] == "single":
            js.append(f"  form.addMultipleChoiceItem().setTitle({t}).setChoiceValues({_j(q['lua_chon'])}).setRequired({req});")
        elif q["loai"] == "multi":
            js.append(f"  form.addCheckboxItem().setTitle({t}).setChoiceValues({_j(q['lua_chon'])}).setRequired({req});")
        elif q["loai"] == "scale":
            js.append(f"  form.addScaleItem().setTitle({t}).setBounds({q['min']}, {q['max']})"
                      f".setLabels({_j(q['nhan_min'])}, {_j(q['nhan_max'])}).setRequired({req});")
        else:
            js.append(f"  form.addParagraphTextItem().setTitle({t}).setRequired({req});")
    js += ["  Logger.log('Link điền form: ' + form.getPublishedUrl());",
           "  Logger.log('Link chỉnh sửa: ' + form.getEditUrl());", "}", ""]
    if plan:
        js += ["function taoFormTest() {",
               f"  var form = FormApp.create({_j('Thử nghiệm prototype ' + plan['ten_san_pham'])});",
               f"  form.setDescription({_j('Mở prototype: ' + plan.get('link_prototype', '') + '. Làm lần lượt từng nhiệm vụ, sau đó trả lời. Mất khoảng 7 phút.')});",
               "  form.setProgressBar(true);",
               "  form.addMultipleChoiceItem().setTitle('Bạn là sinh viên năm mấy?').setChoiceValues(['Năm 1','Năm 2','Năm 3','Năm 4 trở lên']).setRequired(true);"]
        for t in plan["nhiem_vu"]:
            js += [f"  form.addPageBreakItem().setTitle({_j(t['id'] + ': ' + t['ten'])});",
                   f"  form.addMultipleChoiceItem().setTitle({_j('Kết quả ' + t['id'])}).setChoiceValues({_j(KQ)}).setRequired(true);",
                   f"  form.addTextItem().setTitle({_j('Thời gian ' + t['id'] + ' (giây, ước lượng)')});",
                   f"  form.addParagraphTextItem().setTitle({_j('Bạn bị vướng ở đâu khi làm ' + t['id'] + '?')});"]
        js.append("  form.addPageBreakItem().setTitle('Đánh giá chung (SUS)');")
        for i, q in enumerate(SUS):
            js.append(f"  form.addScaleItem().setTitle({_j(f'SUS{i + 1}. ' + q)}).setBounds(1, 5)"
                      ".setLabels('Rất không đồng ý', 'Rất đồng ý').setRequired(true);")
        js += ["  form.addPageBreakItem().setTitle('Góp ý (Feedback Capture Grid)');",
               "  form.addParagraphTextItem().setTitle('➕ Điều bạn THÍCH ở prototype này là…');",
               "  form.addParagraphTextItem().setTitle('Δ Bạn ước prototype này có thể / cần cải thiện…');",
               "  form.addParagraphTextItem().setTitle('❓ Câu hỏi bạn còn thắc mắc');",
               "  form.addParagraphTextItem().setTitle('💡 Nếu prototype này … thì sao? (ý tưởng mới)');",
               "  form.addScaleItem().setTitle('Bạn muốn dùng sản phẩm này cho đồ án nhóm tới đến mức nào?').setBounds(1, 5)"
               ".setLabels('Không muốn', 'Rất muốn').setRequired(true);",
               "  Logger.log('Link điền form: ' + form.getPublishedUrl());",
               "  Logger.log('Link chỉnh sửa: ' + form.getEditUrl());", "}"]
    return "\n".join(js) + "\n"
