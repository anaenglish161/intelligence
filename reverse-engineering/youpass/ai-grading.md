# YouPass — chấm AI Writing / Speaking (khảo sát 2026-12-06)

Nguồn: tài khoản PRO của chủ dự án (có "Gói chấm bài Writing - Speaking 3 tháng"), browser pane.
Dữ liệu đọc từ state React của trang kết quả (trang tự gọi `GET api.youpass.vn/v1/answers/<answerId>`).

## Writing

### URL
- Kết quả: `e-learning.youpass.vn/practice/writing-with-ai/<quizId>/result?answerId=<id>` (Task 1 cũng có đường dẫn
  `writing-task-1/<quizId>/result?...`, cùng mẫu chấm). `&sample=true` = bài chấm demo hiện trên danh sách ("Bài chấm Demo band 6.5").
- Mẫu chấm: `review_template = "writing_vip_2"`. Tên hiển thị: "Bài viết được phân tích và sửa lỗi bởi **YouPass Evaluation System (YES)**".

### Quy trình chấm (suy ra từ dữ liệu)
- Thời gian: tạo 06:50:16 → xong 06:59:59 (~10 phút, **không tức thì**; chạy nền, có trạng thái).
- `marking_stage`: … → `COMPLETED`; `current_step` cuối: `S5_6_HIGHLIGHTS` (nhiều bước: chấm band → nhận xét → highlight lỗi → nâng cấp).
- `prompting_status_detail`: `{BAND_SCORE, LR_GR, TRCC, UPGRADE}` — 4 nhóm prompt riêng.
- **Hội đồng chấm (council):** mỗi tiêu chí chấm **3 lần độc lập** → `council_bands: [7,7,8]`; `source: "council"` khi đồng thuận,
  `"arbitrate"` khi lệch (một lượt trọng tài chốt). `council_band` = band chốt.
- Overall = trung bình 4 tiêu chí làm tròn 0.5 theo quy tắc IELTS (7,7,6,6 → 6.5).

### Dữ liệu (rút gọn)
```jsonc
{
  "overall_band_score": 6.5,
  "tr_score": 7, "cc_score": 7, "lr_score": 6, "gr_score": 6,
  "tr_detail": {
    "source": "arbitrate",            // council | arbitrate
    "council_band": 7, "council_bands": [7, 7, 8],
    "descriptor_quote": "presents a clear overview of main trends, differences or stages", // câu trích band descriptor chính thức (tiếng Anh)
    "justification": "**1/ Tại sao bài đạt band điểm này?**\n…\n\n**2/ Tại sao bài không đạt band cao hơn hoặc band thấp hơn?**\n…\n\n**3/ Hướng cải thiện**\n…\n\n(Lưu ý: Các gợi ý nâng lên band 9 … chỉ mang tính chất tham khảo …)"
  },
  "cc_detail": {…}, "lr_detail": {…}, "gr_detail": {…},
  "highlights": { "spans": [
    { "id": "lr-3", "criterion": "LR",            // TR | CC | LR | GR
      "start": 371, "end": 400,                    // vị trí ký tự trong bài gốc
      "quote": "remained the leading position",
      "fix": "maintained the leading position",
      "why": "Sai **collocation** động từ; …",      // tiếng Việt, **đậm** thuật ngữ
      "error_type": "collocation" }                // spelling | word choice | collocation | article | preposition | tense | word form | plural/singular | other
  ]},
  "upgrade": {
    "status": "SUCCESS", "mode": "rewrite", "target_band": 7,   // = overall + 0.5 (làm tròn lên band nguyên)
    "criteria": { "summary": "…", "current_bands": {"TR":7,"CC":7,"LR":6,"GR":6}, "current_overall": 6.5, "target_band": 7 },
    "original_text": "…", "upgraded_text": "…",
    "diff_segments": [
      { "criterion": "TR", "type": "Sửa số liệu năm đầu",       // nhãn ngắn tiếng Việt
        "explanation": "…", "original_span": "…", "original_start": 581, "original_end": 758,
        "upgraded_span": "…", "upgrade_start": 575, "upgrade_end": 739 }
    ],
    "new_vocabs": [ { "quote": "maintained the leading position", "criterion": "LR" } ]
  }
}
```
Ngôn ngữ: **nhận xét, giải thích, nhãn bằng tiếng Việt**, xưng "em"; thuật ngữ IELTS tiếng Anh in đậm; câu sửa và bài nâng cấp tiếng Anh.

### Giao diện kết quả
1. **Đầu trang:** "Gói Luyện đề PRO", số từ, "Nộp bài: HH:mm dd/MM/yyyy"; ô **Overall Score** (xanh lá, lớn) + 4 ô
   Task Achievement / Coherence & Cohesion / Lexical Resource / Grammatical Range (band 1 chữ số thập phân: "7.0").
2. **Thanh tab:** Bài viết của bạn · **YouPass sửa bài** (mặc định) · Gợi ý nâng cấp · Sample từ YouPass; bên phải "N thảo luận", "Chia sẻ bài làm".
3. **Tab YouPass sửa bài** (2 cột):
   - Trái: bộ lọc "Tất cả N lỗi · TA · CC · LR · GR" (mỗi tiêu chí 1 màu: TA tím `#5856D6`/`#EEEEFB`, CC xanh dương `#007AFF`/`#E5F2FF`,
     LR xanh lá `#37C181`/`#D7F3E6`, GR cam; Tất cả đỏ `#FF3B30`/`#FFEBEA`); đề bài + ảnh (phóng to được);
     dải "Bài viết được phân tích và sửa lỗi bởi YouPass Evaluation System (YES)"; bài viết với **các đoạn lỗi gạch chân/tô đỏ**,
     bấm vào hiện fix + why.
   - Phải: "Nhận xét 4 tiêu chí" — thẻ mỗi tiêu chí: tên + tên Việt (Nhiệm vụ / Mạch lạc và liên kết / Từ vựng / Ngữ pháp),
     huy hiệu "N lỗi" hoặc "Tuyệt vời! Tiêu chí này không có lỗi nào!" (kèm mascot), khung "Giải thích:" rút gọn + "Xem thêm...".
   - Cuối: "Bạn có hài lòng với bài chấm này không?" 👍 👎.
4. **Tab Gợi ý nâng cấp:** bộ lọc theo tiêu chí (đếm diff_segments); 2 cột "Bài viết của bạn" | "Gợi ý nâng cấp"; đoạn thay đổi
   bấm được để xem `type` + `explanation`; cuối "Bản nâng cấp này có phù hợp với bạn không?".
5. **Tab Sample từ YouPass:** bài mẫu của đề (đã có trong dữ liệu đề Mia: `extra`).
6. Thảo luận (bình luận theo đề) — **ngoài phạm vi** (đã hoãn ở nhóm 6).

## Speaking (khảo sát Part 1, `e-learning.youpass.vn/practice/speaking-part-1/6150?answer_id=<id>`)

### Luồng
1. Mỗi câu hỏi: nghe câu hỏi (loa) → "Bắt đầu ghi âm" → dừng → **chép lời ngay** (bài "Đã lưu" đã có transcript, chưa có điểm).
2. Nút **"Chấm bài PRO"** → trạng thái "Đang chấm" (spinner) trên ô Overall và từng tab nhóm.
   Đo thật 2026-12-06: **Overall hiện trước (< 45 giây)**, chi tiết lỗi xong sau **~75 giây**. Mỗi nhóm có trạng thái riêng (chấm song song).
3. Lịch sử làm bài: menu thả xuống góc phải, mỗi lượt "HH:mm . dd/MM/yyyy" + huy hiệu band (xanh) hoặc "Đã lưu". Chấm **theo từng câu hỏi**
   (dòng nhắc: "Kết quả chỉ dựa trên một câu trả lời … làm Full đề nhé!"). Nút "Nói lại câu này", "Câu tiếp theo".
4. `submissionType`: `CHARGED` (trừ lượt) / `UPGRADED` (tính trong gói).

### Dữ liệu (`grade`)
```jsonc
{
  "answerId": 22566957, "status": "reviewed", "markingStage": "COMPLETED", "isFailed": false, "canShowResult": true,
  "transcript": "I'm currently a full-time student …",
  "audioUrl": "https://cms…/assets/<uuid>",            // bản ghi âm học viên
  "overall": 6,                                        // trung bình 4 tiêu chí, làm tròn 0.5 (7,7,5,5 → 6.0)
  "scores": [
    { "id": "FC", "label": "Trôi chảy",  "fullLabel": "Fluency & Coherence",          "group": "fluency", "popoverTitle": "Lỗi trôi chảy", "fixLabel": "Sửa lại:",       "popoverVariant": "text",          "score": 7,
      "detail": { "justification": "1–2 câu tiếng Việt, dẫn chứng bằng trích câu của học viên", "descriptorQuote": "Able to keep going" } },
    { "id": "PR", "label": "Phát âm",    "fullLabel": "Pronunciation",                "group": "fluency", "popoverTitle": "Lỗi phát âm",   "fixLabel": "Phát âm đúng:",  "popoverVariant": "pronunciation", "score": 7, "detail": {…} },
    { "id": "LR", "label": "Từ vựng",    "fullLabel": "Lexical Resource",             "group": "grammar", "popoverTitle": "Từ vựng",       "fixLabel": "Sửa lại:",       "popoverVariant": "text",          "score": 5, "detail": {…} },
    { "id": "GR", "label": "Ngữ pháp",   "fullLabel": "Grammatical Range & Accuracy", "group": "grammar", "popoverTitle": "Ngữ pháp",      "fixLabel": "Sửa lại:",       "popoverVariant": "text",          "score": 5, "detail": {…} }
  ],
  "highlights": [
    // Lỗi văn bản (FC / LR / GR): vị trí ký tự trong transcript
    { "id": "gr-1", "criterion": "GR", "start": 68, "end": 75, "quote": "it feel", "fix": "it feels",
      "why": "Bạn nhớ thêm 's' cho động từ này nhé." },                       // giọng thân mật, xưng "bạn", rất ngắn
    // Lỗi phát âm (PR): theo từng từ, có mốc thời gian trong audio học viên
    { "id": "pr-1", "criterion": "PR", "start": 4, "end": 13, "quote": "currently",
      "pronunciation": { "word": "currently",
        "saidIpa": "/k ʌ r ə n l i/",          // chuỗi âm vị nhận dạng từ audio (cách nhau dấu cách)
        "correctIpa": "/ˈkərəntli/",           // IPA từ điển (giọng Mỹ, có trọng âm)
        "correctAudioUrl": "https://cms…/<uuid>.mp3",   // audio phát âm mẫu của từ (dùng lại giữa các bài)
        "audioStart": 1.6, "audioEnd": 2.4 } }  // đoạn cắt trong bản ghi của học viên
  ]
}
```
Quan sát: bài band 8 vẫn bị đánh dấu **22 lỗi phát âm** (gần như mọi từ nhiều âm tiết) → ngưỡng đánh dấu PR rất nhạy, tách rời điểm PR.
Chuỗi `saidIpa` là âm vị nhận dạng (kiểu mô hình phoneme recognition), không phải chính tả.

**Nâng cấp** (tab dưới, tự sinh sau khi chấm): 2 bản — **"Nâng cấp từ vựng"** (giữ ý, đổi từ/ngữ pháp tự nhiên hơn) và
**"Nâng cấp idea"** (thêm ý); cụm mới tô xanh; mỗi bản có danh sách **Từ vựng mới**: cụm · IPA · nghĩa tiếng Việt · nút **Lưu** (vào Sổ từ vựng);
"Bản nâng cấp này có phù hợp với bạn không?" 👍 👎. Tiêu đề: "Nâng cấp bài nói 'đúng ý' — Không thay đổi idea gốc của bạn…".

### Giao diện kết quả
- Hàng trên: câu hỏi (loa phát lại) + huy hiệu **Overall** xanh lá bên phải.
- 3 tab đếm lỗi: **Tất cả N lỗi** (đỏ) · **Trôi chảy & Phát âm** (tím) · **Từ vựng & Ngữ pháp** (xanh lá).
- "Bài nói của bạn": transcript, mỗi từ/cụm lỗi có nền màu theo nhóm; bấm vào → popover:
  - Phát âm: "Lỗi phát âm" — dòng đỏ **"Bạn nói:"** (loa phát đoạn audio học viên `audioStart–audioEnd`) + saidIpa;
    dòng xanh **"Phát âm đúng:"** (loa phát audio mẫu) + correctIpa; "Từ: <word>".
  - Khác: tiêu đề theo tiêu chí, "Sửa lại:" + fix, why.
- "Bạn có hài lòng với bài chấm này không?" 👍 👎; trình phát audio dạng sóng (00:00/00:44).
- Nhận xét 4 tiêu chí (justification + descriptorQuote) hiển thị theo từng tiêu chí (chưa chụp vị trí chính xác).
- Tab dưới: Gợi ý từng bước (Speaking Builder: Trả lời → Lý do → Ví dụ → Kết luận) · Tra từ vựng · Nâng cấp.

### Chưa khảo sát
- Part 2 / Part 3 và Full đề Speaking (có thể chấm gộp nhiều câu).
- Lỗi Trôi chảy (FC) cụ thể trông thế nào (2 bài đã xem không có lỗi FC).
