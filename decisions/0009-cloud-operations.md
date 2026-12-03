# 0009 — Vận hành bằng một yêu cầu trên claude.ai (không cần máy desktop)

**Trạng thái:** Accepted (2026-12-03) — đã code (mia-core 0.8.0, `adapters/youpass/sync.py`, skill `content-sync`).

**Bối cảnh:** Chủ dự án muốn chỉ cần gõ một yêu cầu trên claude.ai (trình duyệt) là site tự cập nhật đề.
Mọi thứ phải nằm trong các repo (`intelligence`, `wordpress`, ...) và cài đặt cloud, không dựa vào ổ D hay phiên desktop.
Dữ liệu cào trên ổ D chỉ dùng để thử, **không** thuộc luồng vận hành. Đã có giấy phép nội dung YouPass (M1 đã giải quyết).

**Quyết định:**
1. **Hai bề mặt, một luồng nhập chung (`/ingest`).**
   - *Claude Code trên web* (claude.ai/code), môi trường cloud `mia-ops`, repo `intelligence`: việc khối lượng lớn
     (nạp hàng trăm đề qua API YouPass, chuyển đổi, kiểm tra, nạp, xuất bản, báo cáo). Có thể chạy định kỳ bằng routine.
   - *claude.ai chat + Claude in Chrome + connector Mia (MCP)*: việc cần trình duyệt đã đăng nhập YouPass
     (nội dung chỉ xem được khi đăng nhập), khối lượng nhỏ, nạp qua công cụ `mia_ingest_item`.
2. **Lấy nguồn trực tiếp, không lưu dữ liệu thô vào repo.** Đề lấy từ `api.youpass.vn` (đề công khai, không cần khoá)
   hoặc từ tab trình duyệt đã đăng nhập. WordPress là nơi giữ trạng thái: mỗi đề có `source` + hash, nên Claude hỏi site
   "đã có gì" thay vì ghi trạng thái vào repo.
3. **Khoá truy cập:** user riêng vai trò `mia_agent` + Application Password, lưu thành *network secret* của môi trường
   cloud (proxy tự gắn header cho `derival.online`, khoá không nằm trong VM, repo hay transcript). Không dùng khoá Mia Data API.
4. **Xuất bản theo yêu cầu:** mặc định Nháp; chỉ xuất bản khi chính câu yêu cầu của chủ dự án nói "xuất bản".
   Đề bị cảnh báo khi kiểm tra luôn để Nháp. (Thay cho "Nháp, admin duyệt" ở `memory/03-requirements.md`.)
5. **Một skill làm cửa vào:** `.claude/skills/content-sync/` trong `intelligence` đọc yêu cầu (nguồn, kỹ năng, số lượng,
   có xuất bản không) rồi chạy cả chuỗi. Code adapter YouPass (lấy + chuyển đổi) chuyển từ ổ D vào
   `workflows/content-ingest/adapters/youpass/`.

**Hệ quả:**
- mia-core cần thêm: `GET /ingest/sources?prefix=` (source → rev, để bỏ qua đề không đổi), cờ `publish` trong `/ingest`
  (cần quyền `mia_ingest`, ghi nhật ký), công cụ MCP `mia_publish_items`.
- Chủ dự án làm một lần: user agent + Application Password, môi trường cloud (mạng + secret), cài GitHub App cho repo.
- Thay đổi code plugin vẫn đi qua repo `wordpress` → push `main` → GitHub Actions deploy (có thể làm từ cloud; nên bật
  branch protection vì proxy không giới hạn nhánh được push).
- Chi tiết vận hành: `workflows/cloud-ops/README.md`.
