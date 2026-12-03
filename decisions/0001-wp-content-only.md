# 0001 — Repo wordpress chỉ chứa wp-content

**Trạng thái:** Accepted (2026-12-03)

**Bối cảnh:** Có thể đưa toàn bộ `public_html` (core ~3.000 file) vào repo, hoặc chỉ code riêng.

**Quyết định:** Repo chỉ chứa `wp-content/themes/mia-theme` và `wp-content/plugins/mia-core`. Core, `wp-config.php`, uploads, plugin bên thứ ba do Hostinger / wp-admin quản lý.

**Hệ quả:** Repo nhẹ, core tự cập nhật không xung đột. Plugin bên thứ ba không được version hoá; nếu cần thì ghi danh sách vào memory.
