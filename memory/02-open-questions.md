# Câu hỏi mở (cập nhật khi có câu trả lời)

Đã trả lời: xem `03-requirements.md`.

Còn mở:
1. Có cần môi trường staging (subdomain) không? Hiện tại: chưa, deploy thẳng production.
2. Thanh toán: tạm hoãn (MVP miễn phí).
3. Song ngữ: đã chọn tự viết theo URL (ADR 0005). Còn mở: có cần URL dạng `/en/` cho SEO không?
4. ~~Nhà cung cấp chuyển giọng nói thành chữ~~ → OpenAI (2026-12-04). Còn mở: ngân sách API mỗi tháng.
9. Vòng lặp nâng sản phẩm: 4 câu chờ quyết, xem cuối `18-vong-lap-san-pham.md`.
8. Tra từ trong bài dùng từ điển nào?
5. Design tokens: DTCG JSON ở `design/tokens`, theme chép tay sang biến CSS `--mia-*`. Còn mở: có tự động sinh CSS không?
6. Có cần backup tự động trước mỗi lần deploy không?

## Design system v1 (2026-12-08) — cần chủ dự án xác nhận
- **Focus ring sky** (REQUIREMENT_01 §16) không đạt tương phản 3:1 → đang dùng navy. Đồng ý giữ navy?
- ~~Radius 12 px, shadow ≤ 2 mức~~ → đã chốt 2026-12-09: claymorphism v2 thay thế (D-28, ADR 0012).
- **Minh hoạ 3D đất sét** (nhân vật như ảnh mẫu claymorphism): đặt vẽ hay tự dựng? Hiện dùng khối cầu CSS.
- **Duyệt sau**: giao diện đã deploy theo yêu cầu trực tiếp (không qua mockup). Xem ảnh audit / site thật rồi góp ý.
