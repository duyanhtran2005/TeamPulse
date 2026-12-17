# AGENTS.md – Bàn giao đồ án Tư duy thiết kế (TDTK) cho agent tiếp theo

> Cập nhật lần cuối: **07/11/2026 (giờ VN)**.
> File này là "bộ nhớ" của dự án. Đọc hết trước khi làm gì. Cập nhật mục **6. Trạng thái** mỗi khi xong một việc.

---

## 0. Đọc nhanh trong 60 giây
- **Người dùng:** sinh viên năm 4, Đại học Công nghệ Thông tin (UIT – ĐHQG HCM). Viết tiếng Việt, ngắn gọn, muốn **làm nhanh nhưng hay**. Dùng **Windows + PowerShell**, thư mục ở ổ `Z:`.
- **Đồ án:** môn Tư duy thiết kế (IE310), giảng viên **ThS. Huỳnh Văn Tín**. Người dùng làm như một **dự án luyện tập cá nhân**.
- **Hai phiên bản song song:** `ver1_simulator/` mô phỏng toàn bộ nghiên cứu bằng LLM/OpenRouter; `ver2_realhuman/` dành cho team thu Google Forms, phỏng vấn và usability test với sinh viên thật. **Không trộn dữ liệu hai phiên bản.**
- **Concept ĐÃ ĐƯỢC NGƯỜI DÙNG DUYỆT (12/10):** **TeamPulse** – tự ghi nhận bằng chứng đóng góp trong đồ án nhóm từ lịch sử Drive/GitHub. Chi tiết nằm trong `concept.md` của từng phiên bản. **Không đổi concept nếu người dùng không yêu cầu.**
- **Quy tắc tiến độ mới (13/10):** activity chỉ là bằng chứng có hoạt động; nhiệm vụ chỉ tính hoàn thành sau bước gửi duyệt và xác nhận. Nguồn chuẩn duy nhất là `TEAM_PULSE_DAC_TA_HOAT_DONG.md` ở thư mục gốc.

---

## 1. Đề bài (tóm tắt từ `Z:\Nam4\TuDuyThietKe\Yêu cầu đồ án.pdf`)
- **Mục tiêu:** sản phẩm hoặc dịch vụ CNTT giải quyết một vấn đề thực tế. Phải cân bằng 3 yếu tố của TDTK: lấy người dùng làm trung tâm, khả thi về công nghệ, bền vững về kinh doanh.
- **Bắt buộc đủ 5 bước:** Thấu cảm, Xác định vấn đề, Lên ý tưởng, Tạo nguyên mẫu, Thử nghiệm.
  - **Thấu cảm:** phỏng vấn **ít nhất 10 người** và viết báo cáo phỏng vấn.
  - **Nguyên mẫu:** không cần code, nhưng phải dùng **công cụ tạo nguyên mẫu** (Figma, Penpot, Canva…).
  - **Thử nghiệm:** thu ý kiến đánh giá của **ít nhất 10 người**.
- **Nộp:** báo cáo **15–20 trang** (có hình, phân tích dữ liệu người dùng, kết quả test) và **thuyết trình 10 phút**. Thời hạn là tuần cuối của môn học; ngày cụ thể chưa biết.
- **Chấm điểm:**

  | Tiêu chí | Tỉ trọng |
  |---|---|
  | Hiểu và áp dụng quy trình | 25% |
  | Sáng tạo và khả thi | 25% |
  | **Prototype và kết quả test** | **30%** |
  | Báo cáo và thuyết trình | 20% |

  Theo Chương 0, đồ án chiếm 70% tổng điểm môn: trình bày 30%, báo cáo 20%, chất lượng prototype 50%.
- **Slide môn học** nằm trong `Z:\Nam4\TuDuyThietKe\`:
  - **Chương 0, Chương 1:** giới thiệu môn và quy trình d.school.
  - **Buổi 2 – Thấu cảm:** POEMS, phỏng vấn sâu 6 phần, 6 câu hỏi WH, SAM/SPICE, Persona, Empathy Map, Journey Map.
  - **Buổi 3 – Xác định vấn đề:** Affinity, Observation → Finding → Insight, Pain point/Need, POV = User + Need + Insight, 5 phép kiểm tra POV, HMW.
  - **Buổi 4 – Lên ý tưởng:** brainstorm, đảo ngược vấn đề, phân biệt yêu cầu và ý tưởng, SCAMPER, Storyboard, Mind map, Analogous inspiration, dot voting, ma trận chọn ý tưởng.
  - **Buổi 5 – Nguyên mẫu:** fidelity, paper/mockup/storyboard/role-play/service prototype, Feedback Capture Grid, test theo cặp.
  - **Buổi 6 – Thử nghiệm:** chưa có slide.
- **Tránh:** thầy dùng ví dụ "app đặt cơm căng-tin" và "quản lý tài liệu học tập" trong slide, nên đừng lấy làm đề tài.

---

## 2. Bản đồ thư mục

```
Z:\Nam4\TuDuyThietKe\
├── *.pdf                         ← slide môn học + Yêu cầu đồ án.pdf
└── DoAn_TDTK\
    ├── AGENTS.md                 ← FILE NÀY
    ├── CLAUDE.md, GEMINI.md      ← trỏ về AGENTS.md
    ├── README.md                 ← phân biệt hai phiên bản
    ├── ver1_simulator\           ← workflow LLM/OpenRouter, giữ nguyên .env và output
    │   ├── HUONG_DAN.md, KE_HOACH.md
    │   ├── chay.bat              ← chạy trên Windows (tự tạo .venv + cài thư viện lần đầu)
    │   ├── run.py                ← CLI chính
    │   ├── .env                  ← OPENROUTER_API_KEY + MODELS  (BÍ MẬT – không in ra, không sửa key)
    │   ├── config.yaml           ← đề tài, quota, số lượng, thông tin bìa (sinh_vien: còn để trống)
    │   ├── form.yaml             ← 13 câu khảo sát
    │   ├── interview_guide.yaml  ← kịch bản phỏng vấn 6 phần
    │   ├── test_plan.yaml        ← 5 màn hình M1–M5, 3 nhiệm vụ NV1–NV3, mô tả V1/V2 (khớp concept mới)
    │   ├── concept.md            ← CONCEPT ĐÃ DUYỆT
    │   ├── prototype\index.html  ← prototype bấm được (?v=1 wireframe, ?v=2 mockup, ?xem=tat_ca, ?man=M3)
    │   ├── prototype\anh\        ← ảnh chụp V1/V2 (v1_tong_quan.png, v2_M1..M5.png…) – báo cáo tự chèn
    │   ├── sim\*.py              ← mã nguồn (xem mục 4)
    │   ├── data\thuc_te\         ← (tuỳ chọn) dữ liệu người thật để so sánh
    │   └── output\               ← kết quả mô phỏng (xem mục 5)
    └── ver2_realhuman\           ← workspace cho team nghiên cứu sinh viên thật
        ├── README.md, TEAM_PULSE.md
        ├── concept.md, form.yaml, interview_guide.yaml, test_plan.yaml
        ├── bieu_mau\             ← Google Apps Script + mẫu đồng thuận/biên bản
        ├── nghien_cuu\           ← khảo sát, phỏng vấn, phân tích, usability test
        ├── prototype\            ← bản HTML/ảnh V1 và V2
        └── bao_cao\              ← báo cáo, slide, bản nộp
```

---

## 3. Cách chạy bản mô phỏng (PowerShell, đứng trong `ver1_simulator`)

PowerShell bắt buộc có `.\` phía trước, ví dụ `.\chay.bat all`. CMD thì gõ `chay.bat all`.

| Lệnh | Việc | Lượt LLM |
|---|---|---|
| `.\chay.bat models` | Liệt kê model free đang có (★ = đang dùng) | 0 |
| `.\chay.bat kiemtra` | Thử từng model trong `MODELS`, in sẵn dòng `MODELS=` gồm các model chạy được | 1 lượt/model |
| `.\chay.bat all` | personas → survey → interview → analyze → ideate → test v1 → test v2 → report | khoảng 75 (lần đầu) |
| `.\chay.bat personas` / `survey` / `interview` | Bước 1: Thấu cảm | 10 / 30 / 10 |
| `.\chay.bat analyze` | Bước 2: thống kê, biểu đồ, Affinity, POV, HMW, Empathy, Persona, Journey | 2 |
| `.\chay.bat ideate` | Bước 3: 30 ý tưởng, SCAMPER, ma trận, giải pháp (bám `concept.md`), storyboard | 2 |
| `.\chay.bat test --vong 1` / `--vong 2` | Bước 5: usability test, SUS, Feedback Grid, tổng hợp vấn đề | 11 mỗi vòng |
| `.\chay.bat report` | Báo cáo Word + dàn ý slide | 1 |
| `.\chay.bat concept` | (tuỳ chọn) mô phỏng người dùng góp ý `concept.md` | 10 |
| `.\chay.bat gform` | Sinh Google Apps Script tạo form khảo sát và form test | 0 |
| `.\chay.bat analyze --thuc-te` / `compare` | Phân tích dữ liệu thật / so sánh mô phỏng với thật | 2 / 0 |

**Tuỳ chọn:**
- `--mock`: không gọi API, ghi ra `output_mock/`. **Luôn dùng để test khi sửa code.**
- `--n 5`: chạy ít để thử.
- `--lam-lai`: chạy lại một bước LLM dù đã có kết quả.

**Chạy tiếp được:** mỗi bản ghi lưu ngay vào `output/_du_lieu_tho/*.jsonl`, nên chạy lại là **làm tiếp**. Hết quota thì công cụ dừng êm (exit 2); hôm sau chạy lại đúng lệnh cũ.

**Quota OpenRouter free:** khoảng 20 lượt/phút và **50 lượt/ngày**. Nạp từ 10 USD credit thì lên 1.000 lượt/ngày; khi đó đặt `gioi_han_ngay: 1000` trong `config.yaml`. Code tự đếm trong `output/.usage.json` theo ngày (giờ máy).

---

## 4. Kiến trúc code (`ver1_simulator/sim/`)

| File | Vai trò |
|---|---|
| `llm.py` | Client OpenRouter (chi tiết ngay dưới bảng) |
| `util.py` | Đọc/ghi YAML, JSONL, CSV (utf-8-sig), `match_option` (khớp lựa chọn bỏ dấu), `md_table`, **`require(**spec)`** (validator), **`has_keys(path, …)`** (file kết quả hỏng thì tự chạy lại) |
| `paths.py` | Mọi đường dẫn output (lớp `Paths`) |
| `personas.py` | Code bốc đặc điểm theo `persona_phan_bo` (seed 42), tên tiếng Việt tự sinh; LLM viết chi tiết, 3 người/lượt; `roleplay_system()` là prompt nhập vai dùng chung |
| `survey.py` | Mỗi persona điền form → `clean_answers` kiểm tra → CSV giống file Google Form xuất ra |
| `interview.py` | 1 lượt mỗi người, ra cả cuộc hội thoại PV/SV theo kịch bản → `phong_van/SVxxx.md` |
| `analyze.py` | Thống kê + biểu đồ PNG; 2 lượt LLM (A: affinity, insight, POV, HMW; B: empathy map, persona, journey, POEMS, stakeholder, tóm tắt phỏng vấn); vẽ `empathy_map.png`, `journey_map.png` |
| `ideate.py` | 2 lượt LLM (A: brainstorm, SCAMPER, yêu cầu vs ý tưởng, đánh giá; B: giải pháp **bám `concept.md`**, bảng thông tin, storyboard); vẽ ma trận và storyboard |
| `usability.py` | Test V1/V2 theo `test_plan.yaml`: kết quả từng nhiệm vụ, thời gian, SUS 10 câu, Feedback Grid; tổng hợp vấn đề chính; biểu đồ và so sánh V1 → V2 |
| `report.py` | python-docx: bìa, mục lục (field TOC), 8 chương, phụ lục, đánh số hình/bảng, Times New Roman 13; thêm 1 lượt LLM viết mở đầu, kết luận và lời thuyết trình; `build_slides()` ra dàn ý 12 slide |
| `concept.py`, `gform.py`, `compare.py` | Tuỳ chọn (xem mục 3) |

**Chi tiết `llm.py`:**
- **Danh sách model:** lấy từ biến `MODELS` trong `.env`. Không có thì tự tìm model `:free`.
- **Xoay vòng:** dùng các model theo vòng, đếm quota, chờ khi bị 429, tự dừng (`HetQuota`) khi hết quota ngày.
- **Tham số gửi kèm:** `response_format: json_object` và `reasoning: {effort: low, exclude: true}`. Model nào báo lỗi 400 với hai tham số này thì tự gửi lại không kèm chúng.
- **Model hỏng:** model trả 404/400 sẽ bị nhớ là hỏng trong ngày (`.dead_models.json`). Model trả sai định dạng 2 lần thì bị tạm bỏ cho hết lần chạy đó.
- **Bóc JSON:** `json_candidates()` lấy mọi JSON hoàn chỉnh trong câu trả lời, kể cả bản nháp lẫn trong đoạn "thinking". Có sửa JSON bị cắt và chấp nhận xuống dòng thô (`strict=False`).
- **Kiểm tra kết quả:** `ask_json(validate=…)` thử từng ứng viên với validator. Thất bại thì đổi model, và nếu bị cắt (`finish=length`) thì tăng `max_tokens` lên 1,7 lần. Câu trả lời hỏng được lưu vào `output/_loi_llm/`.

**Quy ước:**
- Mọi bước LLM tổng hợp **phải có `validate=require(...)`**. Thiếu bước này là lỗi ngày 12/10 sẽ lặp lại.
- Prompt viết tiếng Việt và luôn yêu cầu "chỉ trả JSON".

---

## 5. Output (`ver1_simulator/output/`)

| Thư mục / file | Nội dung |
|---|---|
| `_du_lieu_tho/` | `personas.jsonl`, `khao_sat.jsonl`, `phong_van.jsonl`, `test_v1/2.jsonl`, `van_ban_bao_cao.json`. **ĐỪNG XOÁ**, tạo lại tốn quota |
| `_loi_llm/` | Câu trả lời LLM bị hỏng, để chẩn đoán |
| `1_thau_cam/` | `khao_sat.csv`, `bieu_do/q1..q11.png`, `ket_qua_khao_sat.md`, `phong_van/*.md`, `bao_cao_phong_van.md`, `danh_sach_nguoi_tham_gia.csv` |
| `2_xac_dinh_van_de/` | `xac_dinh.json` (nguồn dữ liệu cho báo cáo), `xac_dinh_van_de.md`, `empathy_map.png`, `journey_map.png` |
| `3_len_y_tuong/` | `y_tuong.json`, `len_y_tuong.md`, `ma_tran_y_tuong.png`, `storyboard.png` |
| `4_nguyen_mau/` | Góp ý concept (nếu chạy bước concept) |
| `5_thu_nghiem/` | `ket_qua_test_v1/2.(md|csv)`, `tong_hop_test_v1/2.json`, `bieu_do_test_v*.png`, `so_sanh_v1_v2.png` |
| `BaoCao_TuDuyThietKe.docx` | Báo cáo Word khoảng 22 trang |
| `DanY_Slide_10phut.md` | 12 slide, kèm hình cần dùng và lời nói |

**Sửa tay:** nếu người dùng muốn sửa POV, HMW hay giải pháp, sửa trong `xac_dinh.json` hoặc `y_tuong.json`, rồi chạy `.\chay.bat report`. Bước report không gọi lại LLM cho các phần này.

---

## 6. TRẠNG THÁI (cập nhật 17/12/2026)

**Tinh gọn dự án chuẩn bị push Git ngày 17/12:** Đã xóa toàn bộ thư mục rác/môi trường ảo/bản đối chứng cũ (`ver1_simulator/.venv`, `.venv_runtime`, `output_mock`, `backup`, `.tmp_doc_review`, `test_lab`, `outputs`, `demo/`, `TeamPulse_UI_khanh/`, `**/__pycache__`), đổi tên `Phieu_ChuanBiThuNghiem_TeamPulse.docx`, và tạo `.gitignore` gốc chặn tuyệt đối `**/.env`, `.venv*`, `node_modules/`, `demo_merged/data/`, `*.sqlite3`. Hoàn thiện `demo_merged/`: tích hợp AI đa model Blue LLM (`gemini-decision-1` lọc phạm vi, `gemini-4-hydrogen` cho file lẻ, `gemini-4-neon` cho cả folder) + lớp backup cuối OpenRouter 3 model, thêm ô ghi chú ngữ cảnh AI, bỏ hoàn toàn trọng số, thêm 2 biểu đồ thống kê vào Bảng đóng góp PDF, và thêm chức năng Xóa nhóm (dialog xác nhận) cho trưởng nhóm.

**Gộp UI Khánh + Backend demo thành `demo_merged/` ngày 14/12:** Giữ nguyên `demo/` và `TeamPulse_UI_khanh/` để đối chứng; tạo thư mục mới `demo_merged/` chạy mặc định ở cổng `8767` với SQLite riêng (`demo_merged/data/teampulse_merged.sqlite3`). Nâng cấp `server.py` lên 7 trạng thái công việc (`todo`, `in_progress`, `in_review`, `changes_requested`, `blocked`, `confirmed`, `cancelled`), thêm cột `reviewer` riêng cho từng việc, cho phép đăng nhập bằng cả `username` và `email`, bổ sung `/api/profile` (đổi ảnh đại diện/mật khẩu), `/api/team-settings`, `/api/tasks-batch`. Giao diện dùng hệ thiết kế Navy/Teal của Khánh (sidebar, 4 KPI theo trọng số, tìm kiếm/lọc, bảng Kanban 4 cột, modal chi tiết) nối đầy đủ API thật, Bảng đóng góp chốt phiên bản/ẩn danh phản đối/In PDF, bàn giao checkpoint và AI OpenRouter thật. Đã kiểm thử end-to-end trên trình duyệt (đăng ký, tạo nhóm mẫu, Kanban, luồng 7 trạng thái, trọng số 30%, bảng đóng góp, đăng xuất và đăng nhập lại bằng email) với 0 lỗi HTTP/JS.

**Kiểm thử folder demo thật:** Trên localhost dùng SQLite tạm, bộ lọc loại .env, .gitignore, cache Python, SQLite và file .bat; nhận nhầm README.md, app.js và server.py là có bí mật (không thấy key cấu hình trong ba file). DeepSeek 1017 phân loại bốn file còn lại ngoài phạm vi, trả 422 và 0 việc. Đối chứng chỉ bỏ phần cấu hình SMTP và ví dụ test khỏi bản README tạm: DeepSeek nhận README, GPT-6 Luna tạo 8 việc sau khi hai model đầu không cho kết quả hợp lệ. Trích nguồn khớp; danh sách mô tả lại chức năng hiện có. Chỉ thử nghiệm, không sửa code demo.

**Folder project trong demo:** Trình duyệt lọc file rác, backend kiểm tra lại đường dẫn và nội dung để loại file nghi chứa key/bí mật. Giới hạn 160 file nhận, vùng văn bản phân loại tối đa 24 file/96 KiB. Đã test localhost thật bằng DeepSeek 1017 với folder mẫu 75 file: bỏ 50 file rác, hai file tên nhạy cảm và một file chứa key giả, phân loại 22 file, dùng 3 file phù hợp để tạo bảy việc có trích dẫn khớp. Test thêm thứ tự ưu tiên, giới hạn và bí mật nằm sau điểm cắt. Dùng SQLite tạm.

**Đã xác nhận DeepSeek thật trên localhost:** Backend đọc demo/.env, gửi folder mẫu hai file qua API OpenRouter, trả HTTP 200 với model deepseek/deepseek-v4.1-flash-1017 và sáu việc. Tất cả trích dẫn khớp nội dung file mẫu. Dùng SQLite tạm và không in API key.

**Test OpenRouter trên localhost:** Chạy backend với SQLite tạm và gửi folder mẫu gồm hai file. API trả HTTP 503 vì không thấy demo/.env hoặc key trong môi trường backend. Chưa gọi DeepSeek và không đọc hay dùng key của ver1_simulator.

**Model OpenRouter cho demo:** Backend mặc định thử DeepSeek V4.1 Flash 1017, GLM 5.3 Flash, rồi GPT-6 Luna. Có thể cấu hình qua OPENROUTER_MODEL và OPENROUTER_FALLBACK_MODELS. Bỏ temperature cho Luna, giữ schema nghiêm ngặt và dừng khi guardrail từ chối hoặc lỗi tài khoản. Đã kiểm thử luồng dự phòng với OpenRouter giả lập, chưa gọi bằng key thật.

**Bổ sung các luồng đã chốt vào demo:** Tự động làm trưởng nhóm khi tạo, trưởng nhóm tự nhận việc, phản hồi hai chiều theo quyền, phụ thuộc một việc với kiểm tra vòng lặp, thông báo mở lượt, rời/mời ra có checkpoint và chuyển quyền trước khi trưởng nhóm rời. Việc trưởng nhóm tự nhận hiện Đã nộp, không tự tính hoàn thành. Đã thử ba phiên Chrome, API phân quyền và nâng cấp bản sao SQLite thực.

**Chuyển sang thông báo trong app:** Luồng demo tạm hoãn email. Có thông báo riêng cho giao việc, nhắc thủ công, gửi duyệt, trả lại và xác nhận, lưu trạng thái đã đọc. Đã test Chrome với hai vai trò và tài khoản ngoài nhóm, gồm phân quyền, giới hạn nhắc và dữ liệu qua lần tải lại. Sẵn sàng test localhost không cần SMTP.

**Chốt guardrail AI và hướng dẫn SMTP ngày 08/12:** Chặn mẫu prompt injection và bí mật phổ biến trước API, phân loại phạm vi từng file rồi mới tạo việc, đối chiếu trích dẫn với nguồn và hiển thị trong preview. Đã thử với Chrome và OpenRouter giả lập, gồm chọn folder, từ chối nội dung sai phạm vi và trích dẫn bịa. demo/README.md có hướng dẫn SMTP Brevo/Gmail và test localhost. Chưa gọi dịch vụ thật vì chưa cấu hình .env.

**Demo TeamPulse ngày 08/12:** Thêm file đính kèm có phiên bản cho bằng chứng và phản hồi, kiểm tra thành viên khi tải và owner khi sửa. Thêm gợi ý chia việc từ file/folder qua OpenRouter với prompt riêng, giới hạn đầu vào và kiểm định JSON. Thêm email đăng ký/xác minh và nhắc việc SMTP chỉ dành cho trưởng nhóm. Có .env.example, vẫn chạy localhost. Đã kiểm thử Chrome, quyền truy cập và nâng cấp bản sao SQLite. OpenRouter và SMTP được giả lập lúc kiểm thử, chưa gửi email qua nhà cung cấp vì chưa có cấu hình demo/.env.

**Mở rộng luồng trong demo:** Thêm Việc của tôi, chi tiết nhiệm vụ, hạn, trọng số, link thủ công, bằng chứng và lịch sử gửi duyệt. Bảng đóng góp có bản chốt theo phiên bản, xác nhận của từng tài khoản, phản hồi không đồng thuận và in PDF sau đủ xác nhận. Đã chạy kiểm thử hai phiên Chrome và kiểm tra nâng cấp SQLite trên bản sao dữ liệu hiện có.

**Nút nhập mẫu trong demo:** Thêm nút Điền mẫu trên màn tạo nhóm để điền tên nhóm và tám việc mẫu lấy từ prototype vào các ô trống.

**Tài khoản demo ngày 29/11:** Đã tạo và thử đăng nhập tài khoản Duy (`duy`) và Khánh (`khanh`) trong SQLite mặc định. Thông tin đăng nhập được gửi trong chat.

**Demo backend ngày 29/11:** Tạo thư mục `demo/` với giao diện HTML, máy chủ Python và SQLite. Có đăng ký/đăng nhập TeamPulse, tạo nhóm và chọn vai trò, link mời tự vào vai trò thành viên nếu đã có trưởng nhóm, cập nhật danh sách, giao việc và duyệt việc. Chạy bằng `demo/chay-demo.bat`, mặc định dùng cổng 8765 trên cùng máy. Đã kiểm thử qua Chrome ở hai phiên độc lập, gồm phân quyền duyệt và nhận vai trò khi chưa có trưởng nhóm. Google/GitHub OAuth nằm ngoài demo hiện tại.

**Rà lại gói BAN GIAO ngày 26/11:** README đã rút còn 79 dòng, nội dung đầy đủ chuyển sang PROJECT.md. Kiểm tra 40 file, link Markdown, 30 ảnh, ba CSV và cú pháp JavaScript. Bảng test khớp CSV bàn giao nhưng nhãn kết quả và sáu thời gian V2 khác bản nguồn, chưa thấy ghi phương pháp điều chỉnh. Cần ghi nguồn mô phỏng, phạm vi chấm V1 và đối chiếu lại một số lời dẫn trong Empathy Map. Không sửa file trong gói bàn giao.

**Làm rõ trình tự bàn giao ngày 26/11:** Mục Trình tự bàn giao trên Google Sheet phân công có bảng A13:D17 gồm ngày, người bàn giao, sản phẩm gửi Duy, định dạng/cách gửi. Ghi cụ thể .md/Google Docs, báo cáo .docx/.pdf, link prototype và thư mục ảnh .png, video .mp4 60–90 giây, slide .pptx/link chỉnh sửa được. Người làm tải file vào thư mục chung và ghi link ở tab Viec con lai. Đã đọc lại và kiểm tra trực quan các mốc 27/11–01/12, đồng bộ file Excel trong BÀN GIAO.

**Chốt ngày hạn và màu thành viên 25/11:** Google Sheet phân công lấy ngày 0 = 27/11/2026, lần lượt ngày 1–4 = 28/11, 29/11, 30/11, 01/12. Đổi hạn theo từng mã việc, sắp tên tăng dần ở cả hai tab. Tạo định dạng có điều kiện cho sáu tên, mỗi người một màu nhất quán trên hai bảng. Kiểm tra trực quan ngày và màu, đồng bộ Excel trong BÀN GIAO. Bảng việc cố định ba hàng đầu.

**Rút gọn sheet theo mẫu T012 ngày 25/11:** Đã tham khảo `E:/PROJECT/VinUni/BuildPhase/Task/T012.xlsx` và chỉnh trực tiếp Google Sheet `13Ba1z7RQi96-8dg_c7RE2hqeAdUCnSFWMRDG6fxxFGs`. Tab Phan cong còn bảng 4 cột cho 6 người, trình tự và tài nguyên. Tab Viec con lai còn 8 cột và đủ 12 mã BG01–BG12, có bộ lọc A3:H15. Ghi Duy là trưởng nhóm và chủ phần đã làm, Trang thuyết trình chính. Dùng hạn tương đối Ngày 0–4 để xử lý cột ngày đang lỗi #REF do thay đổi bố cục trực tuyến. Đã kiểm tra trực quan và xuất đồng bộ bản Excel trong BÀN GIAO, có bảo lưu bản cũ ở backup/2026-11-25_phan_cong_truoc_rut_gon.

**Đổi người thuyết trình ngày 25/11:** Theo người dùng, Trang thuyết trình chính. Đã cập nhật file phân công Excel ở cả hai tab, chuyển BG11 cho Trang. Tiên phụ trách slide và hỗ trợ lời nói, buổi tập. Sheet ghi Trang nói 10 phút, cả nhóm hỗ trợ hỏi đáp. Đã kiểm tra lại công thức số việc và bố cục sau chỉnh sửa.

**Đề xuất phân công phần còn lại ngày 25/11:** Tạo `ver1_simulator/BÀN GIAO/PHAN_CONG_TEAM_PULSE_6_NGUOI.xlsx`, gồm hai tab tổng quan 6 thành viên và 12 đầu việc còn lại. Ghi nhận phần đã làm đến hiện tại do người dùng phụ trách theo xác nhận của người dùng. Khánh rà số liệu/nguồn, Trang ghép Word/PDF, Khoa chốt link prototype/ảnh, Dũng kiểm tra luồng/demo/phản biện, Tiên làm slide/tập nói, người dùng duyệt và chốt bản nộp. Đây là lịch đề xuất 4 ngày sau duyệt, chưa triển khai công việc phân công. Có đầu vào, đầu ra, phụ thuộc và điều kiện nghiệm thu. Đã thử công thức ngày hạn và số việc duyệt, render kiểm tra hai tab, xuất Excel thành công.

**Bàn giao ver1 ngày 15/11:** Tạo `ver1_simulator/BÀN GIAO/` cho thành viên viết báo cáo. Có mục lục, nội dung theo 5 bước, bản biên tập 13 câu khảo sát và hỏi đáp theo 10 mã, checklist, bảng kết quả, biểu đồ, V1/V2, 12 ảnh, cấu hình và mã nguồn. Bản concept trong gói sửa Q11 từ 1/6 thành 9/30 (30%) và có bản sao của đặc tả hiện lưu ở `TEAM_PULSE.md` tại gốc. Kiểm tra lại 10 câu trích, số liệu khảo sát chính và tính SUS từ JSONL (31,25 và 56,75). Chạy Chrome tự động thành công với NV1–NV3 theo phạm vi mỗi nguyên mẫu. Các file dữ liệu gốc giữ nguyên. Gói ghi rõ phương pháp mô phỏng để thành viên dùng đúng nguồn.

**Rà soát ver1 ngày 11/11:** Đã tạo bản bảo lưu trước chỉnh sửa ở `ver1_simulator/backup/2026-11-11_truoc_ra_soat/` (45 file). Đã đối chiếu đủ 10 câu trích trong `bao_cao_phong_van.md`: 6 câu ban đầu không khớp, nay 10/10 khớp biên bản hiển thị. Đã sửa lỗi lẫn ngoại ngữ rõ nhất trong 10 biên bản và rút gọn các lượt trả lời dài của SV025; `output/_du_lieu_tho/` giữ nguyên. Trong 15 dẫn chứng của 5 cụm chủ đề, 5 dẫn chứng ban đầu sai nguồn/không khớp, đã sửa và kiểm tra lại. Đã bổ sung tiêu chí NV1–NV3 riêng cho V1/V2 trong `test_plan.yaml`; V1 không hỗ trợ trọn NV1/NV2 theo kịch bản chung. Hai file kết quả test Markdown đã ghi rõ 100% là nhãn gốc chưa kiểm chứng và có 6 thời gian 5–6 giây của SV009/SV018 ở V2. Checklist và tài nguyên bàn giao đã cập nhật. Kiểm thử Chromium tự động không khởi động; công cụ trình duyệt chặn URL `file:` theo chính sách. Thao tác UI vẫn chưa xác nhận, người dùng cần bấm thử cục bộ. Ver1 tiếp tục phải ghi đúng là dữ liệu mô phỏng, không dùng như nghiên cứu người thật.

**Bổ sung bàn giao ver1 ngày 15/11:** `02_KHAO_SAT_PHONG_VAN.md` có bản diễn ý Q12–Q13 cho đủ 30 mã khảo sát, dẫn về CSV để đối chiếu. Mục lục và checklist đã cập nhật.

**Đối chiếu nội dung bàn giao ngày 15/11:** Bổ sung bảng nối năm nhận định thiết kế với câu khảo sát hoặc mã biên bản và quyết định thiết kế tương ứng trong `BÀN GIAO/01_NOI_DUNG_CHINH.md`. Biên tập lại câu về quyền truy cập và giám sát trong bản Markdown phân tích đi kèm.

**Biên tập tổng hợp phỏng vấn ngày 15/11:** Viết lại phần tóm tắt của 10 mã trong bản bàn giao để mô tả tình huống cụ thể và bỏ cách gán nhãn nhân vật. Đã kiểm tra 10 trích dẫn giữ nguyên và đều có trong biên bản tương ứng.

**Bản tổng hợp để chỉnh nội dung ngày 15/11:** Tạo `ver1_simulator/BÀN GIAO/TONG_HOP_TEAM_PULSE.md` với mục lục 13 phần, đủ 30 phiếu × 13 câu, toàn văn 10 biên bản, phần biên tập, thống kê, phân tích, ý tưởng, nguyên mẫu, thử nghiệm và checklist. Đã kiểm tra số lượng mục, đối chiếu nội dung biên bản và kiểm tra liên kết nội bộ. Đã thêm đường dẫn từ mục lục bàn giao.

**Rà lại giọng phỏng vấn ngày 15/11:** Viết lại 10 biên bản trong `BÀN GIAO/output/1_thau_cam/phong_van/` thành 79 lượt hỏi đáp rút gọn, ưu tiên tiếng Việt tự nhiên và giữ thuật ngữ cần thiết. Đồng bộ 10 đoạn minh họa, ví dụ câu mở Q12–Q13, bảng chủ đề phân tích, mục lục, checklist và bản Markdown tổng hợp. Biên bản trước biên tập, CSV và JSONL vẫn nằm ở nguồn ver1 để đối chiếu. Các đoạn đã sửa được ghi là bản biên tập.

### Lịch sử kiểm tra đến 07/11/2026

**Kiểm kê 07/11/2026:** Xem `ver1_simulator/KE_HOACH_RUSH_07_11_2026.md` để có đường găng mới nhất. `demo_khaosat.csv` có 10 phản hồi thật, 15 cột, 9/10 chọn mức hữu ích 4–5; câu mở chỉ 1/10 có nội dung. Tất cả 13 tiêu đề của `form.yaml` đều không khớp CSV, nên `analyze --thuc-te`/`compare` hiện cho thống kê `n=0` nếu dùng file này trực tiếp. JSONL mô phỏng vẫn đủ 30 persona, 30 khảo sát, 10 phỏng vấn, 10 test V1 và 10 test V2. Output thật chưa có Word/dàn ý slide; chỉ `output_mock` có. `.env` hiện có tên biến GroqCloud nhưng chưa gọi API để kiểm tra, không đọc giá trị key. Chưa có Figma, slide, PDF hoặc video bản nộp trong ver1. Kế hoạch rush đã ghi; chưa sửa code, chưa di chuyển CSV, chưa gọi LLM.

**Làm rõ phạm vi ver1 từ người dùng (07/11/2026):** Toàn bộ khảo sát, phỏng vấn và test của ver1 phải được sinh bằng code/LLM; một người vận hành. `demo_khaosat.csv` chỉ là mẫu từ ver2, không dùng để bù vào số lượng mô phỏng hoặc làm đường găng. Đã viết lại `KE_HOACH_RUSH_07_11_2026.md` theo phạm vi này. Ưu tiên tiếp theo: sửa báo cáo đang diễn đạt như phỏng vấn/test người thật; kiểm định nội dung LLM và số liệu tự động; chạy report thật; hoàn thiện nguyên mẫu bằng công cụ thiết kế; tạo PDF/slide. Bản trình bày phải nhận diện đúng dữ liệu mô phỏng, dù nội dung lời thoại được làm sạch lỗi kỹ thuật.

**Tiến độ 07/11/2026 sau khi chạy Groq:** Đã sửa `sim/report.py` để ghi rõ phương pháp mô phỏng trong Word/slide và `sim/usability.py` để LLM chỉ sửa trường chữ khi kiểm định, giữ số đếm và chỉ số từ JSONL. Mock report pass. GroqCloud thực chạy thành công sau khi prompt tổng hợp cũ thất bại; V1/V2 đã đánh dấu `da_kiem_dinh_llm`, tạo `output/BaoCao_TuDuyThietKe.docx` và `output/DanY_Slide_10phut.md`. Word có 8 chương, 32 bảng, 14 hình, không `[mock]`/`[Chèn]`; ba placeholder bìa vẫn để người dùng tự điền. Đã xuất PDF A4 nhưng dài 37 trang, vượt 15–20; chưa có slide thật hoặc Figma. Xem `ver1_simulator/CHECKLIST_WORKFLOW_07_11_2026.md` để kiểm duyệt đạt/chưa đạt. Không đụng `demo_khaosat.csv` hoặc dữ liệu JSONL gốc.

**Đổi phạm vi bàn giao (07/11/2026):** Người dùng giao Word/PDF/slide cho team; ver1 tập trung các file Markdown nội dung và tài nguyên. Đã viết lại `ver1_simulator/CHECKLIST_WORKFLOW_07_11_2026.md`, thêm `ver1_simulator/TAI_NGUYEN_NOI_DUNG_VER1.md`. Kiểm tra 3 trích dẫn đầu trong tổng hợp phỏng vấn: SV007 khớp nguyên văn, SV001 và SV004 không khớp nên phải coi là diễn ý. JSONL test V1/V2 đều 10 bản ghi, mỗi bản ghi 3 nhiệm vụ và 10 câu SUS. Chưa kiểm thử tương tác prototype bằng trình duyệt. File DOCX/PDF cũ là bản nháp ngoài phạm vi hiện tại, không dùng làm điều kiện hoàn tất.

**Cập nhật 16/10/2026 – GroqCloud và tự động hóa báo cáo:**
- Đã thêm provider GroqCloud vào `sim/llm.py`, tự ưu tiên khi `.env` có `GROQ_API_KEY`; OpenRouter vẫn là fallback. Hai provider có bộ đếm usage/dead-model riêng.
- Model mặc định Groq: `openai/gpt-oss-120b` chính, `openai/gpt-oss-20b` dự phòng; không thêm dependency SDK, dùng API tương thích OpenAI hiện có.
- Bước `report` nay tự kiểm định/làm sạch nội dung hai vòng test bằng LLM trước khi ráp Word. Validator giữ nguyên số liệu gốc; báo cáo dùng Feedback Grid và trích dẫn tiếng Việt đã làm sạch.
- Đã `py_compile` pass và chạy mock toàn tuyến; test, tổng hợp, làm sạch, tạo Word và dàn ý slide đều hoàn tất.
- `chay.bat` đã được làm cho tự phục hồi: nếu `.venv` cũ hỏng, tự tạo/dùng `.venv_runtime` mà không xóa `.venv` cũ.
- `.env` hiện chưa có `GROQ_API_KEY`; không đọc/in/sửa key. Người dùng cần tự thêm key một lần rồi chạy `chay.bat kiemtra`.

**Kiểm kê ver1 ngày 15/10/2026:** Không có kết quả LLM mới sau ngày 12/10. JSONL đọc được đủ 30 personas, 30 khảo sát, 10 phỏng vấn; có 10 biên bản và 12 ảnh prototype. `xac_dinh.json` vẫn thiếu POV/HMW/personas/empathy/journey; tổng hợp phỏng vấn vẫn chỉ có khung. Chưa có output ideate, test V1/V2, Word hoặc dàn ý slide. `.usage.json` chỉ có ngày 10–12/10, không có lượt ghi nhận ngày 15/10; đây là bộ đếm cục bộ, không xác minh quota tài khoản OpenRouter. Đã kiểm kê và báo cáo, chưa gọi API hoặc chạy pipeline. Bước tiếp theo: chạy riêng `analyze`, kiểm tra nội dung rồi mới `ideate`, test V1/V2, report; giữ nguyên dữ liệu thấu cảm đã có.

| Bước | Trạng thái |
|---|---|
| Personas | ✅ 30/30. Lỗi nhỏ: SV005 trống `boi_canh`; SV003 và SV014 có nhắc "SV001" trong `noi_dau` (prompt đã sửa, dữ liệu cũ để nguyên) |
| Khảo sát | ✅ 30/30, chất lượng tốt |
| Phỏng vấn | ✅ 10/10 (SV001, 004, 007 … 028), mỗi bài 15–40 lượt |
| Xác định vấn đề | ✅ Đã hoàn thiện ngày 15/10: đủ 10/10 tóm tắt phỏng vấn, 5 chủ đề, 4 insights, 2 personas, 5 giai đoạn Journey, Empathy/POEMS/stakeholder, POV và 3 HMW. Đã làm sạch ký tự ngoại ngữ, chốt POV/HMW khớp concept và tạo lại Markdown/ảnh. Có thể chạy `ideate`. |
| Lên ý tưởng | ✅ Hoàn thiện ngày 15/10: 30 brainstorm, 7 SCAMPER, 8 phương án đánh giá, TeamPulse, ma trận và storyboard 6 khung; đã làm sạch ngoại ngữ và đồng bộ quy tắc activity → gửi duyệt → xác nhận |
| Test V1/V2, báo cáo | ✅ Test V1 và V2 đều đủ 10/10, cùng bộ mã SV003…SV030; mỗi bản ghi đủ 3 nhiệm vụ và 10 câu SUS. V1: SUS 31,25, muốn dùng 2,3/5; V2: SUS 56,75, muốn dùng 3,1/5. Báo cáo chưa chạy; cần làm sạch câu Anh–Việt/typo trong output test trước. |
| Concept | ✅ Đã duyệt, đã ghi `concept.md` |
| `test_plan.yaml`, prototype, ảnh chụp | ✅ Đã cập nhật theo concept mới, đã chạy thử không lỗi |
| Figma | ⏳ Người dùng chưa làm |
| Tách hai phiên bản | ✅ `ver1_simulator/` và `ver2_realhuman/`; dữ liệu và tài liệu không trộn nhau |
| Google Form/người thật | ⏳ `ver2_realhuman/nghien_cuu/` đã có cấu trúc và biểu mẫu nhưng chưa có dữ liệu người tham gia |
| `config.yaml` → `sinh_vien` | ⏳ Họ tên, MSSV, lớp còn để trống |
| Tài liệu tổng quan TeamPulse | ✅ `ver2_realhuman/TEAM_PULSE.md` |
| Đặc tả hoạt động/tiến độ/edge case | ✅ Đã hợp nhất thành nguồn chuẩn `TEAM_PULSE_DAC_TA_HOAT_DONG.md`: luồng đầy đủ, trạng thái, công thức tiến độ, backend, riêng tư, 6 nhóm edge case và bộ test |
| Prototype sau edge case | ✅ Đã cập nhật M1/M4, NV2, Google Form test và ảnh tổng quan: tiến độ chỉ tính việc đã xác nhận |
| Lộ trình ver1 cá nhân | ✅ `ver1_simulator/LO_TRINH_CA_NHAN_A_Z.md`: một mình người dùng chạy, đọc và duyệt pipeline mô phỏng theo từng bước |
| Lịch phân công ver2 nhóm 6 người | ✅ `ver2_realhuman/LICH_PHAN_CONG_NHOM_6_NGUOI.md`: TV1–TV6, 30 khảo sát, 10 phỏng vấn, usability test, báo cáo và bài nói 10 phút |

**Kiểm tra thực tế ngày 13/10/2026:**
- Bản mô phỏng có 10 file biên bản trong `ver1_simulator/output/1_thau_cam/phong_van/` và 10 dòng trong `ver1_simulator/output/_du_lieu_tho/phong_van.jsonl`.
- `ver1_simulator/output/1_thau_cam/bao_cao_phong_van.md` mới chỉ có khung bảng, chưa có tổng hợp nội dung.
- `ver2_realhuman/nghien_cuu/` chưa có CSV Google Forms hoặc biên bản phỏng vấn thật; dữ liệu chính thức từ người tham gia chưa được nhập.

**Kiểm tra sau lệnh `analyze` ngày 15/10/2026:**
- Lệnh hoàn tất, bộ đếm cục bộ báo 6/50 request; có các lần model rỗng/quá tải 429/503 nhưng client đã xoay model.
- `xac_dinh.json` hiện đủ cấu trúc chính: 3 HMW, 2 personas, 5 giai đoạn Journey, 4 insights và 10 hiểu biết.
- Chất lượng chưa đạt để chạy `ideate`: thiếu 3/10 tóm tắt phỏng vấn, đếm chủ đề không phù hợp với báo cáo phỏng vấn, một số từ Thái/Hàn/Trung đã có từ biên bản mô phỏng gốc và lan vào Empathy Map/ảnh.
- Đã sửa `sim/analyze.py`: corpus 40.000 ký tự được chia đều để giữ đủ 10 mã phỏng vấn, lọc các mảnh chữ Thái/Hàn/Trung/Cyrillic trước khi gửi, validator bắt đúng 3 HMW, 2 personas, 5–6 journey stages và đủ/chính xác 10 mã tóm tắt. Test cục bộ không gọi API đã pass. Cần người dùng chạy lại `.\chay.bat analyze --lam-lai` rồi kiểm tra đầu ra mới.
- `.venv/pyvenv.cfg` hiện trỏ tới `C:\Users\duyan\anaconda3\python.exe` không còn tồn tại trong môi trường agent; Python trên PATH chạy Analyze nhưng thiếu `python-docx` cho bước Report. Nếu batch lần tới báo lỗi Python, cần tạo lại `.venv` an toàn hoặc cài dependencies vào Python đang dùng; không tự xóa `.venv` khi chưa xác nhận môi trường terminal người dùng.

**Kiểm tra sau lệnh `ideate` ngày 15/10/2026:**
- Lần chạy dùng tổng bộ đếm 24/50 request và lưu được `y_tuong.json`, nhưng model trả storyboard có 6 object + một chuỗi `cam_xuc`, khiến `write_md()` lỗi `AttributeError`.
- Đã sửa validator `sim/ideate.py`: bắt đúng 30 brainstorm, 7 SCAMPER, 8 phương án đánh giá, storyboard đúng 6 object đủ trường, tên giải pháp TeamPulse và không có ký tự ngoại ngữ; renderer cũng bỏ qua phần tử không phải object để tránh crash.
- Đã cứu và biên tập output hiện có, bổ sung đủ 30 ý tưởng, làm sạch ngoại ngữ, sửa các yêu cầu/SCAMPER/ma trận để khớp concept không đọc Zalo, không xếp hạng, không tính tiến độ từ số commit; tạo lại Markdown, ma trận và storyboard mà không gọi API thêm.
- Trước bước test đã gia cố `sim/usability.py`: làm sạch mảnh ký tự ngoại ngữ trong phản hồi, validator tổng hợp bắt 3–5 vấn đề dạng object, đủ trường và `so_nguoi` trong phạm vi mẫu; renderer bỏ qua phần tử sai kiểu. PyCompile và test validator cục bộ đều pass, chưa gọi test V1/V2.

**Kiểm tra đầu ngày 16/10/2026:**
- Bộ đếm cục bộ `output/.usage.json` ghi ngày 15/10 đã dùng 50/50 và chưa có dòng ngày 16/10; theo cơ chế của chương trình, hạn mức hôm nay bắt đầu lại từ 0/50 (không phải xác minh quota phía tài khoản OpenRouter).
- `test_v1.jsonl` đã có 9/10 bản ghi hợp lệ; `ket_qua_test_v1.csv` đã được xuất tạm. Chưa có `tong_hop_test_v1.json`, chưa có dữ liệu V2, Word hoặc dàn ý slide.
- `MODELS` hiện chọn `nemotron-3-super`, `dots-3-note-preview`, `nemotron-3-nano-omni`; không còn Gemma. Việc tiếp theo là chạy `.\\chay.bat test --vong 1`.

**Kiểm tra sau test V1/V2 ngày 16/10/2026:**
- V1 và V2 đều đủ 10 người, 10 mã không trùng, không có JSONL hỏng, mỗi người đủ 3 nhiệm vụ và 10 câu SUS; bộ đếm cục bộ là 18/50.
- V1: SUS trung bình 31,25; muốn dùng 2,3/5; thời gian TB NV1/NV2/NV3 là 98,3/53,6/86,4 giây. V2: SUS 56,75; muốn dùng 3,1/5; thời gian 50,6/32,9/32,4 giây. Cả hai vòng đang tính tỉ lệ hoàn thành 100%.
- V2 cải thiện rõ nhưng SUS vẫn dưới mốc tham khảo 68; không được kết luận V2 đã có usability tốt, chỉ được kết luận tốt hơn V1.
- Chất lượng cần làm sạch trước report: tổng hợp còn `causing users...`, `leading to confusion`, `Qu trình`, `sửability`; phản hồi thô còn vài từ trộn như `quite`, `assez`, `abbastanza` và typo. Hai người V2 có thời gian 5–6 giây/nhiệm vụ, khiến thời gian trung bình V2 lạc quan hơn thực tế; nên ghi đây là giới hạn dữ liệu mô phỏng.
- Một số bản ghi V1 mô tả phải hỏi/được chỉ dẫn nhưng vẫn mang nhãn `Hoàn thành`; tỷ lệ 100% vì metric hiện cũng tính `Hoàn thành nhưng cần gợi ý` là thành công. Cần rà nhãn trước khi chốt báo cáo, không chạy lại API nếu có thể sửa dựa trên bằng chứng văn bản đã lưu.
- `dots-3-note-preview` tiếp tục không ổn định (JSON sai kiểu, `content_filter`, hết độ dài); Super và Nano hoàn thành dữ liệu. Chưa chạy report.

- **Quota cục bộ:** ngày 15/10 đã dùng 50/50; ngày 16/10 chưa ghi nhận lượt nào. Hoàn tất V1 còn khoảng 2 request; V2 khoảng 11; report khoảng 1, chưa tính retry.
- **MODELS hiện tại trong `.env`:** `nvidia/nemotron-3-super-120b-a12b:free, dots-studio/dots-3-note-preview:free, nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`

**Kinh nghiệm về model (10–12/10):**
- **`nemotron-3-ultra`:** tốt cho persona, khảo sát, phỏng vấn. Với việc tổng hợp dài thì hay viết "thinking" bằng tiếng Anh vào nội dung rồi hết chỗ.
- **`nemotron-3.5-lightning`:** lần nào cũng xuất "Here's a thinking process…" → **đừng dùng**.
- **`poolside/laguna`** (model viết code) và **`apodex-mini`** (model nhỏ): kém → đã bỏ.
- **`inkling`:** chưa trả lời được lần nào.
- **`gemma-4-31b`:** chưa kiểm chứng; chạy `kiemtra` trước.
- **`openrouter/free`:** có trong danh sách, có thể dùng làm phương án dự phòng.

---

## 7. VIỆC TIẾP THEO (theo thứ tự)

### `ver1_simulator`

1. Đứng trong `ver1_simulator/`, chạy `.\chay.bat kiemtra` (tuỳ chọn), rồi `.\chay.bat all`.
2. **Kiểm tra kết quả mô phỏng:**
   - `xac_dinh.json` có `pov`, `hmw` (3 câu), `personas` (2), `empathy_map`, `journey_map`.
   - `y_tuong.json` có `giai_phap.ten == "TeamPulse"` và các tính năng khớp `concept.md`: gắn file Drive/GitHub, không đọc tin nhắn, không xếp hạng, có bảng đóng góp cả nhóm xác nhận.
   - `tong_hop_test_v1/2.json`: SUS và tỉ lệ hoàn thành. Kết quả mong đợi là V2 tốt hơn V1. Nếu không, đọc `van_de_chinh` để giải thích trung thực.
   - Mở `BaoCao_TuDuyThietKe.docx`: tìm `[mock]` (không được có), tìm `[Chèn` (chỗ cần ảnh), đếm số trang (mục tiêu 15–20; chương 2 dài thì có thể bớt biểu đồ).
3. Điền `sinh_vien` trong `config.yaml` (hỏi người dùng), rồi chạy `.\chay.bat report`.

### `ver2_realhuman`

1. Dùng `bieu_mau/tao_google_form.gs` tạo Google Form khảo sát và usability test.
2. Thu tối thiểu 30 câu trả lời; lưu CSV gốc vào `nghien_cuu/01_khao_sat/`.
3. Phỏng vấn tối thiểu 10 sinh viên; lưu biên bản ẩn danh `PV01.md`… trong `nghien_cuu/02_phong_van/bien_ban/`.
4. Phân tích dữ liệu thật trước khi chốt Insight, POV và HMW.
5. Dựng Figma theo prototype, test V1/V2 với tối thiểu 10 sinh viên và lưu kết quả vào `nghien_cuu/04_usability_test/`.

### Dùng chung

- Đồng bộ thay đổi concept, test plan và prototype giữa hai phiên bản khi muốn so sánh cùng một giải pháp.
- Hoàn thiện slide 10 phút và video demo 60–90 giây.
- Chuẩn bị trả lời thầy theo `ver1_simulator/HUONG_DAN.md` mục 5, nhưng bản nộp của team phải dẫn chứng từ `ver2_realhuman/nghien_cuu/`.

---

## 8. Nguyên tắc khi làm việc với người dùng này
- Trả lời **tiếng Việt**, ngắn, đi thẳng vào việc; có checklist "bạn cần làm gì bây giờ / để ngày mai".
- `ver1_simulator` phải được nhận diện rõ là bản thí nghiệm mô phỏng bằng LLM; không trình bày dữ liệu đó như người tham gia thật.
- `ver2_realhuman` chỉ dùng Google Forms, phỏng vấn và usability test với sinh viên thật; không sao chép output mô phỏng sang.
- **Không in hay commit `OPENROUTER_API_KEY`.** Khi cần xem `.env`, chỉ đọc dòng `MODELS`.
- **Không xoá `ver1_simulator/output/_du_lieu_tho/`.** Không chạy lại personas, survey, interview nếu người dùng không yêu cầu, vì rất tốn quota.
- Sửa code thì: chạy thử `--mock` → sửa trong `sim/` → cập nhật `HUONG_DAN.md` nếu thay đổi cách dùng → cập nhật mục 6 file này.
- Trong mỗi phiên bản, giữ `concept.md`, `test_plan.yaml` và `prototype/index.html` khớp nhau. Nếu sửa prototype, chụp lại ảnh liên quan trong cả hai `prototype/anh/`.

## 9. Lỗi đã gặp và cách xử lý
| Lỗi | Nguyên nhân | Đã xử lý |
|---|---|---|
| `'chay.bat' is not recognized` | Gõ trong PowerShell | Phải gõ `.\chay.bat` |
| `invalid choice: 'model'` | Gõ sai tên lệnh | Lệnh đúng là `models` |
| `JSON không hợp lệ … không bóc được JSON` | Model viết "thinking" rồi hết `max_tokens`, hoặc cắt giữa JSON | Đã thêm `json_candidates`, tự tăng token, tạm bỏ model hỏng; chọn lại `MODELS` |
| `xac_dinh.json` chỉ có 1 cụm chủ đề | Không có validator, nên một mẩu JSON lạc đề được chấp nhận | Đã thêm `require()` + `has_keys()` tự chạy lại |
| Hết lượt (`⏸️`) | Quota 50/ngày | Hôm sau chạy lại đúng lệnh, hoặc nạp 10 USD |
| `python` not recognized | Chưa thêm Python vào PATH | Cài lại Python, tick "Add to PATH" |
