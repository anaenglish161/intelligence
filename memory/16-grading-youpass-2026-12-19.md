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

## Nhật ký đối chiếu (một dòng mỗi lần chạy workflow)

| Ngày | Cặp W / S | Overall lệch TB (W / S) | Ghi đè | Bảng bù |
|---|---|---|---|---|
| 2026-12-19 | 15 / 5 | −0,37 / — (production 0.17.0) | không | chưa |
| 2026-12-19 | 15 / 2 | +0,37 (lệch tuyệt đối 0,37; 13/15 bài ≤ 0,5) / — sau khi chấm lại bằng 0.18.0 trên production | không | chưa (đề xuất ở trên) |
