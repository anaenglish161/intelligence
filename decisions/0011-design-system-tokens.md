# 0011 — Design system v1: token DTCG ba tầng, build không phụ thuộc, dùng chung cho hai site

**Trạng thái:** Accepted (2026-12-08) — đã áp dụng (design 1.0.0, mia-theme 0.3.0, mia-core, mia-site).

**Bối cảnh:** Chủ dự án giao `MIA_MASTER_PROMPT.md` (Premium Claymorphism, DTCG, WCAG 2.2 AA, cổng chống "AI slop") và yêu cầu redesign toàn bộ `wordpress` và `site` theo repo `design`. Trước đó mỗi CSS tự đặt biến riêng (`--mx-*`, `--mias-*`, `--mia-a-*`) kèm màu cứng, font tải từ Google, token chỉ là một file `base.tokens.json` không được build.

**Quyết định:**
1. **Nguồn sự thật = `design/tokens/*.tokens.json`** theo W3C DTCG, ba tầng: primitive (giá trị thô) → semantic (vai trò) → component (thành phần). Chế độ `compact` (console) và `eye-care` (đề thi) là file ghi đè riêng.
2. **Build bằng một script Node không phụ thuộc** (`design/tools/build.mjs`): kiểm tra tên/kiểu/alias/vòng/đơn vị và 70 cặp tương phản AA, sinh `tokens.css`, `theme.json`, DTCG đã resolve, tài liệu; `--sync` chép sang repo nhận, `--check` phát hiện lệch. Repo nhận **commit file sinh ra** (deploy rsync không chạy Node).
3. **Chế độ được sinh bằng cách khai báo lại mọi token phụ thuộc** trong selector chế độ (vì `var()` resolve tại nơi khai báo).
4. **Tên cũ giữ lại bằng alias sinh tự động**: `--mia-a-*` của console (JS đọc tên này). `--mx-*` trong `exam.css` trở thành token thành phần cục bộ trỏ về `--mia-*`. `--mias-*` bị bỏ.
5. **Font tự host** (Open Sans + Lora, subset vietnamese/latin-ext/latin, OFL), cùng handle `mia-fonts`/`mia-tokens` ở theme và plugin để không tải hai lần.
6. **Lint tuân thủ** (`design/tools/lint-consumers.mjs`): CSS viết tay không được có màu thô, token không tồn tại, `--mias-*`, Google Fonts; ngoại lệ ghi lý do trong script.

**Hệ quả:**
- Đổi màu/khoảng cách: sửa JSON ở `design`, chạy build `--sync`, commit 3 repo. Không sửa tay `tokens.css` ở repo nhận.
- Hai site có cùng ngôn ngữ thị giác nhưng vẫn độc lập dữ liệu (không SSO, không đồng bộ).
- Đổi tên token là thay đổi phá vỡ: tăng `version` trong `build.config.json`.
- Chi tiết, decision log D-01…D-10 và kết quả audit: `design/DESIGN.md`. Quá trình làm và tư duy: `memory/09-design-system-v1.md`.
