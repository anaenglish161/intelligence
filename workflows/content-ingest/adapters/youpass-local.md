# Adapter: dữ liệu YouPass đã cào (CHỈ local / thử nghiệm)

**Trạng thái:** quyết định M1 (giấy phép nội dung YouPass) **chưa chốt**. Adapter này chỉ dùng để thử luồng
và thiết kế UI trên WordPress local hoặc vài đề mẫu đã thống nhất; không dùng để nạp kho đề cho học viên thật.

- Dữ liệu cào: `D:\2_MIA\youpass\data\<skill>\<id>.json` trên máy chủ dự án (không nằm trong repo).
- Chuyển đổi: `python D:\2_MIA\youpass\to_mia.py --per-skill 5` (hoặc `--ids 14038 13847`) → `youpass/data/mia_sample/`.
- Nạp: `python workflows/content-ingest/scripts/ingest.py D:\2_MIA\youpass\data\mia_sample --site http://localhost:8080`.
- `source` = `youpass:<id>`. Media giữ URL gốc `cms.youpass.vn` (không chép lên Hostinger).
