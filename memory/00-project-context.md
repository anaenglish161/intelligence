# Bối cảnh dự án (ghi lần đầu: 2026-12-03)

## Vai trò 3 repo GitHub `anaenglish161`
| Repo | Vai trò |
|---|---|
| `design` | System design, design tokens, tài liệu kiến trúc. Hiện chưa có design. |
| `intelligence` | "Bộ não": memory, quy ước, quyết định, ngữ cảnh để AI hiểu và viết code. |
| `wordpress` | Source code WordPress, auto deploy lên `public_html/` của **derival.online** (Hostinger). Phạm vi code: plugin quản lý + theme. |
| `site` | Website 2 **miaenglish.online** (Hostinger), plugin `mia-site` + theme `mia-site-theme`, push `main` = deploy. Không SSO, không đồng bộ với derival.online. Chi tiết: `08-w2-miaenglish-site.md`. |

## Quy tắc làm việc (do chủ dự án đặt)
- Hỏi rõ mọi vấn đề để nắm phạm vi trước khi làm.
- **Không viết code cho tới khi chủ dự án cho phép.**
- Ưu tiên dựng nền tảng repo (cấu trúc, quy ước, deploy) trước khi code tính năng.
- Giao tiếp bằng tiếng Việt.
- Memory được lưu trong repo `intelligence` (thư mục `memory/`).

## Hạ tầng đã biết
- Hosting: Hostinger (header `platform: hostinger`, `server: hcdn`).
- Domain: derival.online. Ngày 2026-12-03 trang trả về **403 Forbidden**, `/wp-login.php` và `/wp-json/` 404 → WordPress chưa được cài / public_html chưa có index.
