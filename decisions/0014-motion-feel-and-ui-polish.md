# ADR 0014 — Motion & feel layer, UI polish loop (D-54)

- Trạng thái: Đề xuất — code ở nhánh `ui-polish` (wordpress, design, site), chờ chủ dự án duyệt để deploy
- Ngày: 2026-12-16
- Liên quan: ADR 0011 (design tokens), ADR 0012 (claymorphism v2), D-53, `design/docs/motion-and-feel.md`

## Bối cảnh

Rà soát giao diện 2026-12-15 chấm derival.online 6,6/10 (55 vấn đề). Chủ dự án yêu cầu vòng lặp tối đa 5 vòng:
nghiên cứu → đối chiếu với design system → áp dụng → **agent chấm mù** (rubric cố định 8 tiêu chí × 4 khu vực,
đọc được CSS, không biết thay đổi) đến khi trung bình toàn site ≥ 8,5. Ràng buộc: không đổi token đã chốt, không đổi
giao diện tổng thể, chỉ bổ sung; sửa cả 55 lỗi kể cả màu CTA; motion phân tầng; âm thanh + rung mặc định bật, tắt được.

## Quyết định

1. **Token v3.6.0 (chỉ thêm):** easing `spring` / `spring-soft` / `spring-bounce` (CSS `linear()` + cubic-bezier dự phòng),
   thời lượng `enter/stagger/spring/shake/count/celebrate`, `enter-offset`, `shake-offset`, `pop-scale`, `select-scale`,
   `color.answer.skipped-strong` (3:1 cho đồ hoạ), `color.celebrate.1–6`.
2. **Lớp feel** (`mia-core/assets/feel.css`, `feel.js`, chỉ derival): nút nảy khi thả, vào trang so le, chọn đáp án bật nhẹ
   (chỉ Luyện tập), đếm số + pháo giấy theo điểm ở trang kết quả (≥80% / ≥50%; thấp: mũ gật), chuyển trang mềm
   (View Transitions), âm thanh WebAudio tổng hợp + rung Android; công tắc trong Cài đặt bài làm và menu tài khoản.
   Console: không âm, không rung. Thi thật: không chuyển động. Chỉ transform/opacity; reduced-motion tắt hết.
3. **CTA chính màu navy** (đổi cách dùng class, không đổi token); đỏ chỉ còn cho sai / nguy hiểm.
4. **Sửa hệ thống** (ngoài 55 lỗi): API trả nhãn theo ngôn ngữ console (`mia_lang`, `I18n::is_rest_url`); một kiểu ngày
   `dd/mm/yyyy · HH:mm`; ô ngày dd/mm; bảng console thành thẻ trên điện thoại; menu console có nhãn (≥1280, nút Menu trên
   điện thoại); console admin toàn màn hình; trang làm bài có thang chữ 7 bậc làm tròn px, nút Bài đọc/Câu hỏi trên điện
   thoại, matching xếp chip khi cột hẹp, thanh mỏng khi màn hình thấp; trang phụ huynh lời lẽ cho phụ huynh.
5. **Lỗi có sẵn được sửa:** lưu nháp bài không có bài giao mở (drill khi bật chế độ giao bài) trả 500 (`Assignments::touch(null)`).

## Kết quả chấm mù

| Vòng | Học viên | Làm bài | Console | Phụ huynh | **TB** |
|---|---|---|---|---|---|
| 1 | 7,81 | 7,25 | 6,00 | 5,31 | **6,59** |
| 2 | 7,94 | 8,13 | 7,00 | 7,31 | **7,59** |
| 3 | 8,19 | 7,75 | 6,94 | 7,88 | **7,69** |
| 4 | 8,31 | 8,19 | 7,50 | 7,69 | **7,92** |
| 5 | 8,06 | 8,25 | 7,44 | 8,13 | **7,97** |

Không đạt 8,5 sau 5 vòng → dừng theo quy trình, báo khoảng cách (chi tiết `_0_Feedback/2026-12-16-vong-lap-giao-dien.md`).

## Hệ quả

- Console còn yếu nhất (7,44): hàng bảng bấm được chưa có role/tên, ~224 giá trị px cứng trong `console.css`, nhiều nhãn
  12–13px, thẻ học viên trên 375 bị cắt 7px, bảng Báo cáo rộng hơn 26px ở 1280.
- Smoke test: nhánh `ui-polish` 16 FAIL (môi trường local) so với `main` 51 FAIL (thêm 35 do lỗi 500 nói trên).
