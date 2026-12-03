# Quy ước đặt tên

| Thứ | Quy ước | Ví dụ |
|---|---|---|
| Theme slug / text domain | `mia-theme` | |
| Plugin slug / text domain | `mia-core` | |
| PHP namespace (plugin) | `Mia\Core\<Module>` | `Mia\Core\Courses` |
| Hàm global (theme) | `mia_theme_*` | `mia_theme_deploy_info()` |
| Hook tuỳ biến | `mia_core/<module>/<event>` | `mia_core/courses/enrolled` |
| CPT / taxonomy | `mia_*` | `mia_course`, `mia_lesson` |
| Option / meta key | `mia_*` / `_mia_*` | `mia_settings`, `_mia_progress` |
| Bảng DB | `{$wpdb->prefix}mia_*` | `wp_mia_enrollments` |
| REST namespace | `mia-core/v1` | `/wp-json/mia-core/v1/status` |
| CSS class / biến | `mia-*` / `--mia-*` | `--mia-color-accent` |
