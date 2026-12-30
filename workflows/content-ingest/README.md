# Workflow: nhập nội dung (đề thi) vào WordPress

Dùng cho phiên Claude chạy local hoặc trên cloud. Mọi nguồn đi qua **một cửa** của plugin `mia-core`:
`POST /wp-json/mia-core/v1/ingest` (hoặc công cụ MCP `mia_ingest_item`). Server tự kiểm tra schema,
không tạo trùng (khoá `source`), giữ phiên bản cũ nếu đề đã có người làm, và **không bao giờ tự xuất bản**.

Mô hình dữ liệu: repo `design`, `docs/architecture/data-model.md` (schema v2).

## 1. Envelope: mỗi đề một file JSON
```json
{
  "source": "sheet:ielts-r-001",
  "title": "Reading – The history of glass",
  "skill": "reading",
  "program": "academic",
  "kind": "practice",
  "duration_sec": 1200,
  "task": "",
  "content": { "schema_version": 2, "sections": [ … ], "extra": { } }
}
```
| Trường | Quy tắc |
|---|---|
| `source` | `<nguồn>:<mã>`, chỉ `a-z0-9_-` trước dấu `:`. Giữ **cố định** cho cùng một đề, để lần sau cập nhật đúng đề đó |
| `skill` | `reading` / `listening` / `writing` / `speaking` / `vocabulary` / `grammar` (hai kỹ năng cuối: điểm thô, không band) |
| `program` | slug trong taxonomy `mia_program`: `academic`, `general` (thêm chương trình mới trong wp-admin trước) |
| `kind` | `practice` (từng phần) hoặc `full` (mock test) |
| `task` | Writing `1`/`2`, Speaking `1`/`2`/`3` (dùng cho bộ lọc Task/Part) |

Kiểu tương tác (`groups[].interaction`): `choice` (1 đáp án, có `options`), `multi_choice` (chọn N, `answer`
có N phần tử, chiếm N số câu), `select` (chọn từ `group.options`: A–H, TRUE/FALSE/NOT GIVEN…), `gap` (gõ chữ;
`answer` + `accept` cho cách viết khác, `"a/b"` cũng được), `essay`, `speech`.
Ô trống nằm trong văn bản: `content_html` chứa `<span class="mia-gap" data-q="q5"></span>`.

## 2. Các bước một lần chạy
1. Đọc `CLAUDE.md`, `memory/03-requirements.md` của repo này và file này.
2. **Lấy quyền truy cập** (không ghi ra file, không in ra màn hình):
   - Phiên cloud: `request_credential` cho host `derival.online`, header `Authorization`, giá trị
     `Basic <base64(user:application-password)>` của user role **Claude agent**. Script tự gửi không kèm header; proxy thêm vào.
   - Máy cục bộ: biến môi trường `MIA_WP_USER` + `MIA_WP_APP_PASSWORD` (hoặc `MIA_BEARER`).
3. Chạy adapter phù hợp (mục 3) → thư mục `out/<ngày>/` chứa các envelope.
4. `python scripts/validate.py out/<ngày>/*.json` → sửa đến khi hết lỗi. Xem `checklist.md`.
5. Media (ảnh, audio): tải lên trước bằng MCP `mia_upload_media` (url hoặc base64) hoặc
   `POST /wp-json/mia-core/v1/ingest/media` → dùng `{"type":"audio","media":<id>,"url":"<url>"}` trong block.
6. `python scripts/ingest.py out/<ngày> --site https://derival.online`.
7. Kiểm tra: mở 1–2 link `preview` trong kết quả (cần đăng nhập admin), đếm số câu.
8. Báo cáo cho chủ dự án: số đề `created / updated / unchanged / invalid / failed`, danh sách đề **Nháp chờ duyệt**,
   và đề đã xuất bản bị cập nhật (cột "Source changed — review" trong wp-admin → Tests).

## 3. Adapter
| Adapter | Khi nào | Tài liệu |
|---|---|---|
| Tài liệu (PDF/Word/ảnh) | Đề tự soạn, sách đã mua bản quyền | `adapters/document.md` |
| Excel / Google Sheets mẫu | Giáo viên soạn hàng loạt | `adapters/sheet.md`, `templates/sheet-template.csv`, `scripts/sheet_to_items.py` |
| YouPass (API, có giấy phép) | Vận hành: `adapters/youpass/sync.py`, skill `content-sync` | `adapters/youpass.md` |
| YouPass Dictation + Shadowing (có giấy phép) | Bài nghe – chép, nói đuổi (skill `dictation`/`shadowing`); tab YouPass đã đăng nhập + MCP `mia_raw_ticket` / `mia_import_drills` | `adapters/youpass-drills.md` |
| Edmicro (có giấy phép, dữ liệu trên máy chủ dự án) | Nguồn thứ hai; học viên chỉ thấy khi được giao (D-62) | `adapters/edmicro.md` |

## 4. Không làm
- Không xuất bản thay admin. Không xoá đề (xoá trong wp-admin).
- Không nhập nội dung có bản quyền khi chưa có giấy phép (xem `memory/03-requirements.md`).
- Không lưu key/mật khẩu vào repo, file kết quả hay log.
