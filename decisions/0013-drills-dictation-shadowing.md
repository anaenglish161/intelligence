# 0013 — Dictation và Shadowing là "drill" trong mô hình nội dung chung, nạp YouPass qua raw sink

**Trạng thái:** Accepted (2026-12-15). Đã code: mia-core 0.14.0 (`class-drills.php`, `class-drills-import.php`, `assets/drills/`). Quyết định D-46 đến D-50.

**Bối cảnh:** Giáo viên dùng thử derival.online báo thiếu Dictation (nghe – chép) và Shadowing (nói đuổi) như YouPass.
YouPass làm hai việc này bằng hai app riêng (`dictation.youpass.vn`, `shadowing.youpass.vn`), dữ liệu chỉ đọc được trong trình duyệt đã đăng nhập.
Chủ dự án chọn: nạp nội dung YouPass (giấy phép bao gồm), làm đủ lộ trình + kế hoạch học, chấm Shadowing bằng OpenAI mức sâu,
học viên tự luyện tự do + giáo viên giao bài được.

**Quyết định:**
1. **Không thêm bảng, không thêm loại post.** Mỗi bài Dictation, mỗi câu hỏi Shadowing là một `mia_item` (ADR 0007) với
   kỹ năng `dictation` / `shadowing` và interaction `dictation` / `shadow` (câu có `text`). Nhờ vậy giao bài, lịch sử, xem trước,
   kho đề console và nhật ký dùng chung. Kỹ năng riêng giữ chúng ngoài danh sách đề Listening/Speaking và ngoài band.
2. **Lượt làm** vào `mia_attempts` (`scale` = kỹ năng, `scaled_score` NULL, `raw/max` theo từ hoặc theo điểm câu). Nháp Dictation dùng bảng
   `mia_drafts` sẵn có. Kết quả từng câu Shadowing do **server** ghi (user meta `_mia_shd_<item>`), trình duyệt không gửi điểm lên.
3. **Giao diện riêng** (`assets/drills/drills.js` + `drills.css`, token `--mia-*`), dùng khung trang của theme, không dùng màn thi.
   Trang `/dictation/` và `/shadowing/` là rewrite của mia-core; bài mở ở permalink của item.
4. **Chấm Shadowing chỉ bằng OpenAI** (ADR/nhóm 7): Whisper có mốc từng từ + model nghe audio, gọi qua `Ai_Grader::multi()` để ghi chi phí.
5. **Nạp YouPass qua raw sink + vé nạp ngắn hạn.** Trình duyệt tích hợp của Claude chặn trang ngoài gửi dữ liệu về máy local,
   và không được đưa khoá API vào trang của bên thứ ba. Vì vậy: MCP `mia_raw_ticket` cấp vé 2 giờ chỉ cho đường dẫn `youpass-drills/`
   (lưu hash, vé mới thay vé cũ, ghi nhật ký); `collect.js` trong tab YouPass gửi JSON vào raw sink; MCP `mia_import_drills` (hoặc
   `POST /ingest/drills`) chuyển đổi **phía server** theo đợt, tải audio về Thư viện Media một lần mỗi file (khoá `_mia_source_url`),
   bỏ qua bài không đổi (`source_rev` = hash của file thô). Mặc định Nháp (ADR 0009).

**Hệ quả:**
- Audio Dictation là file Cambridge đầy đủ mỗi Part (~10 MB/file, các bài nửa a/b dùng chung) → vài trăm MB trên Hostinger; cần theo dõi dung lượng.
- Link audio Dictation của YouPass có chữ ký và hết hạn sau vài giờ: chạy import ngay sau khi gom.
- Mỗi lần học viên đọc một câu Shadowing tốn 2 lệnh gọi OpenAI (không giới hạn số lần, như nhóm 7).
- `mia_pron_model` mặc định `gpt-4o-audio-preview`: nếu OpenAI tắt model này, Shadowing vẫn chấm được bằng độ khớp từ (không có phần phát âm).
