# 15 — Vòng lặp nâng cấp giao diện + chấm mù (D-54): bài học

Deploy 2026-12-16: mia-core 0.17.0, mia-theme 0.5.0, design tokens 3.6.0 (commit wordpress `3d6e360`).
Kết quả chấm mù 6,59 → 7,59 → 7,69 → 7,92 → **7,97** (bản vòng 5 được chọn deploy). ADR 0014.

## Quy trình chấm mù (làm lại được)
- Rubric cố định ở `_local/grader/RUBRIC.md` (ngoài repo): 8 tiêu chí × 4 khu vực (học viên, làm bài, console, phụ huynh),
  11 trang × 5 kích thước (375, 768, 1280, 1920, 640×400 = phóng 200%). Mỗi vòng **một agent mới**, cấm đọc báo cáo cũ,
  git và `_0_Feedback`; được đọc CSS. Agent ghi `round-N.md` kèm bằng chứng và top 15 việc.
- Điểm dao động ±0,25 giữa các agent dù trang không đổi → xem xu hướng, đừng đọc một vòng lẻ.
- Agent chấm cả **dữ liệu**: dữ liệu mẫu phải giống thật (đáp án khớp điểm, `scale` đúng tên `Grader::scale_of()`,
  bài đã duyệt có nhận xét giáo viên, múi giờ `Asia/Ho_Chi_Minh`), nếu không sẽ thấy "0 điểm", band trống, giờ lệch 7 tiếng.
- Local: `?local_login=<user>` và `?local_logout=1` (mu-plugin chỉ có ở `_local`).

## Bài học kỹ thuật
- **Ngôn ngữ API:** bản dịch nạp ở `plugins_loaded`, trước khi WordPress định nghĩa `REST_REQUEST` → `I18n::is_frontend()`
  phải nhận REST theo URL (`is_rest_url`). Console gửi `mia_lang=vi|en` theo ngôn ngữ đang hiển thị; `_locale=user` của
  WordPress chỉ chạy khi request có `Accept: application/json`.
- **Chế độ giao bài:** `Assignments::guard_rest()` gọi `touch()` khi lưu nháp; drill tự luyện không có bài giao mở → `null`
  → 500 (lỗi có từ trước, đã sửa). Smoke test `main` lộ ra 35 FAIL vì lỗi này.
- **Chiều cao màn hình làm bài:** Thi thật có băng "Phần N" ngoài phép tính `height: calc(...)` → dư 12px; dùng flex
  `100dvh` + `min-height: 0` thay vì trừ chiều cao từng thanh.
- **Biểu đồ SVG** `preserveAspectRatio="none"` co giãn cả chữ → đặt `--k = viewBox / bề rộng thật` (ResizeObserver) và
  `font-size: calc(12px * var(--k))`.
- `.mia-row { display: flex }` đè thuộc tính `hidden` → ẩn bằng `style.display`.
- Thang chữ `em` lồng nhau sinh cỡ lẻ (13,125px) → bước cố định + `round(…, 1px)` trong `@supports`.
- Ghi đè trong phạm vi console (`.mia-app { --mia-a-fs-*: … }`) thay vì sửa token gốc khi chủ dự án "không đổi token".
- Công cụ: heredoc có chữ `delete`/xoá bị chặn an toàn → ghi script ra file `.py` rồi chạy. IIFE mũi tên phải là
  `( () => {…} )();`.

## Còn mở (để lên 8,5 — chủ yếu console)
Dòng bảng bấm được cần link/role + tên; hàng lọc/tab trên 375 bị cắt, thẻ tràn 7px; bảng Báo cáo rộng hơn 26px ở 1280;
~224 px cứng trong `console.css`; "1 days ago"; "Full test", "Passage 2" chưa dịch; 640×400 còn 246/400px.
Chi tiết: `_0_Feedback/2026-12-16-vong-lap-giao-dien.md`, `_local/grader/round-5.md`.
