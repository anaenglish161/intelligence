# Vận hành từ claude.ai (không cần máy desktop)

Quyết định: `decisions/0009-cloud-operations.md`. Trạng thái: **đã code, chạy thử local đạt** (mia-core 0.8.0); chờ cài đặt môi trường cloud để chạy thật.

## Cách dùng hằng ngày

Mở **claude.ai/code** → chọn môi trường `mia-ops` → repo `intelligence` → gõ một câu, ví dụ:

| Yêu cầu | Claude làm |
|---|---|
| `Nạp 200 đề Reading mới nhất từ YouPass` | lấy → chuyển đổi → kiểm tra → nạp Nháp → báo cáo |
| `Nạp đề Listening YouPass id 14038, 13847, xuất bản luôn` | như trên + xuất bản đề hợp lệ |
| `Đồng bộ YouPass: nạp mọi đề mới/đổi kể từ lần trước` | so hash với site, chỉ nạp phần khác |
| `Nạp file đề trong Google Drive thư mục X` | adapter `document` / `sheet` |

Việc cần trình duyệt đã đăng nhập YouPass: mở **claude.ai** (chat) có bật **Claude in Chrome** và connector **Mia**,
gõ ví dụ `Lấy đề đang mở ở tab YouPass và nạp vào Mia`. Claude đọc trang bằng phiên đăng nhập của bạn, chuyển đổi,
gọi `mia_ingest_item`. Dùng cho vài đề một lần; khối lượng lớn dùng claude.ai/code.

Chạy định kỳ (tuỳ chọn): tạo routine trên cùng môi trường `mia-ops`, prompt `Đồng bộ YouPass, chỉ nạp Nháp, báo cáo`.

## Luồng của skill `content-sync`

```
yêu cầu ──► phân tích: nguồn, kỹ năng, số lượng/id, publish?
         ──► GET  /mia-core/v1/ingest/sources?prefix=youpass:     (site đã có gì: source → hash)
         ──► adapters/youpass/fetch.py   api.youpass.vn → JSON thô (thư mục tạm, không commit)
         ──► adapters/youpass/convert.py JSON thô → phong bì v2
         ──► scripts/validate.py         lỗi → bỏ qua + ghi vào báo cáo
         ──► scripts/ingest.py           POST /ingest (bỏ qua hash trùng), publish chỉ khi yêu cầu nói vậy
         ──► báo cáo: created / updated / unchanged / invalid / failed, link Nháp chờ duyệt
```

Trạng thái nằm trên site (source + hash), nên chạy lại bao nhiêu lần cũng an toàn; phiên cloud không cần nhớ gì.

## Cài đặt một lần (chủ dự án làm)

1. **User cho Claude:** wp-admin → Users → Add New, vai trò **Mia Agent**, tên `claude-agent`.
   Hồ sơ user → Application Passwords → tạo `cloud-ops` → giữ lại mật khẩu (chỉ hiện một lần).
2. **GitHub:** cài Claude GitHub App cho `anaenglish161/intelligence` (và `wordpress` nếu muốn sửa code từ cloud).
   Bật branch protection cho `main` của `wordpress` nếu muốn mọi thay đổi code đi qua PR.
3. **Môi trường cloud** (claude.ai/code → Environments → New), tên `mia-ops`:
   - Network: **Limited**, giữ "Allow package managers", thêm:
     `derival.online`, `www.derival.online`, `api.youpass.vn`, `youpass.vn`, `cms.youpass.vn`
   - Network secret cho host `derival.online`: header `Authorization` = `Basic <base64 của claude-agent:mật-khẩu-ứng-dụng>`.
   - Biến môi trường (không bí mật): `MIA_SITE=https://derival.online`
   - Không cần setup script (Python 3 có sẵn, script chỉ dùng thư viện chuẩn).
4. **claude.ai chat:** Settings → Connectors → thêm `https://derival.online/wp-json/mia-core/v1/mcp` (OAuth, bấm Cho phép);
   cài extension Claude in Chrome và đăng nhập YouPass trên Chrome đó.

Thu hồi: xoá Application Password `cloud-ops` (cloud) hoặc mục OAuth trong Mia → Cài đặt (claude.ai).

## Đã xây

| # | Repo | Việc |
|---|---|---|
| 1 | wordpress | `GET /ingest/sources?prefix=` → `{source: {id, status, rev}}`; cờ `publish` trong `/ingest` (quyền `mia_ingest`, nhật ký); MCP `mia_publish_items` |
| 2 | intelligence | `adapters/youpass/fetch.py` (từ `youpass/scrape.py`, chỉ API công khai) và `convert.py` (từ `to_mia.py`, chế độ đầy đủ, không chọn mẫu) |
| 3 | intelligence | `ingest.py`: `--publish`, `post(..., method="GET")`; không có biến khoá thì để proxy gắn header |
| 4 | intelligence | `.claude/skills/content-sync/SKILL.md` + cập nhật `CLAUDE.md`, `adapters/youpass.md` |
| 5 | — | **Còn lại:** thử một phiên claude.ai/code nạp 5 đề mỗi kỹ năng, rồi một đợt lớn |

## Còn mở

- Media (ảnh, audio) giữ link `cms.youpass.vn` hay chép về Hostinger? Mặc định giữ link (nhẹ cho Hostinger); đổi khi
  YouPass yêu cầu hoặc link hay chết.
- Nạp hàng nghìn đề: mỗi đề một request; nếu Hostinger chặn tốc độ thì thêm `POST /ingest/batch`.
