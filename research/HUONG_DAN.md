# HƯỚNG DẪN A → Z – ĐỒ ÁN TƯ DUY THIẾT KẾ (bản luyện tập cá nhân)

Máy chạy LLM để làm toàn bộ 5 bước. Khi chạy `report`, hệ thống tự kiểm định/làm sạch phần chữ của
hai vòng usability test trước khi ráp Word; số liệu gốc (SUS, thời gian, trạng thái) không bị LLM sửa.

---

## 0. Trong thư mục có gì

```
DoAn_TDTK/
└── ver1_simulator/
    ├── HUONG_DAN.md          ← file này
    ├── KE_HOACH.md           ← lịch theo ngày
    ├── chay.bat              ← bấm để chạy (Windows)
    ├── config.yaml           ← đề tài, số lượng, TÊN/MSSV in trên bìa báo cáo
    ├── form.yaml             ← 13 câu khảo sát
    ├── interview_guide.yaml  ← kịch bản phỏng vấn 6 phần
    ├── test_plan.yaml        ← 5 màn hình + 3 nhiệm vụ test + mô tả V1/V2
    ├── concept.md            ← mô tả ý tưởng (bước góp ý, tuỳ chọn)
    ├── prototype/
    │   ├── index.html        ← PROTOTYPE BẤM ĐƯỢC (mở bằng Chrome)
    │   └── anh/              ← ảnh chụp sẵn V1 + V2 (đã chèn vào báo cáo)
    └── output/               ← (tự sinh ra khi chạy) TẤT CẢ kết quả nằm ở đây
```

Sau khi chạy xong, `output/` sẽ có:

| Thư mục / file | Nội dung | Dùng cho |
|---|---|---|
| `1_thau_cam/` | 30 phiếu khảo sát (CSV), 11 biểu đồ, 10 biên bản phỏng vấn, báo cáo phỏng vấn | Chương 2 |
| `2_xac_dinh_van_de/` | Affinity, Observation→Insight, Pain point/Need, POV, 3 HMW, Empathy Map (ảnh), 2 Persona, Journey Map (ảnh), POEMS, bên liên quan | Chương 2–3 |
| `3_len_y_tuong/` | 30 ý tưởng, SCAMPER, đảo ngược, yêu cầu vs ý tưởng, ma trận (ảnh), dot voting, giải pháp, mô hình kinh doanh, storyboard (ảnh) | Chương 4, 7 |
| `5_thu_nghiem/` | Kết quả test V1 và V2: tỉ lệ hoàn thành, thời gian, SUS, Feedback Grid, biểu đồ so sánh | Chương 6 |
| `BaoCao_TuDuyThietKe.docx` | **Báo cáo Word khoảng 22 trang, đã ráp sẵn đủ 8 chương + phụ lục** | Nộp |
| `DanY_Slide_10phut.md` | 12 slide: nội dung, hình dùng, lời nói | Thuyết trình |

---

## 1. Cài đặt (15 phút, làm 1 lần)

1. **Cài Python:** vào python.org → Download → cài. Ở màn hình đầu **tick "Add python.exe to PATH"**.
2. **Lấy key GroqCloud:** vào https://console.groq.com/keys, tạo key rồi copy chuỗi `gsk_...`.
3. **Tạo file `.env`:** vào `ver1_simulator`, đổi tên `.env.example` thành `.env`, dán key vào dòng `GROQ_API_KEY=`. Không gửi hoặc commit key.
   (Windows ẩn đuôi file: trong File Explorer chọn View → Show → File name extensions.)
4. **Điền bìa báo cáo:** mở `config.yaml`, sửa mục `sinh_vien:` (họ tên, MSSV, mã lớp).
5. **Chạy thử:** mở `ver1_simulator`, bấm vào thanh địa chỉ, gõ `cmd` rồi Enter. Trong cửa sổ đen, gõ:
   ```
   chay.bat all --mock          (CMD)
   .\chay.bat all --mock        (PowerShell)
   ```
   Lần đầu sẽ mất 1–2 phút để cài thư viện. Thấy dòng `📁 Kết quả trong: ...output_mock` là cài đặt đã OK.
   Thư mục `output_mock` chỉ là dữ liệu giả để thử, xem xong có thể xoá.

---

## 2. Chạy thật

> ⚠️ **PowerShell** (dấu nhắc `PS Z:\...>`) bắt buộc gõ `.\chay.bat ...`. **CMD** thì gõ `chay.bat ...` là được.

```
.\chay.bat models    ← xem model free đang có (★ = đang dùng)
.\chay.bat kiemtra   ← thử từng model trong MODELS: model nào trả JSON được (mỗi model tốn 1 lượt)
.\chay.bat all       ← chạy toàn bộ
```

- **Chọn model trước khi chạy `all`:** chạy `kiemtra`. Nó in sẵn một dòng `MODELS=...` chỉ gồm các model chạy được; copy dòng đó dán đè vào `.env`.
  - **Groq khuyên dùng:** `openai/gpt-oss-120b` làm model chính, `openai/gpt-oss-20b` dự phòng.
  - **Nên tránh:** model chuyên code (`coder`, `laguna`…), model quá nhỏ (`mini`, `nano`, `lightning`), model nhạc/ảnh (`lyria`) và model kiểm duyệt (`safety`).
  - **Danh sách free thay đổi thường xuyên**, nên chạy `models` để xem lại khi cần.
- **Lỗi "JSON không hợp lệ":** model trả lời sai định dạng. Câu trả lời gốc được lưu trong `output/_loi_llm/` để xem. Cách xử lý: chạy `kiemtra` rồi bỏ các model hay lỗi khỏi `MODELS`.

- Khi có `GROQ_API_KEY`, chương trình tự ưu tiên GroqCloud và dùng `GROQ_MODELS`; nếu không có thì mới dùng OpenRouter.
- Giới hạn Groq trong `config.yaml` là chốt an toàn cục bộ, không đại diện quota thật trên tài khoản.
- Nếu dùng OpenRouter free, gói free thường chỉ đủ một phần quy trình mỗi ngày:
  - **Ngày 1:** lệnh `all` chạy xong persona, khảo sát, phỏng vấn, xác định vấn đề, rồi báo `⏸️ hết lượt`. **Bình thường.**
  - **Ngày 2:** gõ lại **đúng** `chay.bat all`. Nó bỏ qua phần đã xong và làm tiếp ý tưởng, test V1, test V2, rồi báo cáo.
  - Muốn chạy ổn định một mạch: dùng GroqCloud hoặc tài khoản OpenRouter có credit.
- Mỗi lượt mất khoảng 3–20 giây. Khảo sát 30 người mất chừng 10 phút. Cứ để máy chạy và đi làm việc khác.
- Muốn chạy lại một bước vì chưa ưng: thêm `--lam-lai`, ví dụ `chay.bat ideate --lam-lai`.
  Riêng khảo sát/phỏng vấn thì xoá file tương ứng trong `output/_du_lieu_tho/` rồi chạy lại.

---

## 3. Kiểm tra đầu ra sau khi máy chạy xong

Các bước sinh dữ liệu, tổng hợp, làm sạch kết quả test và ráp báo cáo đều tự động. Bạn chỉ cần mở file
Word/slide cuối để xác nhận hình thức trước khi nộp; ver1 vẫn phải được ghi rõ là nghiên cứu mô phỏng bằng LLM.

### Bước 1 – Thấu cảm (~1 giờ)
- [ ] Đọc 3–4 biên bản trong `output/1_thau_cam/phong_van/`. **Đánh dấu 5–6 câu nói "đắt"** để dùng trong slide.
- [ ] Mở `ket_qua_khao_sat.md`, chọn **3 con số gây ấn tượng nhất** cho slide 2.
- [ ] *(Nên làm)* Tự đóng vai người phỏng vấn, đọc to kịch bản `interview_guide.yaml` với 1–2 người bạn. Đây là phần luyện kỹ năng thật.

### Bước 2 – Xác định vấn đề (~1,5 giờ)
- [ ] Đọc `output/2_xac_dinh_van_de/xac_dinh_van_de.md`. Tự hỏi: *insight có thật sự "có mâu thuẫn" không? POV có nhắc tới giải pháp không (không được nhắc)?*
- [ ] Chưa ưng thì sửa thẳng trong `xac_dinh.json` (mở bằng Notepad, giữ đúng dấu ngoặc kép), sau đó chạy `chay.bat ideate --lam-lai` và `chay.bat report`.
- [ ] *(Nên làm cho đẹp)* Vẽ lại **Affinity map** trên FigJam (figma.com/figjam, miễn phí): mỗi trích dẫn là 1 sticky note, gom theo cụm, chụp ảnh. Làm tương tự **Persona** bằng mẫu "Persona" trên Canva. Thay ảnh vào báo cáo.

### Bước 3 – Lên ý tưởng (~45 phút)
- [ ] Đọc `3_len_y_tuong/len_y_tuong.md`. Bỏ phiếu lại thật: tự chọn 3 ý tưởng bạn thích nhất, xem có khớp giải pháp máy chọn không.
- [ ] *(Nên làm)* Vẽ **storyboard 6 khung** bằng hình que trên giấy, hoặc dùng Canva "Storyboard", theo nội dung trong bảng. Lưu thành `ver1_simulator/prototype/anh/storyboard.png`. Báo cáo sẽ tự dùng ảnh này thay cho bản chữ.

### Bước 4 – Nguyên mẫu (~2–3 giờ)
- [ ] Mở `ver1_simulator/prototype/index.html` bằng Chrome và bấm thử cả 3 nhiệm vụ:
  - Nút **V1 wireframe** / **V2 mockup** để đổi phiên bản.
  - Nút **Xem tất cả màn hình** để xem 5 màn hình cạnh nhau.
- [ ] **Đưa vào Figma** (đề bài yêu cầu có dùng công cụ tạo nguyên mẫu). Có 2 cách:
  - **Nhanh:** trong Figma cài plugin **html.to.design**, dùng extension Chrome của plugin đó để chụp trang prototype đang mở. Bạn sẽ có các layer chỉnh được. Sau đó vào **Prototype** trong Figma, nối các nút: FAB → M2 → M3 → M1, tab bar.
  - **Chắc ăn:** tạo frame iPhone 14 (390×844) và dựng lại 5 màn hình theo ảnh trong `prototype/anh/v2_M1…M5.png`, mất khoảng 2 giờ. Dùng UI kit có sẵn trong Figma Community cho nhanh.
- [ ] Copy link Figma (Share → Copy link), dán vào `link_prototype` trong `test_plan.yaml`.
- [ ] Nếu thay đổi màn hình so với bản HTML, sửa mô tả trong `test_plan.yaml` rồi chạy `chay.bat test --vong 2 --lam-lai`.

### Bước 5 – Thử nghiệm (~30 phút)
- [ ] Đọc `5_thu_nghiem/ket_qua_test_v1.md` và `_v2.md`. Nắm 3 con số: **SUS V1 → V2**, **tỉ lệ hoàn thành**, **vấn đề lớn nhất của V1 và cách V2 sửa**.
- [ ] *(Nên làm để luyện)* Cho 2–3 người bạn bấm thử prototype thật theo 3 nhiệm vụ. Bạn đóng vai người điều phối (không giải thích cách làm) và bấm giờ. Form test có sẵn: `chay.bat gform`, rồi chạy hàm `taoFormTest` (xem mục 4).

### Báo cáo Word (~1,5 giờ)
- [ ] Mở `output/BaoCao_TuDuyThietKe.docx`.
- [ ] Bấm chuột phải vào dòng "(Mở bằng Word → … Update Field…)" ở trang Mục lục → **Update Field** → **Update entire table**.
- [ ] Tìm (Ctrl+F) chữ **`[Chèn`** và thay bằng ảnh bạn tự làm (Affinity, storyboard…), nếu có.
- [ ] Đọc lướt từng chương, sửa câu nào thấy "máy" quá. Đặc biệt **viết lại mục 8.2 Bài học bằng giọng của bạn**.
- [ ] Nếu thầy có mẫu báo cáo riêng: copy từng chương dán sang mẫu (Paste → Keep Text Only, rồi áp style của mẫu).
- [ ] File → Save As → PDF.

### Slide 10 phút (~2 giờ)
- [ ] Mở `output/DanY_Slide_10phut.md`. Làm 12 slide trên Canva hoặc Google Slides: **mỗi slide 1 hình lớn + tối đa 3 dòng chữ**. Đường dẫn hình nằm ở dòng 🖼.
- [ ] Slide 9 (demo): quay màn hình bấm prototype 60–90 giây (Windows: **Win + Alt + R** với Xbox Game Bar, hoặc dùng Clipchamp).
- [ ] Tập nói theo dòng 🗣 có bấm giờ, 2 lượt.

---

## 4. Tạo Google Form (khi muốn luyện với người thật)

1. Chạy `chay.bat gform`, mở `output/tao_google_form.gs` bằng Notepad, copy toàn bộ.
2. Vào https://script.google.com → **Dự án mới** → xoá code mẫu → dán.
3. Ở thanh trên, chọn hàm `taoFormKhaoSat` (hoặc `taoFormTest`) → **Chạy** → cấp quyền (Nâng cao → Đi tới dự án).
4. Xem link ở **Nhật ký thực thi**.
5. Dữ liệu thu được: trong Google Form vào Câu trả lời → Tải .csv → bỏ vào `ver1_simulator/data/thuc_te/`. Sau đó chạy:
   - `chay.bat analyze --thuc-te` để phân tích dữ liệu thật.
   - `chay.bat compare` để so dữ liệu mô phỏng với dữ liệu thật.

---

## 5. Chuẩn bị trả lời câu hỏi của thầy

| Câu hỏi có thể gặp | Gợi ý trả lời (lấy từ output) |
|---|---|
| Insight quan trọng nhất là gì? Bằng chứng đâu? | Insight số 1 + cột "bằng chứng" trong `xac_dinh_van_de.md` |
| Vì sao POV không nhắc tới app? | POV phải mở cho nhiều giải pháp (5 phép kiểm tra – slide Buổi 3) |
| Khác gì Trello/Notion? | Mục "Khác biệt" trong `len_y_tuong.md` |
| Vì sao chọn ý tưởng này trong 30 ý? | Ma trận Mong muốn × Khả thi + dot voting |
| V1 sai ở đâu, V2 sửa thế nào? | Bảng "Vấn đề chính" V1 + `thay_doi_so_voi_v1` trong `test_plan.yaml` |
| SUS là gì, bao nhiêu là tốt? | Thang 0–100, trung bình khoảng 68; trên 68 là tốt hơn mức trung bình |
| Kiếm tiền thế nào? Rủi ro riêng tư? | Chương 7 |

---

## 6. Lỗi thường gặp

| Lỗi | Cách xử lý |
|---|---|
| `'python' is not recognized` | Cài lại Python và tick "Add to PATH", rồi mở lại cửa sổ cmd |
| `Thiếu OPENROUTER_API_KEY` | File phải tên đúng `.env` (không phải `.env.txt`) |
| `401` | Key sai, tạo key mới |
| `⏸️ hết lượt` | Bình thường, mai chạy lại đúng lệnh cũ |
| `Không model nào trả lời được` | Chạy `.\chay.bat kiemtra`, dán dòng `MODELS=...` nó in ra vào `.env` |
| `JSON không hợp lệ sau 4 lần` | Model trả sai định dạng/bị cắt. Xem `output/_loi_llm/`, chạy `kiemtra`, bỏ model lỗi khỏi `MODELS` |
| `'chay.bat' is not recognized` (PowerShell) | Gõ `.\chay.bat ...` |
| Chữ tiếng Việt lỗi trong Excel | Mở CSV bằng Excel → Data → From Text/CSV → chọn UTF-8 |
| Mục lục trống | Chuột phải vào mục lục → Update Field |
