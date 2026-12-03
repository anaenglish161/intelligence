# 0004 — derival.online là nền tảng luyện thi IELTS, xây mới (không clone)

**Trạng thái:** Accepted (2026-12-03)

**Bối cảnh:** Chủ dự án muốn "sao chép y nguyên" youpass.vn. Sao chép giao diện, thương hiệu và đề thi của một sản phẩm đang hoạt động là vi phạm bản quyền và dễ bị coi là giả mạo.

**Quyết định:** Xây nền tảng luyện thi IELTS riêng với **tính năng tương tự** (4 kỹ năng, giao diện làm bài kiểu thi trên máy, chấm tự động, giải thích, sổ từ vựng). Giao diện, tên, nội dung là của derival.online. Đề do chủ dự án tự soạn.

**Hệ quả:** Cần thiết kế giao diện riêng (repo `design`) và công cụ soạn đề trong wp-admin (`mia-core`). Không scrape hay sao chép nội dung, mã nguồn, hình ảnh từ youpass.vn.
