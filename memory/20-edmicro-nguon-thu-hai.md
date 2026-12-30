# 20 — Edmicro, nguồn đề thứ hai (2026-12-30, mia-core 0.22.0)

Quyết định: D-62. Cách chạy: `workflows/content-ingest/adapters/edmicro.md`.

## Đã làm
- Bộ chuyển đổi, tự đối chiếu đáp án, bước đẩy lên site (`adapters/edmicro/`).
- mia-core 0.22.0: đề `edmicro:` chỉ hiện khi được giao (kể cả khi tắt chế độ giao bài); lọc "Nguồn" và nhãn Edmicro ở Giao bài → Đề thi;
  kỹ năng Từ vựng, Ngữ pháp (điểm thô, không band); bài không có đoạn đọc hiện một cột.
- Kiểm: `tools/source-smoke.php` (81 mục, chế độ giao bài bật và tắt, có gọi trang thật qua HTTP).

- mia-core 0.22.1: nhãn YP / ED (D-63). 0.22.2: nhận file theo từng mẩu.
- **Đã nạp và xuất bản 5.387 đề, 1.235 file (3,39 GB)** theo yêu cầu của chủ dự án (2026-12-30): Speaking 2.199, Reading 867, Listening 729, Ngữ pháp 614, Từ vựng 572, Writing 406. Đối chiếu đủ đề, đủ file; 4.915 đề YouPass không đổi.

## Chưa làm
- Flashcard: việc riêng, cần mockup cho chủ dự án xem trước.
- Chưa xem bằng tài khoản học viên thật trên production (đã kiểm trên site máy; người chưa đăng nhập bị chặn trên production).
- Chưa đọc được dung lượng còn lại của gói Hostinger; site tăng thêm khoảng 3,4 GB.

## Bài học
- WordPress nhớ kết quả danh sách theo câu SQL. Điều kiện phụ thuộc bảng riêng (bài giao) phải ghi **giá trị** vào câu SQL, nếu dùng truy vấn con thì vừa giao bài xong danh sách vẫn cũ.
- `get_posts()` bỏ qua bộ lọc `posts_where`: chỗ nào hiện đề cho học viên bằng `get_posts` phải đặt `suppress_filters => false`.
- Tỉ lệ khớp đáp án đầu tiên là 93,9% do **cách đo** (ghép câu theo vị trí), không do dữ liệu. Ghép theo nội dung câu hỏi mới ra 99,14%.
- `smoke.php` chỉ đúng khi tắt chế độ giao bài và học viên thử còn giờ học; `assign-smoke.php` còn 2 mục cũ trái với quyết định cho làm lại bài. Khi thấy lỗi, chạy cùng bài trên `main` rồi mới kết luận.
- Đồng hồ ở 10 phút cuối có chữ đỏ trên nền đỏ từ 0.15.0. Bài ngắn mới làm lộ ra; đã sửa.
