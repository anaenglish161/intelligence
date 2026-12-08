# Câu hỏi mở (cập nhật khi có câu trả lời)

Đã trả lời: xem `03-requirements.md`.

Còn mở:
1. Có cần môi trường staging (subdomain) không? Hiện tại: chưa, deploy thẳng production.
2. Thanh toán: tạm hoãn (MVP miễn phí).
3. Song ngữ: đã chọn tự viết theo URL (ADR 0005). Còn mở: có cần URL dạng `/en/` cho SEO không?
4. ~~Nhà cung cấp chuyển giọng nói thành chữ~~ → OpenAI (2026-12-04). Còn mở: ngân sách API mỗi tháng.
8. Tra từ trong bài dùng từ điển nào?
5. Design tokens: DTCG JSON ở `design/tokens`, theme chép tay sang biến CSS `--mia-*`. Còn mở: có tự động sinh CSS không?
6. Có cần backup tự động trước mỗi lần deploy không?

## Design system v1 (2026-12-08) — cần chủ dự án xác nhận
- **Focus ring sky** (REQUIREMENT_01 §16) không đạt tương phản 3:1 → đang dùng navy. Đồng ý giữ navy?
- **Radius 12 px, shadow ≤ 2 mức** (REQUIREMENT_01) khác với `MIA_MASTER_PROMPT.md` (claymorphism: nút 14, thẻ 18–24, gờ đáy nút). Đang theo prompt mới; nếu muốn theo REQUIREMENT_01 chỉ cần sửa token ở `design/tokens/semantic.tokens.json` rồi build `--sync`.
- **Duyệt sau**: giao diện đã deploy theo yêu cầu trực tiếp (không qua mockup). Xem ảnh audit / site thật rồi góp ý.
