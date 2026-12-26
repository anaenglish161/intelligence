# Workflow: kết nối Claude với WordPress qua MCP

Máy chủ MCP nằm trong plugin `mia-core` (không cần plugin bên thứ ba):
**`https://derival.online/wp-json/mia-core/v1/mcp`** (Streamable HTTP, trả JSON).

## 1. Claude Code / app desktop / phiên cloud: Application Password
1. wp-admin → Thành viên → Thêm mới: tên `claude-code` (hoặc `claude-cloud`), vai trò **Claude agent**,
   email bất kỳ (ví dụ `claude-code@agents.invalid`).
2. Mở user vừa tạo → mục **Application Passwords** → đặt tên "Claude Code" → **Add** → chép mật khẩu (chỉ hiện một lần).
3. Thêm vào Claude Code (chạy trong PowerShell, thay `<user>`, `<app-password>`):
   ```
   claude mcp add --transport http mia https://derival.online/wp-json/mia-core/v1/mcp --header "Authorization: Basic <base64 của user:app-password>"
   ```
   Lấy chuỗi base64: `[Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("<user>:<app-password>"))`.
4. Phiên cloud: lưu header `Authorization: Basic …` bằng `request_credential` cho host `derival.online`.
Mỗi nơi một user riêng → thu hồi từng nơi bằng cách xoá Application Password của user đó.

## 2. claude.ai (web / điện thoại): OAuth
1. claude.ai → Settings → Connectors → **Add custom connector** → URL ở trên.
2. Claude mở trang đăng nhập của derival.online → đăng nhập bằng tài khoản **admin hoặc giáo viên** → **Allow**.
3. Token tự gia hạn (refresh 30 ngày). Ngắt toàn bộ: wp-admin → Mia → Cài đặt → "Disconnect all claude.ai connectors".
Quyền của Claude = quyền của người bấm Allow (giáo viên thấy mọi học viên, D-56).

## 3. Công cụ
| Đọc | Ghi |
|---|---|
| `mia_list_students`, `mia_get_student`, `mia_list_attempts`, `mia_get_attempt`, `mia_class_overview`, `mia_weak_types`, `mia_inactive_students`, `mia_grading_queue`, `mia_list_items`, `mia_get_item` | `mia_save_review_draft` (ngừng dùng, D-59), `mia_save_report`, `mia_ingest_item`, `mia_publish_items`, `mia_upload_media`, `mia_create_student`, `mia_update_student` |

- Không có công cụ xoá. Mọi lệnh ghi có nhật ký (bảng `wp_mia_data_log`, cột method = `MCP`).
- Mật khẩu trả về từ `mia_create_student` / `reset_password` chỉ đưa cho admin, không lưu đi đâu khác.
- Hồ sơ học viên là dữ liệu cá nhân (họ tên, ngày sinh, giới tính): chỉ dùng cho việc dạy học.

## 4. Workflow liên quan
- Chấm bài: `../grading/README.md` (ngừng dùng, D-59)
- Báo cáo học viên: `../reports/README.md`
- Nhập đề: `../content-ingest/README.md`
