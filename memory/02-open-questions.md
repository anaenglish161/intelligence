# Câu hỏi mở (cập nhật khi có câu trả lời)

Đã trả lời: xem `03-requirements.md`.

Còn mở:
1. Có cần môi trường staging (subdomain) không? Hiện tại: chưa, deploy thẳng production.
2. Thanh toán: tạm hoãn (MVP miễn phí).
3. Song ngữ: đã chọn tự viết theo URL (ADR 0005). Còn mở: có cần URL dạng `/en/` cho SEO không?
4. ~~Nhà cung cấp chuyển giọng nói thành chữ~~ → OpenAI (2026-12-04). Còn mở: ngân sách API mỗi tháng.
5. Vòng lặp nâng sản phẩm: xem `18-vong-lap-san-pham.md`.

Đã đóng 2026-12-26: từ điển tra từ (D-52), sinh CSS từ token (ADR 0011, `build.mjs --sync`), backup trước deploy (không cần, D-58), màu focus (navy, D-60).

## Design system v1 (2026-12-08) — cần chủ dự án xác nhận
- ~~Radius 12 px, shadow ≤ 2 mức~~ → đã chốt 2026-12-09: claymorphism v2 thay thế (D-28, ADR 0012).
- **Minh hoạ 3D đất sét** (nhân vật như ảnh mẫu claymorphism): đặt vẽ hay tự dựng? Hiện dùng khối cầu CSS.
- **Duyệt sau**: giao diện đã deploy theo yêu cầu trực tiếp (không qua mockup). Xem ảnh audit / site thật rồi góp ý.
