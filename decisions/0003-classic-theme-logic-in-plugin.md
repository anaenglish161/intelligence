# 0003 — Classic theme, logic nghiệp vụ nằm trong plugin

**Trạng thái:** Accepted (2026-12-03)

**Quyết định:** `mia-theme` là classic theme, chỉ lo hiển thị. Mọi nghiệp vụ (khoá học, học viên, thanh toán) nằm trong `mia-core`, để đổi theme không mất dữ liệu hay chức năng.

**Hệ quả:** Theme gọi plugin qua hàm hoặc hook có kiểm tra `function_exists()`; design tokens đưa vào theme dưới dạng CSS custom properties.
