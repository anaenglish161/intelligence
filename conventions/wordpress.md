# Quy ước code WordPress

## Chung
- PHP 8.3, `declare( strict_types = 1 );` ở mọi file PHP có logic.
- Theo **WordPress Coding Standards** (tab, khoảng trắng trong ngoặc, Yoda conditions).
- Mọi file PHP bắt đầu bằng `defined( 'ABSPATH' ) || exit;`.
- Escape khi xuất (`esc_html`, `esc_attr`, `esc_url`, `wp_kses_post`); sanitize khi nhận; kiểm tra nonce và `current_user_can` cho mọi action ghi dữ liệu.
- Chuỗi hiển thị viết **tiếng Anh**, bọc trong `__()` / `esc_html_e()` với text domain đúng; bản dịch tiếng Việt nằm trong `languages/` (`vi.po` / `vi.mo`).
- Mỗi thư mục có `index.php` "Silence is golden".

## Plugin `mia-core`
- Namespace `Mia\Core`; class `final`, một class một file `includes/class-<tên>.php`.
- Hằng: `Mia\Core\VERSION`, `FILE`, `DIR`.
- Hook đăng ký trong `Plugin::boot()` (hoặc `boot()` của từng module).
- REST namespace: `mia-core/v1`.
- Option, meta, CPT, bảng DB: tiền tố `mia_`.

## Theme `mia-theme` (classic)
- Hàm global tiền tố `mia_theme_`, hằng `MIA_THEME_*`.
- Logic nằm trong `inc/`, template ở thư mục gốc theo template hierarchy.
- Theme **chỉ hiển thị**, logic nghiệp vụ (khoá học, học viên, đơn hàng) nằm trong `mia-core`. Theme kiểm tra `function_exists()` trước khi gọi plugin.
- CSS dùng biến `--mia-*`, sau này sinh từ design tokens của repo `design`.

## Kiểm tra trước khi push
- `find wp-content -name '*.php' -print0 | xargs -0 -n1 php -l`
