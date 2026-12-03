# Adapter: YouPass

**Giấy phép:** đã có (2026-12-03). Vận hành: `adapters/youpass/sync.py`, gọi qua skill `content-sync` (ADR 0009).

- Nguồn: API công khai `api.youpass.vn` (danh sách + chi tiết đề) và trang `youpass.vn/practice/...` (bài đọc/transcript).
  Đề chỉ xem được khi đăng nhập: claude.ai chat + Claude in Chrome + connector Mia (`workflows/cloud-ops/README.md`).
- Chuyển đổi: `adapters/youpass/convert.py` (YouPass JSON → phong bì v2). `source` = `youpass:<id>`,
  `source_rev` = `date_updated` của YouPass → lần sau chỉ nạp đề mới/đổi.
- Media giữ URL gốc `cms.youpass.vn` (không chép lên Hostinger).
- Dữ liệu cào trên ổ D (`D:\2_MIA\youpass`) chỉ để thử, không thuộc luồng vận hành.

## Link YouPass → bộ lọc (`sync.py --url`)
Chủ dự án chỉ cần dán link trang YouPass đang xem:

| Link | Ý nghĩa | Trường trong API |
|---|---|---|
| `youpass.vn/practice/<skill>/<id>` | một đề | `id` |
| `youpass.vn/luyen-thi/ielts/<skill>` | mọi đề của kỹ năng | `type` (1,9 Reading · 2,10 Listening · 3,7 Writing · 4,8 Speaking) |
| `...?task=1` / `task=2` | Writing Task 1/2 | `writing_task_type` |
| `...?part=1..3` | Speaking Part 1/2/3 | `speaking_part_type` |

`quiz_type`, `status` (chưa làm/đã làm) là bộ lọc theo tài khoản người xem, bị bỏ qua. Đề full (mock test) có `mock_test_id`.

## Nội dung PRO
API công khai trả rỗng phần giải thích Listening, bài mẫu Writing/Speaking (đã kiểm tra 2026-12-03).
Phần này chỉ có khi đăng nhập tài khoản PRO; chủ dự án xác nhận giấy phép gồm cả PRO (2026-12-03).
Lấy bằng phiên đã đăng nhập: claude.ai chat + Claude in Chrome + connector Mia, hoặc phiên Claude Code chạy trên máy có Chrome đã đăng nhập.
