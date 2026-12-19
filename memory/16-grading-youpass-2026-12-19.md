# Chấm AI Mia ↔ YouPass — đo và sửa (2026-12-19, D-55)

ADR: `decisions/0015-grading-calibration.md`. Workflow đối chiếu: `workflows/grading-calibration/`.
Dữ liệu thử (ngoài repo): `_local/yp_compare/`, `_local/realtest/`.

## Đo lần 1 (production mia-core 0.17.0, gpt-4.1)

Cùng bài làm học viên nộp lại lên YouPass PRO (15 Writing: đề 11854, 10868; 5 Speaking Part 1).

| Writing | Lệch TB (Mia − YouPass) | Lệch tuyệt đối TB |
|---|---|---|
| TR | 0,00 | 0,53 |
| CC | −0,93 | 0,93 |
| LR | −0,53 | 0,67 |
| GR | −1,07 | 1,07 |
| Overall | −0,37 | 0,57 |

- Speaking: model phát âm `gpt-4o-audio-preview` trả **404 từ 06/12** (log `grade.pron_skipped`), PR là điểm đoán.
  Trên 94 bài YouPass chấm sẵn: FC −1,01, PR −0,51, LR +0,38, Overall lệch tuyệt đối 0,63 (lỗi bù trừ nhau).
- YouPass chốt điểm qua bước "head examiner": `source` = `council` / `arbitrate` / `cap` (thiếu chữ −1; trần band cao)
  / `rubric` (chỉnh LR/GR, thường +1) / `highband_lift`. YouPass từ chối câu Speaking < ~10 từ (`skipped_too_short`).
- Đổi model (gpt-5.5) giữ workflow cũ: Overall Writing lệch 0,17–0,20 nhưng LR/GR vẫn thấp ~0,75 → phần lớn do workflow.

## Sau khi sửa (mia-core 0.18.0, gpt-4.1-mini, chạy thật trên local)

| Writing (15 bài) | Lệch TB | Lệch tuyệt đối TB |
|---|---|---|
| TR | +0,13 | 0,53 |
| CC | −0,13 | 0,27 |
| LR | +0,20 | 0,20 |
| GR | +0,33 | 0,73 |
| Overall | +0,33 | 0,47 (12/15 bài lệch ≤ 0,5; trước 10/15) |

- Speaking (35 cặp YouPass, 2 lượt): FC ≈ 0 (đã sửa), PR ≈ −0,9, LR ≈ +0,6, GR ≈ +0,6, Overall lệch tuyệt đối ~0,6.
  `gpt-4.1-mini` dao động nhiều ở Speaking; độ lệch còn lại có hướng → đề xuất bảng bù (chờ chủ dự án duyệt):
  speaking `PR=+0.75, LR=-0.5, GR=-0.5`; writing `GR=-0.25`.
- Điểm phát âm của `gpt-audio` (0–100) tương quan yếu với PR YouPass (0,31): chỉ dùng làm căn cứ, không quy đổi.
- Lỗi model nhỏ hay gặp: lẫn tiếng Anh/chữ Trung trong nhận xét (đã ép "ENTIRELY IN VIETNAMESE" + lọc CJK), đôi khi
  "sửa" sai một số liệu đúng.

## Production sau deploy (2026-12-19, commit wordpress `04462ab`)

- Đã chấm lại 19 bài `ai_graded` (15 Writing, 4 Speaking); bài giáo viên duyệt giữ nguyên. #24, #25 (1 câu) thành
  "quá ngắn" → `pending_review`. Writing so YouPass: TR 0,33 · CC 0,33 · LR 0,20 · GR 0,47 · Overall 0,37 (lệch tuyệt đối).
- `gpt-audio` chạy được; có lần trả 200 nhưng không phải JSON (#26) → bài vẫn chấm, không có phần phát âm.
- File tạm trên production: `uploads/mia-private/yp_compare/yp_writing.json` (bài YouPass để thử), chờ chủ dự án cho xoá.

## Đổi sang gpt-5.6-luna (0.18.1, 2026-12-19)

`gpt-4.1-mini` bị OpenAI ngừng 2027-01-14 → chủ dự án chọn model rẻ: chấm **gpt-5.6-luna** ($0,20 / $1,20 mỗi 1M token),
phát âm **gpt-audio-mini**, chép lời **gpt-4o-mini-transcribe**, tra từ **gpt-5.6-luna** (GPT-5 không nhận `max_tokens`
/ `temperature` → dùng `max_completion_tokens`). Thêm 2 luật YouPass: Task 2 < 175 từ TR trừ thêm 1 (tối thiểu 2);
LR/GR tối đa 8 (YouPass `rubric` hạ 9 → 8).

| Writing, so YouPass | 4.1-mini | gpt-5.6-luna |
|---|---|---|
| 15 bài học viên: Overall lệch tuyệt đối | 0,47 | **0,20** (15/15 ≤ 0,5; 9 trùng) |
| 5 bài viết thử đề 10868 (band 5–8): Overall | 0,30 | **0,00** (5/5 trùng) |
| Tiêu chí lệch tuyệt đối (15 bài) TR/CC/LR/GR | 0,53/0,27/0,20/0,73 | 0,67/0,27/0,27/0,40 |

- Còn lệch nhiều nhất ở **TR (±1)**: YouPass chấm TR theo khung lập luận riêng ("hướng 40–60", "One-sided" ở Task 2)
  và đối chiếu biểu đồ kỹ; cờ `overview_accurate` của model đôi khi sai (#129: luna TR 5, YouPass 7).
  Hướng sửa: đưa khung 40–60 / One-sided vào prompt TR Task 2; trích số liệu biểu đồ thành dữ liệu một lần cho mỗi đề
  Task 1 để kiểm tra overview theo số liệu thay vì đọc ảnh mỗi lần; hội đồng TR 5 lượt.
- Giải thích của luna: tiếng Việt hoàn toàn, trích đúng câu, lỗi đúng và cụ thể (gpt-4.1-mini từng chấm GR 9 cho bài nhiều lỗi).
- Speaking với luna + gpt-audio-mini: **chưa đo lại** với YouPass.

## Nhật ký đối chiếu (một dòng mỗi lần chạy workflow)

| Ngày | Cặp W / S | Overall lệch TB (W / S) | Ghi đè | Bảng bù |
|---|---|---|---|---|
| 2026-12-19 | 15 / 5 | −0,37 / — (production 0.17.0) | không | chưa |
| 2026-12-19 | 15 / 2 | +0,37 (lệch tuyệt đối 0,37; 13/15 bài ≤ 0,5) / — sau khi chấm lại bằng 0.18.0 trên production | không | chưa (đề xuất ở trên) |
| 2026-12-19 | 20 / 0 | luna: 15 bài học viên 0,20 + 5 bài thử 0,00 (lệch tuyệt đối) | không | chưa |
| 2026-12-19 | 15 / 2 | production 0.18.1 (luna) sau khi chấm lại 19 bài: Writing lệch tuyệt đối 0,13 (11/15 trùng, 15/15 ≤ 0,5); Speaking #22 6,0 = YouPass, #26 6,0 vs 5,5 | không | chưa |
