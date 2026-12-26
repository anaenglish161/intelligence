# 19 — Phiếu lỗi site derival.online, chuyển phiên nâng sản phẩm (2026-12-26)

Người nhận: phiên làm việc trên nhánh `claude/practical-fermi-7vvsjy` (sổ `memory/18-vong-lap-san-pham.md`). Phiên viết phiếu chỉ nâng quy trình
`intelligence`, **chưa sửa code hay dữ liệu nào trên site**. Bản xem: mia-core 0.19.0 `dbb8d07`; số liệu production chỉ đọc bằng SELECT.
Deploy: **luôn hỏi chủ dự án trước** (D-58).

## P1 (nặng): site chạy múi giờ UTC, hạn nộp lệch 7 tiếng
- **[XÁC MINH]** `gmt_offset = 0`, `timezone_string` rỗng. Mọi chỗ dùng `wp_timezone()` / `wp_date()` vì thế hiểu "giờ địa phương" là UTC.
- **[XÁC MINH]** Ô hạn nộp điền sẵn theo giờ trình duyệt (`assets/admin/js/pages/assignments.js:18` `localInput`), máy chủ đọc theo giờ site
  (`class-assignments.php:416` `parse_due`). Mặc định là 3 ngày, dữ liệu lưu thành 3 ngày + 7 giờ. Giáo viên nhập 12:32 thì hạn thật là 19:32.
- **Ảnh hưởng [XÁC MINH]:** 163/163 bài giao có hạn; 46 còn hạn, trong đó 18 chưa nộp. `is_late` = 1: 0 bài; nếu tính đúng giờ thì 5 bài đã nộp là trễ.
  Giờ hiện trên Lịch sử, trang phụ huynh sớm hơn 7 tiếng; "hôm nay", bộ lọc ngày cắt theo ngày UTC. Bài giao đầu tiên bị lệch: 2026-12-08.
- **Chủ dự án đã chốt (D-57):** đặt múi giờ `Asia/Ho_Chi_Minh`; lùi 7 tiếng `due_at` của các bài đã lưu; 5 bài nói trên **giữ là đúng hạn**.
- **Lưu ý khi làm [SUY LUẬN]:**
  - Đổi múi giờ và lùi hạn phải đi liền nhau, chạy **đúng một lần**; bài giao tạo sau khi đổi múi giờ không được lùi. Đếm lại số bài lúc chạy, 163 là số lúc viết phiếu.
  - `ticket_until` tính từ lúc nộp, không lùi. `review_until` đi qua cùng `parse_due` nhưng hiện chưa có dòng nào. `due_history` đang trống.
  - Xem trước cờ `notified` và cron nhắc hạn (`class-assignments.php:1279`): lùi hạn có thể làm bài thành quá hạn và gửi nhắc ngay.
- **Kiểm:** nhập 12:32 → lưu 05:32 UTC, giao diện vẫn hiện 12:32; bài nộp 00:30 giờ VN nằm đúng ngày trong Lịch sử.

## P2 (vừa): lọc ngày của export và MCP so thẳng với UTC
- **[XÁC MINH]** `class-reports.php:156-161` (dùng ở `class-mcp.php:184`, `class-export.php:135,139,146`).
- Cùng gốc: `class-drills.php:798` so với `strtotime( 'today' )` (UTC). `class-drills.php:859-866` `totals()` là lỗi tiềm ẩn: chưa nơi nào truyền ngày vào.
- Sửa P1 xong vẫn còn lỗi này: bài 00:00–06:59 giờ VN sang hôm trước. Mẫu đúng: `class-admin-api.php:429-434`.
- Phụ thuộc P1: nếu múi giờ site vẫn UTC thì sửa ở đây không có tác dụng.

## P3 (vừa): Speaking đếm từ bỏ sót chữ số
- **[XÁC MINH]** `str_word_count` còn ở `class-ai-grader.php:994` (ngưỡng 10 từ), `1020` (lưu số từ), `1133`, `1245` (ngưỡng 25 từ). Riêng `621` là cụm tô lỗi của **Writing**; đổi sẽ ảnh hưởng chỗ tô, xét riêng.
  Cùng gốc bug #15; `Ai_Grader::words()` đã có sẵn. "I was born in 2008, so I am 18 years old." ra 9 thay vì 11 → không được chấm.
- **Ảnh hưởng [XÁC MINH]:** chưa bài nào bị sai kết quả. Đã đếm lại 7 bài Speaking đang ở `ai_graded` / `pending_review`; hai bài "quá ngắn" (#24, #25) đúng là 7 và 8 từ.
  Không cần chấm lại bài cũ.

## P4: chưa có script cho nghiệm thu BRD-01
- 4 bug cùng gốc đợt 2026-12-19 (#3, #6, #7, #16) là chữ/link YouPass còn sót. `tools/assign-smoke.php:145` chỉ thử hàm `Brand::clean`, không quét trang.
- Đề xuất: script quét trang và API giao diện bằng tài khoản học viên, giáo viên; 0 kết quả `/you\s*pass/i` ngoài URL.

## Việc phiên kia đang giữ
- 17 bug mở (#17–#33): chủ dự án giao cho phiên kia. Chưa có trong sổ `memory/18`: #31 (xoá bài giao nhầm), #32 (Luyện tập báo lỗi, không làm tiếp được), #33 (bỏ icon đen tô sáng/ghi chú/tra từ).
- 54 đề mất ô trả lời: đã sửa trên nhánh `wordpress` `8d192fd`. Chủ dự án chưa trả lời riêng về việc deploy sớm → phiên kia hỏi.
- D-W1-03 (kết quả thấy ngay rồi ẩn) đã được chủ dự án thay trong sổ `memory/18` → cần ghi vào bảng D-xx.
- Repo `design`, `docs/architecture/` (`sitemap.md`, `data-model.md`, `platform-design.md`) còn tả lớp học và giáo viên duyệt điểm, trái D-56.
