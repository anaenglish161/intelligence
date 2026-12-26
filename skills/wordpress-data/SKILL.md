---
name: wordpress-data
description: Đọc, sửa, xóa mọi dữ liệu của WordPress derival.online (SQL, file trong wp-content, ảnh, audio, tài liệu, options, meta, bài viết, media) qua REST API "Mia Data API" của plugin mia-core. Dùng khi cần xem hoặc thay đổi nội dung/dữ liệu trên site đang chạy, chạy truy vấn database, tải lên hoặc xóa file, khôi phục bản sao lưu.
---

# Mia Data API: quản lý kho dữ liệu WordPress

API toàn quyền trên derival.online, do plugin `mia-core` cung cấp (repo `anaenglish161/wordpress`, thư mục
`wp-content/plugins/mia-core/includes/data-api/`).

- Gốc API: `https://derival.online/wp-json/mia-data/v1`
- Xác thực: header `X-Mia-Api-Key: mia_<48 ký tự hex>` (hoặc `Authorization: Bearer mia_...`)
- Tài liệu đầy đủ từng endpoint: [reference.md](reference.md)
- Script tiện dụng: [scripts/mia.sh](scripts/mia.sh)

## 1. Trước khi làm

1. **Key:** nằm ở `secrets/mia.env` trong repo intelligence (chủ dự án chốt 2026-12-19); `mia.sh` tự đọc nếu không có biến `MIA_API_KEY`.
   - Phiên Claude trên cloud: gọi `request_credential` với host `derival.online`, header `X-Mia-Api-Key`,
     không prefix. Proxy tự chèn key vào mọi request tới derival.online; bạn không thấy giá trị key.
   - Máy cục bộ: chủ dự án đặt biến môi trường `MIA_API_KEY`; `mia.sh` tự đọc.
2. Kiểm tra kết nối: `scripts/mia.sh status`.
   - `403 mia_api_disabled`: API đang tắt. Nhờ chủ dự án bật ở wp-admin → Công cụ (Tools) → Mia Data API.
   - `401 mia_invalid_key`: key sai, hoặc đã bị thu hồi.
   - `403` kèm trang HTML (không phải JSON): tường lửa (WAF) chặn. Xem mục 4.
3. Đọc `memory/` và `decisions/0006-data-api.md` trong repo intelligence để biết bối cảnh.

## 2. Quy tắc an toàn (bắt buộc)

- **Đọc trước, sửa sau.** Xem dữ liệu hiện tại (SELECT, đọc file) rồi mới UPDATE/DELETE. Luôn có `WHERE`.
- **Mọi lệnh sửa/xóa đều tự sao lưu** (SQL ghi, ghi đè/xóa/di chuyển file, options, meta). Phản hồi trả về
  `backup.id`. Ghi lại id này và báo cho chủ dự án. Hoàn tác bằng `POST /backups/{id}/restore`.
  - Không tắt sao lưu (`backup=false`) trừ khi chủ dự án yêu cầu.
  - `INSERT` và `CREATE` không có bản sao lưu: không có gì để mất.
  - Bảng lớn hơn `backup_max_table_mb` (mặc định 200 MB) và file lớn hơn `backup_max_files_mb` (mặc định
    500 MB) sẽ không được sao lưu. Phản hồi có `backup.warnings`; hãy đọc nó.
  - Bản sao lưu giữ 7 ngày.
- **Hỏi chủ dự án trước** khi:
  - DROP/TRUNCATE một bảng;
  - xóa hàng loạt (hơn khoảng 50 dòng hoặc file);
  - đổi `siteurl`, `home`, `active_plugins`, `template`/`stylesheet`;
  - đổi người dùng hoặc mật khẩu.
- **Không sửa code bằng API.** File trong `wp-content/themes/mia-theme` và `wp-content/plugins/mia-core`
  bị lần deploy kế tiếp ghi đè. Sửa code thì sửa trong repo `wordpress`, **hỏi chủ dự án** rồi mới push lên `main` (D-58).
  API dành cho **dữ liệu**: database, `uploads/`, cấu hình.
- **Không xóa user 1** (admin) hay người sở hữu key. Mất người này thì key ngừng hoạt động.
- Sau khi xong: tóm tắt cho chủ dự án (bằng tiếng Việt) đã đổi gì, kèm id các bản sao lưu.

## 3. Việc thường gặp

| Việc | Cách làm |
|---|---|
| Truy vấn SQL | `mia.sh sql "SELECT ID, post_title FROM wp_posts WHERE post_status='publish' LIMIT 20"` |
| Tên tiền tố bảng | `mia.sh status` → `database.prefix` (thường là `wp_`, nhưng phải kiểm tra lại) |
| Sửa nội dung bài | SQL `UPDATE`, hoặc API lõi `POST /wp-json/wp/v2/posts/{id}` (key dùng được cho cả `wp/v2`) |
| Tạo bài, trang, người dùng | Dùng API lõi `wp/v2` (tự xử lý slug, cache, hook). Tránh INSERT thẳng vào `wp_posts` |
| Tải ảnh/audio lên Thư viện Media | `mia.sh upload ./a.mp3 uploads/2026/12 --media` (đăng ký vào Media và tạo ảnh thu nhỏ) |
| Xóa ảnh khỏi Thư viện Media | `DELETE /wp-json/wp/v2/media/{id}?force=true` (xóa cả file và các ảnh thu nhỏ) |
| Đọc / ghi một file | `mia.sh cat uploads/x.json`, `mia.sh put ./x.json uploads/x.json` |
| Liệt kê thư mục | `mia.sh ls uploads/2026 --recursive` |
| Option | `mia.sh option blogname`, `mia.sh raw PUT /options/blogname '{"value":"Mia"}'` |
| Meta của bài/người dùng | `mia.sh raw GET /meta/post/123` |
| Xuất database | `mia.sh export wp_posts wp_postmeta`, sau đó `mia.sh download <id> db.sql.gz` |
| Hoàn tác | `mia.sh backups`, rồi `mia.sh restore <id>` |
| Xem ai đã làm gì | `mia.sh log 50` |

Dữ liệu bài thi IELTS (CPT `mia_test`, meta `_mia_test_data`, các bảng `mia_*`) được mô tả trong repo
`design`, file `docs/architecture/data-model.md`.

## 4. Lưu ý kỹ thuật

- **WAF / tường lửa của Hostinger** có thể chặn request chứa SQL hoặc mã. Khi đó gửi `query_b64` thay cho
  `query` và `content_b64` thay cho `content`. `mia.sh` luôn dùng base64.
- **Cache**: API trả `Cache-Control: no-store`. Sau khi sửa trực tiếp trong DB, plugin đã gọi
  `wp_cache_flush()`. Trang ngoài site có thể vẫn hiện bản cũ do LiteSpeed/hCDN; chủ dự án xóa cache trong
  hPanel nếu cần.
- **Serialized PHP**: nhiều option/meta là chuỗi serialize. Đừng sửa bằng SQL `REPLACE()`, vì sẽ hỏng độ dài.
  Dùng `/options/{name}` hoặc `/meta/...`, gửi JSON; WordPress tự serialize.
- **Kết quả lớn**: SELECT bị cắt ở `max_rows` (mặc định 1000; phản hồi có `truncated: true`). Hãy phân trang
  bằng `LIMIT`/`OFFSET`. File lớn hơn 25 MB phải tải bằng `raw=1`.
- **Nhiều lệnh SQL**: gửi `queries: [...]`; thêm `transaction: true` để rollback khi có lỗi. Chỉ có tác dụng
  với InnoDB; lệnh DDL tự commit.
- **Đường dẫn file** tính từ `wp-content/`; có hay không có tiền tố `wp-content/` đều được. Không đi ra
  ngoài `wp-content` (`..` bị từ chối). Thư mục sao lưu `uploads/mia-backups-*` chỉ đọc qua `/backups`.
- Mỗi request có ghi lại dấu vết (audit log): key, IP, route, kết quả, id bản sao lưu.
