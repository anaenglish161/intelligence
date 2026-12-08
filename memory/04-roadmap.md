# Lộ trình (cập nhật 2026-12-03)

- [x] Nền tảng 3 repo, deploy tự động
- [x] Bộ nhận diện Mia, tokens, sitemap, luồng người dùng, mô hình dữ liệu (`design`)
- [x] Theme: trang chủ thương hiệu Mia, song ngữ
- [x] Mia Data API (`mia-data/v1`) + skill `skills/wordpress-data/`
- [x] Đợt 1 — nền dữ liệu: `mia_item`, schema v2, 3 bảng, chấm trên server, lịch sử làm bài, xem lại bài (mia-core 0.6–0.7)
- [x] Đợt 2 — học viên: đăng nhập bắt buộc, tự đăng ký chờ duyệt, admin tạo lẻ/hàng loạt + phiếu, lớp, giáo viên, khoá khi sai nhiều
- [x] Đợt 3 — báo cáo (hồ sơ, lớp, dạng câu yếu, bỏ học), xuất CSV/XLSX/JSON, endpoint export/backup + Apps Script (`workflows/google-sync`)
- [x] Đợt 4 — MCP trong mia-core (18 công cụ), workflow chấm (`workflows/grading`), báo cáo (`workflows/reports`)
- [x] Đợt 5 — Ingest service + `workflows/content-ingest` (document, sheet, youpass; validate.py, ingest.py)
- [x] Đợt 6 — OAuth cho claude.ai custom connector
- [ ] Chủ dự án: tạo tài khoản học viên/giáo viên thật, cài Apps Script, tạo user Claude agent
- [x] Đợt 7 — vận hành bằng một yêu cầu trên claude.ai: `sync.py` YouPass, `/ingest/sources`, `publish`, skill `content-sync` (ADR 0009, mia-core 0.8.0)
- [ ] Chủ dự án: tạo môi trường cloud `mia-ops` với `MIA_API_KEY` (`workflows/cloud-ops/README.md`), rồi thử nạp 5 đề mỗi kỹ năng
- [ ] Kho đề thật: nạp YouPass (đã có giấy phép) qua `content-sync`
- [ ] Speaking: chuyển giọng nói thành chữ để Claude chấm được (còn mở)
- [ ] **Hạn 2027-01-14:** mia-core chấm AI mặc định `gpt-4.1`, model này bị OpenAI tắt ngày 2027-01-14 → đổi sang model gpt-6.x (W2 đã đổi, xem `08-w2-miaenglish-site.md`)
- [ ] Sổ từ vựng, tra từ, đề full mock test, thống kê nâng cao
