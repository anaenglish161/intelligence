# Architecture Decision Records

Mỗi quyết định một file `NNNN-tieu-de.md`, gồm: Bối cảnh, Quyết định, Hệ quả, Trạng thái.

| # | Quyết định | Trạng thái |
|---|---|---|
| 0001 | Repo wordpress chỉ chứa wp-content | Accepted |
| 0002 | Deploy bằng GitHub Actions SSH + rsync | Accepted |
| 0003 | Classic theme + logic trong plugin | Accepted |
| 0005 | Ngôn ngữ giao diện xác định bằng URL | Accepted |
| 0006 | Mia Data API: REST API toàn quyền dữ liệu, xác thực bằng API key | Accepted |
| 0007 | Mô hình nội dung chung (mia_item, schema v2, 3 bảng) | Accepted |
| 0008 | Máy chủ MCP + OAuth trong mia-core | Accepted |
| 0009 | Vận hành bằng một yêu cầu trên claude.ai | Accepted |
| 0010 | W2 (miaenglish.online): AI chỉ dùng OpenAI, Codex mặc định | Accepted |
| 0011 | Design system v1: token DTCG ba tầng, build không phụ thuộc, dùng chung hai site | Accepted |
| 0012 | Design system v2: chất liệu claymorphism theo ảnh mẫu, giữ màu Mia | Accepted |
| 0013 | Dictation + Shadowing là drill trong mô hình chung, nạp YouPass qua raw sink + vé ngắn hạn | Accepted |
| 0014 | Lớp motion/feel và vòng lặp nâng cấp giao diện | Accepted |
| 0015 | Chấm AI Writing/Speaking theo cách mới + đối chiếu định kỳ với YouPass | Accepted |
| 0016 | Luồng tư duy cho vá lỗi, phát triển, nâng cấp: skill `work-loop` | Proposed |
