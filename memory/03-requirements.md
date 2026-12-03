# Yêu cầu đã chốt (2026-12-03)

## Sản phẩm
- Website **derival.online**: lĩnh vực **giáo dục / khoá học**.
- Ngôn ngữ: **song ngữ Việt + Anh** (code dùng chuỗi tiếng Anh + bản dịch `vi`).
- Plugin `mia-core` sẽ quản lý:
  - Khoá học và bài học
  - Học viên và tiến độ học
  - Thanh toán / đơn hàng
  (Bản hiện tại chỉ để test deploy, chưa có các tính năng này.)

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
- `public_html` chỉ có `.git` và `README.md` (do Git của Hostinger clone), **chưa cài WordPress** → web trả 403.
- Việc của chủ dự án: gỡ Git trong hPanel, xoá `.git` và `README.md`, cài WordPress bằng auto-install.
