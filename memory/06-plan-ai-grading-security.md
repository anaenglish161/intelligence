# Kế hoạch: chấm AI Writing/Speaking + bảo mật học viên (2026-12-06)

Yêu cầu: `03-requirements.md` nhóm 7. Đặc tả YouPass: `reverse-engineering/youpass/ai-grading.md`.
Speaking: chỉ khảo sát Part 1; Part 2/3 chấm giống Part 1 (chủ dự án chốt 2026-12-06).

## A. Chấm AI (mia-core)
Trạng thái lượt làm Writing/Speaking: `ai_grading` → `ai_graded` (học viên thấy điểm) → `approved` (giáo viên sửa, điểm GV thay điểm AI).
`ai_failed` (lỗi API) → vào hàng chờ giáo viên. Không có khoá OpenAI → giữ luồng cũ `pending_review` (MCP Claude nháp).

`class-ai-grader.php` — chạy từng bước, mỗi bước 1–3 lệnh gọi OpenAI (Chat Completions, JSON schema):
- Writing: `bands` (hội đồng 3 lượt song song; tiêu chí không đồng thuận → 1 lượt trọng tài) → `highlights` → `upgrade`.
  Overall = trung bình 4 tiêu chí, làm tròn IELTS. Nhận xét tiếng Việt, xưng "em", 3 phần cố định như YouPass.
- Speaking (mỗi câu hỏi): chép lời (OpenAI `gpt-4o-transcribe`) → phát âm (model nghe audio của OpenAI, mặc định `gpt-4o-audio-preview`: điểm + từ sai, IPA bạn nói / IPA đúng, mẹo tiếng Việt; mốc thời gian từng từ bằng `whisper-1`; lỗi bước này không chặn việc chấm)
  → chấm 4 tiêu chí + lỗi FC/LR/GR (giọng "bạn … nhé") → nâng cấp (từ vựng + idea, từ mới có IPA + nghĩa).
  Audio mẫu từng từ: OpenAI TTS, lưu `uploads/mia-tts/`. Band lượt làm = trung bình các câu.
- Kích hoạt: WP-Cron (dự phòng) + trang kết quả gọi `POST /attempts/<id>/ai` mỗi vài giây để chạy bước kế tiếp (khoá chống chạy trùng).
- Ghi âm: trình duyệt ghi WAV 16 kHz mono (model audio chỉ nhận wav/mp3; bài webm cũ bỏ qua bước phát âm).
- **Chỉ dùng OpenAI** (chủ dự án chốt 2026-12-06: không dùng Azure). Một khoá OpenAI cho mọi bước.

Giao diện (assets/exam/ai-review.js + CSS): Writing — ô Overall + 4 tiêu chí; tab "Bài viết của bạn · Mia sửa bài · Gợi ý nâng cấp · Bài mẫu";
lỗi tô theo màu tiêu chí, bấm xem sửa + giải thích; thẻ nhận xét 4 tiêu chí; 👍👎.
Speaking — mỗi câu: Overall, tab "Tất cả · Trôi chảy & Phát âm · Từ vựng & Ngữ pháp", popover phát âm "Bạn nói / Phát âm đúng", nâng cấp.

wp-admin → Mia → Chấm bài: hàng chờ gồm cả bài AI đã chấm (để GV sửa), form điền sẵn điểm AI. Settings: khoá OpenAI, model chấm, model chép lời, model phát âm (để trống = tắt bước phát âm).

## B. Bảo mật học viên (`class-security.php`, `assets/guard.js`)
- Bỏ trang `/register/` và đăng nhập Google. Admin cấp mật khẩu từng học viên (nút "Cấp mật khẩu buổi học"), hiệu lực 2 giờ từ lúc tạo;
  hết hạn: không đăng nhập / mở đề mới được, bài đang mở vẫn nộp được (tối đa thời gian đề). Giáo viên mật khẩu cố định.
- Phiên: ghi IP + thời điểm hoạt động của mỗi phiên; 2 phiên còn hoạt động (≤ 5 phút) ở 2 IP khác nhau → khoá.
- Chống cào: > 60 request/phút hoặc > 15 đề khác nhau/10 phút → khoá (ngưỡng chỉnh trong Settings).
- Chống chụp: chặn copy/chuột phải/in/phím DevTools; mờ khi mất tiêu điểm / PrintScreen; dấu chìm tên + giờ;
  ghi log vi phạm, lần 1–2 cảnh báo, lần 3 trong buổi → khoá.
- 1 tab: tab mới đá tab cũ (BroadcastChannel + localStorage).
- Khoá: lưu lý do; học viên thấy trang "Tài khoản bị khoá, nhờ admin mở"; admin: thông báo wp-admin + email; nút Mở khoá trong danh sách học viên.
- Miễn: giáo viên, admin, MCP/Data API/OAuth.

## Trạng thái (2026-12-06): đã deploy production (commit wordpress `61400a0`)
- Mã: `mia-core/includes/class-ai-grader.php`, `class-security.php`, `assets/exam/ai-review.js`, `assets/guard.js`;
  sửa `class-attempts.php` (trạng thái `ai_*`, ghi âm `.wav`), `class-admin.php` (Settings, Chấm bài, Học viên), `class-login-wall.php` (bỏ /register/).
- Kiểm thử: `php tools/smoke.php <wp> <id học viên>` và `php tools/ai-smoke.php <wp> <id học viên>` (giả lập OpenAI, không tốn tiền): đều PASS.
  Giao diện kết quả Writing/Speaking và chống chụp/1 tab đã xem trên trình duyệt (trang thử tĩnh).
- Chưa thử với khoá thật: chất lượng chấm, thời gian mỗi bước, giới hạn thời gian PHP trên hosting (mỗi bước có thể 30–90 giây).
- Lưu ý khi bật: học viên cũ **chưa có mật khẩu buổi học** → không đăng nhập được cho tới khi admin "Cấp mật khẩu buổi học".
  Tắt tạm được ở Settings → "Bảo mật tài khoản học viên".
- Vi phạm tính khoá: PrintScreen, phím chụp (Win/Cmd+Shift+S/3/4/5), Ctrl+P, Ctrl+S, F12/Ctrl+Shift+I/J/C, Ctrl+U. Mất tiêu điểm chỉ làm mờ + ghi log.
- _(Đã thay bởi D-55: `gpt-5.6-luna`)_ Model chấm mặc định `gpt-4.1` (đổi được trong Settings).

## Thứ tự làm
1. Backend chấm AI + settings. 2. Giao diện kết quả. 3. Bảo mật. 4. Admin (khoá, cấp mật khẩu, sửa điểm). 5. Dịch vi, smoke test local, `php -l`.
Chủ dự án yêu cầu deploy 2026-12-06; khoá OpenAI do chủ dự án tự nhập trên wp-admin production.
