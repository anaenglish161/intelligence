---
name: content-sync
description: Nạp/đồng bộ đề vào derival.online từ một câu yêu cầu ("nạp 200 đề Reading YouPass", "đồng bộ YouPass", "nạp đề id 14038, xuất bản luôn", "nạp file đề trong Drive"). Dùng khi chủ dự án muốn đưa đề lên site.
---

# content-sync — một yêu cầu → đề lên site

Thiết kế: `decisions/0009-cloud-operations.md`, `workflows/cloud-ops/README.md`. Chạy được trên claude.ai/code (môi trường `mia-ops`)
và trên máy local.

## 1. Đọc yêu cầu thành tham số
| Trong câu | Tham số |
|---|---|
| kỹ năng (Reading/Listening/Writing/Speaking) | `--skill reading` … (không nói → mọi kỹ năng) |
| "200 đề", "vài đề" | `--limit 200` (không nói số → hỏi lại; "tất cả", "đồng bộ" → `--all`) |
| id cụ thể | `--ids 14038 13847` |
| **link YouPass** (trang danh sách có bộ lọc, hoặc trang một đề) | `--url "<link>"` (lặp được). Ví dụ `luyen-thi/ielts/writing?task=1` → Writing Task 1; `practice/reading/14038` → đề 14038 |
| "Task 1/2" (Writing), "Part 1/2/3" (Speaking) | `--task 1`, `--part 2` |
| **"xuất bản"**, "publish", "cho học viên làm luôn" | `--publish` — **chỉ** khi câu yêu cầu của chủ dự án nói rõ. Không tự thêm. |

Yêu cầu không rõ nguồn (tài liệu, Excel, Sheets) → dùng `workflows/content-ingest/README.md` và adapter tương ứng, bỏ qua bước 2.

## 2. Chạy (YouPass)
```bash
cd workflows/content-ingest/adapters/youpass
python sync.py --skill reading --limit 5 --dry-run     # luôn thử trước khi chạy lớn (> 50 đề)
python sync.py --skill reading --limit 200 [--publish]
```
- Site: `$MIA_SITE` (mặc định `https://derival.online`). Khoá: biến `MIA_API_KEY` (có sẵn trong môi trường `mia-ops`). **Không in, không lưu khoá.**
- Đợt lớn: chạy nền, theo dõi dòng `==` cuối. Chạy lại an toàn: site nhớ `source` + `source_rev`, chỉ nạp phần mới/đổi.
- Lỗi `Host not allowed` / 403 từ proxy → môi trường thiếu domain, xem "Cài đặt một lần" trong `workflows/cloud-ops/README.md`.
- 401 `mia_login_required` → khoá sai/hết hạn: báo chủ dự án kiểm tra `MIA_API_KEY` của môi trường, không thử cách khác.

## 3. Báo cáo (tiếng Việt, ngắn)
- Dòng tổng `created / updated / unchanged / skipped / invalid / failed`.
- Số đề **Nháp chờ duyệt** + link wp-admin (dòng `drafts waiting for review`), hoặc số đề đã xuất bản.
- `skipped` = đề YouPass không có đáp án/câu hỏi (không nạp được); `invalid` / `failed` → liệt kê id và lý do.
- Xuất bản sau (khi chủ dự án nói): `python -c` gọi `post(site, "ingest/publish", {"item_ids": [...]})` từ `scripts/ingest.py`,
  hoặc công cụ MCP `mia_publish_items`.

Không commit dữ liệu thô hay file phong bì vào repo (dùng `--out` vào thư mục tạm nếu cần xem).
