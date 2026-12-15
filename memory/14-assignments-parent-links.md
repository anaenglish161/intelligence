# 14 — Console: gộp Đề thi + Giao bài, Nhật ký, link phụ huynh (D-53)

Nguồn: họp 3 người (chủ dự án, điều phối giáo viên, người làm web), ghi âm TurboScribe, tổng hợp ở
`_0_Feedback/2026-12-15-hop-3-nguoi-feedback.md` (ngoài repo). Chủ dự án chốt yêu cầu qua 4 đợt câu hỏi ngày 2026-12-15.
mia-core 0.16.0.

## Đã làm
- Menu "Assignments / Giao bài" = tab Đề thi (`pages/tests.js` → `M.testsPanes`), Theo dõi, Live, Nhật ký, Báo lỗi đề (`pages/assignments.js`).
- Nhật ký: `includes/class-assign-log.php`, REST `admin/assignments/log`. Ghi ở `Assignments::create/bulk/touch/on_submit/on_graded`,
  `Attempts::save_review` (giáo viên duyệt), `Parent_Links`.
- Link phụ huynh: `includes/class-parent-links.php`, `templates/parent.php`, `assets/parent.{css,js}`; REST `admin/parent-links*`,
  `parent/<mã>/recordings` (mở cho khách trong `Login_Wall::OPEN_ROUTES`). Trang chi tiết gọi `Practice::enqueue_exam( item, attempt, override )`
  với `parent: true` (exam JS ẩn làm lại/tra từ/báo lỗi/lưu từ, không poll AI, URL ghi âm không nonce).
- Quyền `mia_parent_link` (Perms v5 chỉ thêm quyền mới, không ghi đè ma trận).

## Lưu ý
- Khoá 1 tab là phía trình duyệt (localStorage); khoá IP + 30 phút do server kiểm tra.
- Điện thoại 4G đổi IP → phụ huynh bị chặn → giáo viên bấm **Đặt lại** (link cũ dùng lại được).
- Sau CDN/proxy, IP lấy từ `Hardening::client_ip()` (cấu hình `mia_trusted_proxies`). Trang `/p/` gửi no-cache cho LiteSpeed.
- Kiểm thử local: `_local/d53_smoke.php` (19 PASS); smoke/admin-smoke trước/sau không có FAIL mới.
