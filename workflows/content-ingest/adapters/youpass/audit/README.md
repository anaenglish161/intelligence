# Kiểm tra đồng bộ YouPass ↔ Mia

Chạy trong thư mục làm việc của sync (`D:/2_MIA/youpass/work2`), cần `MIA_API_KEY`.

| Script | Kiểm tra |
|---|---|
| `eval_meta.py` | Phủ danh mục: bài lẻ / full đề YouPass có trên Mia, thẻ lọc, ảnh thẻ |
| `eval_fields.py` | Mẫu 200 đề: đáp án, giải thích, vị trí bằng chứng, câu bài đọc/transcript, audio, Writing, Speaking |
| `eval_media.py` | Tham chiếu media còn trỏ về YouPass / đã ở Hostinger |
| `cmp_live.py` | So với dữ liệu lấy trực tiếp từ YouPass (`live.json` do trang YouPass đã đăng nhập tạo) |

Lưu ý: `date_updated` của YouPass đổi liên tục (cả bài không sửa nội dung) → so nội dung, không so ngày.
