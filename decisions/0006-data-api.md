# 0006 — Mia Data API: REST API toàn quyền dữ liệu, xác thực bằng API key

**Trạng thái:** Accepted (2026-12-03)

**Bối cảnh:** Chủ dự án muốn một phiên Claude khác (hoặc công cụ khác) đọc, sửa, xóa được **mọi** dữ liệu của
derival.online qua REST API: SQL không giới hạn, mọi file trong `wp-content` (ảnh, audio, tài liệu), options,
meta. Không có quyền SSH/DB trực tiếp từ phiên AI.

**Quyết định:**
- Gộp vào plugin `mia-core` (`includes/data-api/`), namespace REST `mia-data/v1`.
- Xác thực bằng **API key riêng của plugin** (`X-Mia-Api-Key`). Key tạo trong wp-admin (Công cụ → Mia Data
  API), chỉ hiện một lần, lưu dạng SHA-256. Key gắn với một admin; request bằng key chạy dưới quyền admin đó,
  nên dùng được cả API lõi `wp/v2`.
- **SQL toàn quyền**, không chặn lệnh nào; **file**: toàn bộ `wp-content`.
- An toàn:
  - **công tắc bật/tắt**, mặc định tắt;
  - **tự sao lưu** trước mọi thao tác sửa/xóa, khôi phục bằng API hoặc wp-admin, giữ **7 ngày**;
  - **nhật ký** (bảng `{prefix}mia_data_log`, giữ 90 ngày).
- Tham số base64 (`query_b64`, `content_b64`) để vượt WAF của Hostinger. Mọi phản hồi gửi `Cache-Control: no-store`.
- Skill và tài liệu cho AI nằm trong repo `intelligence`, thư mục `skills/wordpress-data/`.

**Hệ quả:**
- Lộ key nghĩa là mất toàn quyền site. Key không bao giờ được vào repo hay chat. Thu hồi trong wp-admin khi nghi ngờ.
- Sao lưu nằm trong `uploads/mia-backups-<ngẫu nhiên>/`, chặn truy cập web bằng `.htaccess` và `index.php`,
  và chiếm dung lượng hosting. Bảng/file quá lớn sẽ không được sao lưu (có cảnh báo).
- Gọi API lõi `wp/v2` bằng key thì không tự sao lưu.
- Sửa file code của theme/plugin qua API sẽ bị lần deploy sau ghi đè: code vẫn đi qua Git.
