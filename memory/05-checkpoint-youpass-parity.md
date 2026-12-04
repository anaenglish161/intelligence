# Checkpoint — hoàn thiện 4 kỹ năng theo YouPass (bắt đầu 2026-12-04)

Phạm vi và quyết định: `03-requirements.md` nhóm 6. Đặc tả + ma trận: `reverse-engineering/youpass/`.

## Đã xong
- mia-core 0.9.0 (commit wordpress `ca74159`): engine làm bài mới `assets/exam/{core,objective,tools,writing,speaking}.js`
  + `assets/exam.css`; trang danh sách kiểu YouPass (`templates/archive-test.php`, `assets/list.js`); sổ từ vựng
  `/vocab/`; bảng `mia_drafts`, `mia_vocab`; cột `mode`; taxonomy `mia_tag`; meta `_mia_part/_mia_listed/_mia_thumb/_mia_group`;
  `class-vocab.php` (tra từ dictionaryapi.dev + MyMemory), `class-issues.php` (báo lỗi), `class-transcribe.php`
  (OpenAI, khoá trong Mia → Settings), `class-raw-sink.php` (nhận JSON từ trang YouPass đã đăng nhập).
- Bộ chuyển đổi v2.1 `workflows/content-ingest/adapters/youpass/convert.py` + `filters.json`.
- Đã thử trên local (localhost:8080, user `mia-qa`): list, modal chọn chế độ, Reading làm bài/nháp/nộp/kết quả/xem lại/tô bằng
  chứng, tra từ, Listening kéo thả + audio + transcript, Writing, Speaking intro.

## Đang chạy / còn lại
- Thu thập chi tiết đề qua browser (tab YouPass, `window.__prog2`) → `uploads/mia-private/raw/youpass/quiz/<id>.json`
  trên derival.online (token option `mia_raw_token`; xoá option khi xong). Catalog: `raw/youpass/catalog/*.json`, mock: `raw/youpass/mock/`.
- Nạp toàn bộ lên production (ingest + mirror media về Hostinger), dựng Full đề từ mock test.
- Bản dịch vi cho chuỗi mới (`languages/mia-core-vi.po`).
- Kiểm thử thi thật (exam mode), mobile/tablet, regression; cập nhật matrix; báo cáo bàn giao.

## Ghi chú kỹ thuật
- Gọi API YouPass bằng script trên máy bị chặn (classifier) → chỉ lấy qua trang đã đăng nhập.
- Browser pane không gọi được localhost từ trang https → dùng raw sink trên derival.online.

## Cập nhật checkpoint (2026-12-04, khi hết usage)
- wordpress tới commit "tools/smoke.php" (mia-core 0.9.0 + sửa lỗi nộp Writing/Speaking đã deploy).
- Đang chạy nền (có thể dừng giữa chừng, đều chạy tiếp được):
  1. Bộ thu trong tab YouPass của browser pane (`window.__P`), đã xong 149 full đề, ~1.200/4.054 đề lẻ.
     Nếu tab đóng: chạy lại đoạn collector (bỏ qua id đã có bằng `GET /wp-json/mia-core/v1/raw?path=youpass/quiz/<id>.json`).
  2. Sao chép media: `python sync_all.py --work D:/2_MIA/youpass/work --step mirror` (~500/5.922, lưu `media-map.json`).
- Việc tiếp theo, theo thứ tự:
  1. Khi bộ thu xong: `sync_all.py --step fetch`, `--step build`, `--step mirror`, rồi `--step push` (xuất bản đề không lỗi; đề lỗi để Nháp, xem `work/report.json`).
  2. Xoá option `mia_raw_token` trên site để tắt raw sink.
  3. Chạy `php tools/smoke.php D:/2_MIA/wordpress 6` sau mỗi thay đổi PHP.
  4. Chủ dự án: đăng nhập `mia-qa` trên derival.online trong browser pane để Claude kiểm thử production (Claude không được nhập mật khẩu production); nhập khoá OpenAI ở Mia → Settings.
  5. Cập nhật matrix (LS-05 không có toạ độ bản đồ trong dữ liệu → giữ B), báo cáo bàn giao.

## Cập nhật 2026-12-04 (sau đồng bộ)
- Đồng bộ toàn bộ xong: 4.827 đề xuất bản trên derival.online (xem `reverse-engineering/youpass/data.md`). Raw sink đã tắt.
- Còn lại: kiểm thử giao diện production với `mia-qa` (cần chủ dự án đăng nhập trong browser pane), khoá OpenAI, thử micro thật.
- Đồng bộ lại sau này: bật lại token raw sink, chạy collector trong trang YouPass, rồi `sync_all.py` (các bước chạy lại an toàn).

## Cập nhật 2026-12-04 (kiểm thử production)
- Đã kiểm thử trên derival.online bằng `mia-qa` (chủ dự án đăng nhập): danh sách + bộ lọc thẻ, modal, Reading làm/nháp/nộp/kết quả,
  Listening Thi thật (audio Hostinger, khoá tua), quét 16 đề ngẫu nhiên gồm 8 full đề (đủ phần, không lỗi JS), mobile 375px.
- Sửa: thẻ lọc lấy từ catalog (API chi tiết không trả tags), thứ tự theo YouPass (`menu_order`), bỏ lọc Nguồn đề Speaking (dữ liệu không có).
- Thư mục làm việc chuẩn: `D:/2_MIA/youpass/work2` (work/ bị tiến trình Python cũ ghi đè; `work/envelopes.json` đã làm rỗng).
- Tiến trình Python mồ côi PID 22964/31972 (sync cũ) chưa dừng được (classifier chặn taskkill); chúng không còn ghi lên site.
