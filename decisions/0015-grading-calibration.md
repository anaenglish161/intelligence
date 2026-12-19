# ADR 0015 — Cách chấm AI Writing/Speaking mới và đối chiếu định kỳ với YouPass (D-55)

- Trạng thái: Chấp nhận — 2026-12-19 (mia-core 0.18.0)
- Liên quan: ADR 0008 (MCP), `memory/06-plan-ai-grading-security.md`, `memory/16-grading-youpass-2026-12-19.md`,
  `workflows/grading-calibration/`, báo cáo "So sánh chấm Writing/Speaking: Mia và YouPass" (2026-12-19)

## Bối cảnh

So sánh cùng bài làm trên Mia và YouPass PRO (15 bài Writing, 5 Speaking học viên; 19 Writing + 94 Speaking YouPass chấm sẵn):
lệch chủ yếu do **workflow**, không phải model. Writing: một lần gọi chấm cả 4 tiêu chí (tiêu chí kéo nhau), không có
luật sau LLM, prompt "do not inflate" → CC −0,93, GR −1,07. Speaking: model phát âm `gpt-4o-audio-preview` trả 404 từ
06/12 (PR là điểm đoán), FC chấm theo nội dung vì không có dữ liệu ngắt nghỉ, không chặn câu quá ngắn.
YouPass có bước "head examiner" chỉnh điểm theo luật (`cap`, `rubric`, `highband_lift`).

## Quyết định (chủ dự án chốt 2026-12-19)

1. **Model chấm `gpt-5.6-luna`** (0.18.1; thay `gpt-4.1-mini` sắp ngừng 2027-01-14; lệch YouPass 0,20 so với 0,47), phát âm
   `gpt-audio-mini`, chép lời `gpt-4o-mini-transcribe`, tra từ `gpt-5.6-luna`; đổi được trong Settings. Migration 6 thay
   các giá trị mặc định cũ (giữ model admin tự nhập).
2. **Writing:** `w_errors` (lỗi trước, cụm ngắn ≤ 10 từ, không gạch cả câu) → `w_score` (hội đồng 3 lượt cho TR+CC và
   3 lượt cho LR+GR, **gọi riêng**; đưa đặc điểm band viết lại ngắn gọn; LR/GR nhận danh sách và mật độ lỗi) → `w_final`
   (trọng tài khi lệch; **lớp luật**: Task 1 overview thiếu hoặc sai xu hướng TR ≤ 5, ≥ 2 số liệu sai TR ≤ 6, rồi thiếu chữ TR −1, Task 2 dưới 175 từ trừ thêm 1 (tối thiểu 2), dưới nửa độ dài TR ≤ 3, LR/GR tối đa 8;
   nhận xét 3 phần ghép từ 3 trường riêng nên luôn đúng định dạng; lọc ký tự CJK).
3. **Nâng cấp Writing "sửa đúng ý":** giữ câu và ý của học viên, chỉ sửa chỗ sai/yếu; mỗi chỗ sửa có tiêu chí, nhãn,
   giải thích (giống `diff_segments` YouPass); server ghép bản nâng cấp từ các chỗ sửa.
4. **Speaking:** chép lời + timestamp Whisper → tốc độ nói, số chỗ ngắt ≥ 1 s / ≥ 2 s, từ đệm → đưa cho model;
   **< 10 từ = quá ngắn, không chấm** (như YouPass, mời nói lại); < 25 từ thì FC và LR tối đa 5; hội đồng 3 lượt; điểm của model âm thanh chỉ là căn cứ
   (tương quan với PR YouPass chỉ 0,31 nên không dùng công thức quy đổi). Lỗi bước phát âm ghi vào log + option
   `mia_pron_last_error`, hiện cảnh báo trong Settings.
5. **Bảng bù lệch** `mia_grade_calibration` (cộng vào trung bình hội đồng trước khi làm tròn), mặc định 0;
   **chỉ ghi khi chủ dự án đồng ý từng lần**.
6. **Đối chiếu định kỳ** (`workflows/grading-calibration`): chỉ chạy trong phiên Claude desktop khi được yêu cầu;
   nộp bài Mia lên YouPass bằng tài khoản PRO của chủ dự án (≤ 15 lượt/đề/chu kỳ), so lệch, báo cáo. **Ghi đè** kết quả
   YouPass (điểm + giải thích + lỗi) qua `POST /mia-core/v1/attempts/<id>/external-review` (quyền `mia_grade`): bài thành
   "approved", học viên thấy **"Giáo viên đã rà soát"** (không nhắc YouPass), bản Mia giữ ở `review.auto_before`,
   `{"restore":true}` để hoàn tác.
7. **Chấm lại bài cũ** sau khi deploy (chủ dự án chọn): các bài `ai_graded` Writing/Speaking; bài giáo viên đã duyệt
   (`approved`) giữ nguyên.

## Hệ quả

- Chi phí mỗi bài Writing: ~8–9 lần gọi model nhỏ thay cho 5–6 lần gpt-4.1. Speaking: thêm 1 lần Whisper + 2 lần chấm.
- Thời gian chấm Writing local 20–40 s (3 phase).
- `auto.v = 2`; giao diện đọc được cả bản cũ (v1) và mới.
