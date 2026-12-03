# 0005 — Ngôn ngữ giao diện xác định bằng URL (`?lang=en`)

**Trạng thái:** Accepted (2026-12-03), có thể thay bằng Polylang/WPML khi cần dịch cả nội dung.

**Bối cảnh:** Site song ngữ vi/en ngay từ đầu. Hostinger có cache trang (hCDN/LiteSpeed). Nếu chọn ngôn ngữ bằng cookie, cache có thể trả nhầm ngôn ngữ.

**Quyết định:** `mia-core` (`includes/class-i18n.php`): không có `lang` = `vi` (mặc định), `?lang=en` = `en_US`. Lọc `determine_locale` (chỉ front-end), lọc `home_url` để giữ `?lang=en` trên link nội bộ. Chuỗi giao diện viết tiếng Anh, bản dịch `vi.po`; `.mo` biên dịch trong CI bằng `tools/compile-mo.py`.

**Hệ quả:** Không cần plugin dịch bên thứ ba. URL tiếng Anh có query string (SEO kém hơn `/en/`). Nội dung đề thi bằng tiếng Anh; phần giải thích lưu 2 ngôn ngữ trong dữ liệu đề.
