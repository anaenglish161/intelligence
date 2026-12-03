# Workflow: đồng bộ Google Sheets + sao lưu Google Drive hằng ngày

Không cần lưu mật khẩu Google nào trên server: một Google Sheet chạy **Apps Script** (`apps-script.gs`) mỗi đêm
**kéo** dữ liệu từ site bằng một **khoá xuất** chỉ đọc.

| Endpoint | Nội dung |
|---|---|
| `GET /wp-json/mia-core/v1/export` | JSON: students, attempts, answers, reviews, notes → mỗi bộ một sheet |
| `GET /wp-json/mia-core/v1/backup` | Bản sao toàn bộ database (`.sql.gz`) → lưu vào thư mục Drive, giữ 30 ngày |

Xác thực: header `X-Mia-Export-Key`. Tạo/đổi khoá ở wp-admin → Mia → Cài đặt (khoá cũ hết hiệu lực ngay).

## Cài đặt (chủ dự án làm một lần, ~5 phút)
1. Tạo Google Sheet mới (ví dụ "Mia – dữ liệu học viên") và một thư mục Drive "Mia backups".
2. wp-admin → Mia → Cài đặt → tick "Create a new export key" → Lưu → chép khoá.
3. Sheet → Tiện ích mở rộng → Apps Script → dán `apps-script.gs` → Lưu.
4. Cài đặt dự án → Thuộc tính tập lệnh: `MIA_SITE` = `https://derival.online`, `MIA_EXPORT_KEY` = khoá,
   `DRIVE_FOLDER_ID` = mã thư mục (phần sau `folders/` trong URL).
5. Chọn hàm `setup` → Chạy → cấp quyền. Từ đó chạy tự động 1–2 giờ sáng mỗi ngày.

Khôi phục từ bản sao lưu: tải file `.sql.gz` → giải nén → nhập bằng phpMyAdmin của Hostinger (hoặc nhờ Claude dùng skill `wordpress-data`).
