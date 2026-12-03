# 0002 — Deploy bằng GitHub Actions qua SSH + rsync

**Trạng thái:** Accepted (2026-12-03)

**Bối cảnh:** Hostinger có tính năng Git riêng (clone repo vào `public_html`), nhưng nó clone cả repo vào gốc, xung đột với ADR 0001.

**Quyết định:** Chỉ dùng `.github/workflows/deploy.yml`: push `main` → `php -l` → rsync `--delete` từng thư mục trong `DEPLOY_DIRS` → kích hoạt bằng WP-CLI → health check `deploy.json` khớp commit. Tắt Git của Hostinger.

**Hệ quả:** Thêm theme/plugin riêng mới thì phải thêm vào `DEPLOY_DIRS`. `--delete` chỉ có tác dụng trong các thư mục đó. Chưa có rollback tự động: rollback bằng revert commit.
