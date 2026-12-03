# Adapter: YouPass

**Giấy phép:** đã có (2026-12-03). Vận hành: `adapters/youpass/sync.py`, gọi qua skill `content-sync` (ADR 0009).

- Nguồn: API công khai `api.youpass.vn` (danh sách + chi tiết đề) và trang `youpass.vn/practice/...` (bài đọc/transcript).
  Đề chỉ xem được khi đăng nhập: claude.ai chat + Claude in Chrome + connector Mia (`workflows/cloud-ops/README.md`).
- Chuyển đổi: `adapters/youpass/convert.py` (YouPass JSON → phong bì v2). `source` = `youpass:<id>`,
  `source_rev` = `date_updated` của YouPass → lần sau chỉ nạp đề mới/đổi.
- Media giữ URL gốc `cms.youpass.vn` (không chép lên Hostinger).
- Dữ liệu cào trên ổ D (`D:\2_MIA\youpass`) chỉ để thử, không thuộc luồng vận hành.
