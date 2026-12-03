# Yêu cầu đã chốt (2026-12-03)

## Sản phẩm
- Website **derival.online**: **nền tảng luyện thi IELTS** của riêng chủ dự án (chốt 2026-12-03).
  - Tham khảo youpass.vn (tính năng và dữ liệu mẫu để thử nghiệm luồng vận hành, thiết kế UI/UX). Giao diện thiết kế mới trong repo `design`.
  - MVP gồm cả 4 kỹ năng: **Reading** (làm trước), **Listening**, **Speaking**, **Writing**.
  - Đề thi và bài đọc: nhập qua wp-admin hoặc nhập hàng loạt (kể cả dữ liệu cào để thử nghiệm).
  - Mô hình: **miễn phí, cần đăng nhập** để lưu tiến độ, lịch sử, sổ từ vựng.
  - Tính năng tham khảo: danh sách đề lọc theo loại và trạng thái; giao diện làm bài kiểu thi trên máy (bài đọc | câu hỏi, đồng hồ); dạng câu TFNG, Gap Filling, Matching Heading…; chấm tự động, quy ra band, giải thích từng câu; tra từ trong bài, sổ từ vựng.
- Ngôn ngữ: **song ngữ Việt + Anh** (code dùng chuỗi tiếng Anh + bản dịch `vi`).
- Plugin `mia-core` sẽ quản lý: đề thi và câu hỏi, học viên, lượt làm bài và tiến độ, sổ từ vựng.
  Thanh toán **tạm hoãn** vì MVP miễn phí. (Bản hiện tại chỉ để test deploy.)

## Kỹ thuật
- Theme: **mia-theme**, kiểu **classic** (PHP template).
- Plugin: **mia-core**. Namespace PHP `Mia\Core`, tiền tố hàm global `mia_`, text domain = slug.
- PHP **8.3** (hosting đang chạy 8.3).
- Repo `wordpress` **chỉ chứa `wp-content`** (theme và plugin riêng), không chứa core.

## Deploy
- Chỉ dùng **GitHub Actions qua SSH + rsync**, không dùng tính năng Git của Hostinger.
- Push vào **`main`** = tự deploy production. Vẫn giữ nút chạy tay (có dry run).
- AI được phép **push thẳng vào `main`** ở cả 3 repo.
- Secrets SSH và variable `DEPLOY_PATH` **đã được thêm** vào repo `wordpress`.

## Hiện trạng server (2026-12-03)
- 2026-12-03: chủ dự án đã cài WordPress vào `public_html`, deploy chạy thành công.

## Chốt thêm (2026-12-03, nhóm 2)
- Chấm Speaking/Writing: **AI chấm trước + giáo viên duyệt/chỉnh** trong wp-admin. Speaking cần chuyển giọng nói thành chữ trước khi AI chấm.
- File audio (đề Listening, bài ghi âm Speaking): **lưu trên Hostinger** (thư viện media / uploads). Cần theo dõi dung lượng.
- Đăng nhập: **email + mật khẩu** (trang riêng, không dùng wp-login) và **Google**.
- Ngôn ngữ giao diện: **song ngữ Việt / Anh ngay từ đầu**, có nút chuyển. Đề thi bằng tiếng Anh.

## Chốt thêm (2026-12-03, nhóm 3: làm bài và soạn đề)
- Dạng đề: **luyện từng phần (quiz)**, **đề full (mock test)**, **luyện theo dạng câu hỏi**.
- Công cụ khi làm bài: **đồng hồ đếm ngược, tự nộp khi hết giờ**; **highlight và ghi chú**; **tra từ và sổ từ vựng**; **đánh dấu câu để xem lại**.
- Kết quả: **điểm và band**; **giải thích từng câu** (song ngữ, tô sáng đoạn chứa thông tin); **thống kê tiến bộ**; **cho làm lại, lưu lịch sử**.
- Soạn đề: **form trực quan trong wp-admin** và **nhập hàng loạt từ file** (mẫu Excel/Sheets).

## Chốt thêm (2026-12-03, nhóm 4: thương hiệu)
- Tên hiển thị: **Mia**.
- Logo và màu thương hiệu: **lấy từ Google Drive** (quét 2026-12-03), lưu tại `design/brand/`.
  - Thương hiệu: **Mia English Education**. Logo: chữ "Mia" serif + mũ tốt nghiệp đỏ.
  - Màu: navy `#0B3C7F` (chính), đỏ `#E82D28` (CTA), xanh trời `#52BCFD` (nhấn tươi), xám xanh `#63758C`, đỏ đậm `#9C0F0F`, trắng.
  - Font: **Open Sans**.
  - Còn thiếu: logo SVG/PNG nền trong suốt, bản ngang, bản icon (favicon).
- Phong cách: **tươi sáng, trẻ trung** (màu nổi, bo góc, minh hoạ).
- Thiết bị: **máy tính và điện thoại ngang nhau**; giao diện làm bài phải thoải mái trên cả hai.

## Chốt thêm (2026-12-03, Mia Data API)
- Plugin có **REST API toàn quyền** đọc/sửa/xóa dữ liệu: SQL **không giới hạn**, mọi file trong **toàn bộ `wp-content`**, options, meta.
- Xác thực: **API key riêng của plugin** (header `X-Mia-Api-Key`), tạo/thu hồi trong wp-admin → Công cụ → Mia Data API.
- An toàn: **nhật ký**, **tự sao lưu trước khi sửa/xóa** (giữ **7 ngày**), **công tắc bật/tắt** (mặc định tắt).
- Nằm trong **`mia-core`** (không tách plugin riêng). Skill và tài liệu ở `intelligence/skills/wordpress-data/`.
- Chi tiết: ADR `decisions/0006-data-api.md`.

## Chốt thêm (2026-12-03, dữ liệu mẫu)
- Được đưa **dữ liệu cào từ youpass.vn** (mẫu nhỏ, khoảng 5 đề mỗi kỹ năng) lên derival.online để thử luồng WordPress ↔ GitHub và thiết kế UI/UX.
- Đề mẫu là post `mia_test` (slug `yp-<id>`, meta `_mia_source = youpass:<id>`), trạng thái **private**. Công cụ: `youpass/to_mia.py` (trên máy chủ dự án, không nằm trong repo).
- Audio/ảnh của đề mẫu vẫn trỏ về `cms.youpass.vn`, chưa tải lên Hostinger.
