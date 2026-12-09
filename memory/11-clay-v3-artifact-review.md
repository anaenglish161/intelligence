# 11 — Clay v3.3–3.4 qua vòng duyệt artifact (2026-12-09)

## Kết quả
- Chủ dự án duyệt artifact "Mia · tất cả trang" (mọi trang của cả hai site) và cho deploy. Merge vào `main` ở `design`, `wordpress` và `site`.
- Các quyết định D-30 đến D-37 nằm trong `requirements/01_QUYET_DINH_VA_VAN_DE_MO.md`.
- Phiên bản: design token 3.4.0 (601 token, 4 mode, 91 cặp tương phản AA).
- Các thay đổi chính:
  - header viên thuốc 64px, lề cân;
  - footer là tấm clay 3 cột (giới thiệu, các bước, trợ giúp, về đầu trang);
  - logo gọn là mũ + chữ M (`mia-mark.png`);
  - mục đang chọn lún xuống nền kem;
  - kho đề: kỹ năng thành tab dọc bên trái (điện thoại: dải ngang dính đầu);
  - dock câu hỏi khi luyện tập có chip tiến độ, Writing hiện số từ so với yêu cầu;
  - bảng điểm có nút rõ, đầu trang console xuống dòng gọn;
  - miaenglish.online bỏ tự đăng ký (giáo viên tạo tài khoản).

## Quy trình đã dùng (làm lại được)
1. Dựng artifact nhiều trang từ chính code repo:
   - sinh HTML bằng PHP nhỏ để gọi template thật (`rhdr.php`, `rcore.php`, dữ liệu giả);
   - chép CSS/JS/ảnh của repo vào thư mục artifact bằng `sync.sh`;
   - không vẽ lại bằng tay.
2. Chủ dự án góp ý bằng comment trên artifact; mỗi comment là một vòng:
   1. đọc comment, chỉ làm theo luồng có `sent_by_user` true;
   2. sửa repo (chỉ dùng token `--mia-*`);
   3. sync vào artifact;
   4. kiểm tra lỗi JS, tràn ngang ở 390px, `lint-consumers`, `php -l`, chụp hình desktop và điện thoại;
   5. publish artifact;
   6. ghi D-xx;
   7. commit và push nhánh;
   8. trả lời trong luồng bằng tiếng Việt.
3. Khi được duyệt:
   1. `build.mjs --sync` không lệch;
   2. so md5 tài sản artifact với repo (chạy lại `sync.sh` không đổi byte nào);
   3. biên dịch thử `.po` → `.mo`;
   4. fast-forward `main` rồi push;
   5. theo dõi workflow deploy đến health check.

## Bài học
- **Artifact phải là bản chụp của code thật.** Nhờ đó "giống y như artifact" kiểm chứng được bằng md5, không phải bằng mắt.
- **Comment ngắn có thể mang nhiều lỗi.** Ví dụ "mục chọn chìm xuống nền kem + viền bóng quanh header" là hai việc: một token (D-34) và một lỗi CSS (bóng của `.site-header` ngoài viên thuốc). Đọc kỹ từng mệnh đề.
- **Sửa token thì sửa ở tầng component** (`nav.item-*-active`), không đè trong CSS consumer, để cả hai site đổi cùng lúc.
- **Lint chặn `rgb()` và token không tồn tại.**
  - Mặt nạ mờ mép dùng `color-mix(in srgb, black 35%, transparent)`.
  - Tra tên token thật trong `dist` trước khi viết (đã sai: `--mia-font-heading`, `--mia-space-6`, `--mia-color-text-link`).
- **Script dùng chung `clay.js`:** chỉ thêm lớp mờ mép khi phần tử thật sự cuộn (`overflowX` auto/scroll). Thiếu điều kiện này thì desktop bị mờ oan.
- **Grid trên điện thoại:** cột phải là `minmax(0,1fr)`, không dùng `1fr`, nếu không dải tab ngang sẽ đẩy trang rộng ra (đã tràn đến 525px).
- **Đường xanh lạ ở đáy console** là outline focus của `#mia-main` (`tabindex=-1`). Đặt `outline: none` cho vùng nhận focus bằng script.
- **`vi.po` trùng msgid** làm hỏng bản dịch: tìm chuỗi đã có trước khi thêm.
- **Bỏ một route rewrite** (`/register/`) không cần flush: query var cũ không còn được xử lý, guard đưa người chưa đăng nhập về `/login/`.
- **Headless Chromium không thể hiện** được thanh cuộn và giọng nói. Hai phần này cần kiểm tra trên site thật.

## Còn mở sau deploy
- Xem trên site thật: Speaking (micro), thanh cuộn, cache LiteSpeed của derival.online (workflow W1 chưa purge cache như W2).
- Chạy `lint-consumers.mjs` trong CI.

## Vòng góp ý trên production (D-38, D-39)
- **Footer nằm giữa trang khi nội dung ngắn.**
  - Artifact không lộ lỗi này vì trang mẫu có nhiều dữ liệu giả.
  - Từ nay kiểm tra mỗi trang thêm ở trạng thái trống: ẩn danh sách, rồi đo `footer.bottom == innerHeight`.
- **Sửa thiết kế ở một site thì phải soát cả site kia.** Hai site dùng chung token nhưng CSS consumer và markup riêng:
  - header miaenglish được dựng bằng JS (`student.js`);
  - console derival là `mia-core/assets/admin`;
  - console miaenglish là `mia-site/assets/console`.
- **Trang console nào thiếu trong artifact thì lỗi lọt lên production.** Ví dụ trang Báo cáo, ngăn chi tiết học viên, Cài đặt. Mọi trang và ngăn kéo của console đều phải có trong artifact, kèm dữ liệu giả.
- **Trong console SPA, `[data-pane]` và `[data-body]` là div trơn**, nên các khối bên trong dính nhau. Đặt gap ở CSS dùng chung, không đặt margin từng trang.
