# Workflow: Claude chấm nháp Writing / Speaking — NGỪNG DÙNG

> **Ngừng dùng từ 2026-12-26 (D-59).** AI trong mia-core chấm ngay khi nộp và không còn giáo viên duyệt điểm (D-55, D-56). Đừng gọi
> `mia_save_review_draft` theo hướng dẫn dưới đây. `rubric.md` giữ để tham khảo; đối chiếu điểm thì dùng `../grading-calibration/`.

Quy trình đã chốt: **Claude chấm nháp qua MCP → giáo viên duyệt trong wp-admin → học viên thấy điểm.**
Claude không bao giờ tự duyệt.

## Các bước
1. Kết nối MCP (xem `../mcp/README.md`).
2. `mia_grading_queue` với `status: "pending_review"` → danh sách bài chờ chấm.
3. Với từng bài: `mia_get_attempt` → đề (`test.content`, Task 1 có ảnh biểu đồ trong block `image`), bài làm
   (`attempt.answers`), tiêu chí (`criteria`).
   - Writing: bài viết nằm trong `answers.essay[0]`.
   - Speaking: `answers.<q>[0]` là đường dẫn file ghi âm. Claude chưa nghe được audio qua MCP: nếu chưa có bản
     chép lời, **bỏ qua bài đó** và ghi vào báo cáo cuối "cần giáo viên nghe chấm" (xem "Còn mở" #3 trong design).
4. Chấm theo `rubric.md`. Mỗi tiêu chí: band (bước 0.5) + nhận xét 1–2 câu. Overall = trung bình 4 tiêu chí,
   làm tròn tới 0.5 gần nhất (x.25 → x.5, x.75 → x+1).
5. `mia_save_review_draft`:
   ```json
   {"attempt_id": 12, "band": 6.0,
    "criteria": {"TR": {"band": 6, "comment": "…"}, "CC": {"band": 6, "comment": "…"},
                 "LR": {"band": 5.5, "comment": "…"}, "GRA": {"band": 6, "comment": "…"}},
    "feedback_html": "<p>Nhận xét chung…</p><h4>Lỗi cần sửa</h4><ul><li><s>…</s> → <b>…</b>: vì…</li></ul><h4>Gợi ý nâng band</h4>…"}
   ```
   `feedback_html` viết **tiếng Việt**, xưng "em", giọng khích lệ; tối đa ~10 lỗi quan trọng nhất kèm câu sửa;
   1 đoạn gợi ý nâng band (ví dụ viết lại câu mở bài).
6. Báo cáo cuối phiên: số bài đã chấm nháp, bài bỏ qua (lý do). Giáo viên duyệt ở wp-admin → Mia → Chấm bài.

## Lưu ý
- Bài quá ngắn (Task 1 < 150 từ, Task 2 < 250 từ): trừ ở TR, ghi rõ trong nhận xét.
- Lạc đề / bài chép mạng: band TR thấp và báo giáo viên trong nhận xét đầu tiên.
- Dữ liệu học viên là dữ liệu cá nhân: chỉ dùng cho việc chấm, không chép ra ngoài.
