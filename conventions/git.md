# Quy ước Git

- Nhánh chính: `main`. Push vào `main` của `wordpress` = deploy production.
- AI được phép push thẳng vào `main` (chủ dự án đồng ý ngày 2026-12-03).
- Commit message: dòng đầu dạng mệnh lệnh, tiếng Anh, ≤ 72 ký tự; phần thân giải thích "vì sao" nếu cần.
- Không commit: secrets, `wp-config.php`, `.env*`, `uploads/`, WordPress core, `deploy.json` (file sinh ra khi deploy).
- Thay đổi lớn: ghi ADR vào `intelligence/decisions/` trong cùng đợt.
