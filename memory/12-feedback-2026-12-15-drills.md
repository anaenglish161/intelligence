# 12 — Góp ý giáo viên 2026-12-15: kéo thả, thanh số câu, giao bài, Dictation + Shadowing

Quyết định: D-44 đến D-50 (`requirements/01_QUYET_DINH_VA_VAN_DE_MO.md`), ADR 0013. mia-core 0.14.0, mia-theme 0.4.1.

## Góp ý gốc (học viên mới dùng Listening/Reading)
1. Kéo thả: hai câu cùng một đáp án thì kéo hết đáp án sẽ thiếu (đề 18–23 "You may use any person more than once").
   Thanh tiến độ bài nghe bị ẩn cuối bài; lướt chưa mượt; 4 thanh số câu nên thành một thanh cuộn ngang.
2. Bài được giao luôn là giao diện Luyện tập → muốn có cả Thi thật.
3. Thiếu Dictation + Shadowing.

## Nguyên nhân đã tìm ra
- `objective.js` tự ép `matching_features/endings/heading` thành "mỗi đáp án dùng một lần", bỏ qua dữ liệu đề.
- Thanh số câu `flex-wrap: wrap` thành 4 hàng, còn thanh audio `sticky` ở `bottom: var(--mx-bottom-h)` cố định một hàng → bị che.
- Listening có hai vùng cuộn lồng nhau; chip kéo thả dùng HTML5 draggable.
- Link bài giao (`assigned.js`) không kèm `mode`.

## Cách kiểm thử đã dùng (làm lại được)
- **WordPress local trên máy chủ dự án** (2026-12-15): `C:\Users\admin\Desktop\MIA\_local` (ngoài mọi repo): PHP 8.3 portable,
  WordPress + plugin SQLite Database Integration, `mia-core` và `mia-theme` nối bằng junction. Chạy bằng `.claude/launch.json`
  cấu hình `w1local` (http://localhost:8091). `_local/run.php "<code>"` chạy PHP trong WordPress; mu-plugin `local-login.php`
  (`/?local_login=<user>`) và `local-fake-openai.php` (giả OpenAI qua bộ lọc `mia_ai_http_multi`) chỉ có ở local.
- Nạp đề thật vào local: `sync.py --ids … --site http://localhost:8091` với khoá Data API local (`_local/.apikey`).
- Smoke test `tools/*.php` trên local: có sẵn nhiều FAIL do môi trường (smoke 38, ai-smoke 24, admin-smoke 19, security-smoke 3
  trên code gốc). So sánh bằng cách chạy trước/sau thay đổi và diff các dòng FAIL: không có lỗi mới.

## Bài học
- **Trình duyệt tích hợp của Claude chặn trang ngoài gọi `localhost`/`127.0.0.1`** (ERR_BLOCKED_BY_CLIENT) và chặn cửa sổ bật lên:
  không gom dữ liệu YouPass về máy bằng cổng nhận local được. Dùng raw sink của site + vé nạp ngắn hạn (ADR 0013).
- Không chạy JS tải về từ nguồn ngoài trên máy (bị chặn, đúng quy tắc): đọc nội dung ngay trong tab của nguồn.
- `lint-consumers.mjs` báo 318 "raw color" trong các `tokens.css` sinh ra (có từ trước, có lẽ do đường dẫn Windows): file consumer mới không có lỗi.
- `validate.py` chưa biết khối `passage` dù server đã nhận → đã sửa.

## Nạp production (2026-12-15, chủ dự án: "Nạp và xuất bản")
- Shadowing: 47/47 câu hỏi (17 chủ đề, 156 câu) đã nạp + xuất bản.
- Dictation: 30/160 bài đã nạp + xuất bản (Cambridge 17 Test 1–3). **YouPass giới hạn 30 bài/giờ/tài khoản** (429 quota): 130 bài còn lại cần ~5 đợt, mỗi giờ một đợt.
- Connector Mia của phiên đang mở không thấy công cụ MCP mới sau deploy (danh sách công cụ lấy lúc mở phiên): dùng `POST /ingest/raw-ticket` và `/ingest/drills` từ tab console đã đăng nhập (nonce `MIA_ADMIN.nonce`).

## Còn mở
- Nạp 130 bài Dictation còn lại theo từng giờ.
- Dung lượng Hostinger cho audio Dictation (vài trăm MB).
- Kiểm tra micro + chấm OpenAI thật trên production (local dùng OpenAI giả).
