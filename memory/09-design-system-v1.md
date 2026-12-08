# Design system v1: quá trình làm và tư duy (2026-12-08)

Yêu cầu của chủ dự án (kèm `MIA_MASTER_PROMPT.md`): (1) thiết kế design token, (2) rà soát token, (3) redesign toàn bộ `wordpress` và `site` theo repo `design`, giữ nguyên tính năng, (4) tự audit, sửa, chấm điểm, luôn hoài nghi, (5) chấm độc lập design / repo / website ≥ 8/10, chưa đạt thì lặp lại 2-3-4; commit + push `main`; lưu quá trình vào `intelligence`.

Kết quả: ADR 0011, `design/DESIGN.md` (decision log D-01…D-10), `design/tokens/README.md`.

## 1. Thiết kế token: lý do từng lựa chọn

- **Màu**: prompt đưa màu ước lượng; `design/brand/` có bảng chính thức → chọn bảng chính thức (D-01). Tính tương phản thì thấy đỏ thương hiệu `#E82D28` chỉ đạt 4.34:1 trên trắng → chữ đỏ và nút đỏ dùng `red.600 #C8201B` (D-02). Sky `#52BCFD` quá nhạt cho chữ → chỉ dùng trang trí và vòng focus.
- **Ba tầng** để CSS chỉ nói "vai trò" (`--mia-color-action-primary`) chứ không nói "màu" (`navy-600`): đổi thương hiệu sau này chỉ sửa một chỗ.
- **Build tự viết, không Style Dictionary**: repo nhận deploy bằng rsync, không có bước Node; giữ design repo không cần `npm install`. Script tự kiểm tra 70 cặp tương phản nên không thể vô tình phá AA.
- **Bẫy CSS custom property**: `var()` resolve tại phần tử khai báo. Nếu chế độ eye-care chỉ ghi đè `--mia-color-surface` thì `--mia-quiz-paper: var(--mia-color-surface)` khai báo ở `:root` vẫn giữ giá trị cũ. → Build khai báo lại toàn bộ token phụ thuộc trong selector chế độ (D-04).
- **Console**: JS console gọi `var(--mia-a-${k})` → không đổi tên được, sinh file alias (D-06). z-index console phải > 99999 (thanh admin WP) → ngoại lệ ghi rõ (D-08).
- **Đề thi**: lựa chọn 44px thay vì 56px trong prompt (D-07): đề IELTS dày, 56px làm danh sách dài gấp rưỡi; 44px vẫn đạt mục tiêu chạm.

## 2. Rà soát token

Build báo lỗi lần đầu: trùng nhóm `opacity` (primitive và semantic) gây vòng alias; letter-spacing đơn vị `em` không hợp lệ trong DTCG dimension. Sửa: primitive đổi thành `alpha`; giá trị `em` để trong `$extensions."online.derival.css"`. Kết quả cuối: 484 token, 4 chế độ, 70 cặp AA đạt, `--check` không lệch.

## 3. Redesign: nguyên tắc giữ tính năng

- **Không đổi selector** mà template/JS đang dùng; chỉ viết lại giá trị bằng token. `exam.css` giữ bí danh `--mx-*` (để chế độ Luyện tập / Thi thật / eye-care chỉ cần đổi bí danh).
- Trang chủ viết lại nội dung: bỏ thẻ "Coming soon" sai, bỏ huy hiệu band giả, không số liệu giả. Reading dẫn đầu vì là kỹ năng có nhiều đề nhất.
- Bỏ Google Fonts ở console (mia-core và mia-site) → font tự host.
- `guard.js`: nút trên khiên bảo vệ đổi đỏ → navy (chữ trắng trên `#E82D28` không đạt AA).

## 4. Audit: phát hiện thật (không mặc nhiên cho là đúng)

Không dựng được WordPress local (tải WordPress bị chặn) → dựng trang kiểm tra từ **template PHP thật** (hàm WP giả lập) và **JS đề thi thật** với đề gốc trong `content/original/`; Playwright chụp 375–1440px + axe-core.

| Phát hiện | Nguyên nhân | Sửa |
|---|---|---|
| Lựa chọn đề thi cao 62px, cách nhau quá xa | Viết lại `exam.css` làm rơi mất các `box-sizing: border-box` cũ | Một quy tắc border-box cho cả cây `.mia-exam` |
| Ô nhập trang đăng nhập tràn ngang 19px trên 375px | `practice.css` không có box-sizing; trang đăng nhập không tải reset của theme | border-box cho `.mia-login-page`, `.mia-practice`, `.mia-hub`, `.mia-choose` |
| Nút VI/EN trên trang đăng nhập 13×19px, link màu xanh mặc định | Kiểu `.lang-switch` chỉ có trong `main.css` của theme | Thêm kiểu riêng trong `practice.css` |
| Nút Settings / View notes không có tên trên mobile | `span { display: none }` xoá luôn tên với trình đọc màn hình | Ẩn trực quan (clip) thay vì `display:none` |
| Thanh chia đôi thiếu `aria-valuenow`; ở Writing không dùng được bằng bàn phím | Code cũ | Thêm aria + phím mũi tên (Reading, Listening, Writing) |
| Bài đọc cuộn được nhưng không focus được | `tabindex="-1"` | `tabindex="0"` + nhãn "Reading passage" |
| Đề thi không có H1; tiêu đề nhóm câu h3 nhảy cấp | Code cũ | H1 ẩn (tên đề), tiêu đề nhóm → h2 |
| Hộp thoại đề thi không nhãn, không giữ / trả focus | Code cũ | `aria-labelledby`, bẫy Tab, trả focus về nút mở |
| Thanh audio nằm ngoài landmark | Code cũ | `<section aria-label="Audio player">` |
| Chế độ Thi thật: nút báo lỗi che câu 27 | Bỏ padding trái của thanh câu hỏi | Giữ padding |
| Trang chủ: thẻ Reading trống một nửa; H1 gãy 3 dòng xấu | Bố cục 2 cột; `max-width: 15ch` | Reading thành hàng ngang, 3 thẻ còn lại 3 cột (D-09); 18ch + `text-wrap: balance` |
| Mobile: minh hoạ đẩy H1 và nút chính xuống dưới | `order: -1` | Chữ trước, minh hoạ sau (D-10) |

Sau sửa: 0 vi phạm axe, 0 tràn ngang, 0 lỗi console trên trang chủ (EN, VI), đề Reading (Luyện tập, Thi thật), đề Listening, đăng nhập derival.online, đăng nhập miaenglish.online. `php -l` 89 file, `node --check` 41 file, `lint-consumers.mjs` sạch, `.po` biên dịch bằng `tools/compile-mo.py`.

**Chưa kiểm tra bằng hình**: console giáo viên (cần REST API thật), trang danh sách đề và lịch sử (nhiều phụ thuộc mia-core). Hai phần này chỉ được quét token + lint → kiểm tra trên site thật sau deploy (đã ghi vào roadmap).

## 5. Chấm điểm độc lập (thang 10)

| Hạng mục | Điểm | Cơ sở | Trừ điểm vì |
|---|---|---|---|
| Design (token, tài liệu) | 8.5 | 3 tầng DTCG, build kiểm tra AA tự động, chế độ đúng cách, decision log, lint tuân thủ | Chưa có catalog thành phần dạng trang; không tải được trang tham khảo ngoài |
| Repo (code) | 8.5 | CSS chỉ dùng token, selector giữ nguyên, lint/syntax sạch, sửa a11y ở JS, chuỗi mới có bản dịch vi | Lint token chưa chạy trong CI; một số chuỗi ARIA mới chỉ có ở mia-core |
| Website (UX) | 8.0 | Trang chủ, đề thi, đăng nhập đã kiểm bằng hình 5 kích thước + axe; thứ bậc rõ, một CTA đỏ, vùng chạm ≥ 44px | Console và danh sách đề chưa kiểm bằng hình |

Cả ba ≥ 8 → dừng vòng lặp. Lần đầu chấm trang chủ/đề thi trước khi sửa thì Website chỉ ~6.5 (các lỗi bảng trên), nên vòng 2-3-4 đã thật sự chạy một lần.

## 6. Đối chiếu requirements mới (merge từ main giữa chừng)

Khi chuẩn bị push thì `main` của intelligence có thêm `requirements/` (REQUIREMENT_01 §16). Đã bổ sung ngay những gì rẻ và không mâu thuẫn: 6 trạng thái bài giao BL-01 (`color.assignment.*`, kiểm AA, áp vào trang Bài được giao), breakpoint 360, motion 120/200/320. Ba điểm mâu thuẫn với prompt mới hoặc với WCAG (focus sky, radius 12, shadow ≤ 2) **không tự quyết**: ghi ở `design/DESIGN.md` và `memory/02-open-questions.md`. Số ADR/memory đổi thành 0011 / 09 vì 0010 / 08 đã có ở main.

## Bài học cho lần sau

- Viết lại CSS cũ: liệt kê các thuộc tính "kỹ thuật" (box-sizing, z-index, overflow) trước khi viết lại, đừng chỉ chép giá trị màu/khoảng cách.
- Trang đứng riêng (đăng nhập, đề thi) không có reset của theme: phải tự mang reset.
- `display: none` cho nhãn trên mobile = mất tên truy cập; dùng lớp ẩn trực quan.
- Chụp màn hình thật mới thấy lỗi bố cục (thẻ trống, H1 gãy): axe không bắt được.
