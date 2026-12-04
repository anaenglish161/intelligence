# Dữ liệu YouPass → Mia

## Nguồn và quyền
- Giấy phép nội dung YouPass, gồm cả PRO và media (memory nhóm 5–6). Thu qua trang đã đăng nhập (browser pane), ~1–2 yêu cầu/giây,
  chỉ gọi các API mà trang tự gọi. Không gọi API YouPass từ script trên máy.
- API quan sát được: `GET /v1/quizzes?…&quiz_types=3` (danh sách bài lẻ), `GET /v1/quizzes/<id>?included_vocabs=true` (chi tiết,
  có cây `vocabs`: đoạn → câu, Listening có `meta.from/to/speaker`), `GET /v1/mock-test?skill_id=` (bộ full đề),
  `GET /v1/mock-test/<id>` (`quizzes.full` = bài gộp 40 câu), `GET /v1/tag-positions` (bộ lọc).

## Luồng (workflows/content-ingest/adapters/youpass/)
1. Trang YouPass → `POST derival.online/wp-json/mia-core/v1/raw` (token `mia_raw_token`) → `uploads/mia-private/raw/youpass/`.
2. `sync_all.py --step fetch` tải về `youpass/work/raw/`.
3. `--step build`: `convert.py` → phong bì ingest v2.1 + `problems()` (kiểm tra chất lượng).
4. `--step mirror`: `POST /mia-core/v1/ingest/media` (máy chủ tự tải, chống trùng theo SHA-1 / URL gốc) → `media-map.json`.
   File 404 ở nguồn bị bỏ (Speaking đọc câu hỏi bằng giọng máy thay thế).
5. `--step push`: `POST /mia-core/v1/ingest`; đề không lỗi được xuất bản, đề lỗi để Nháp (`work/report.json`).
   Chạy lại an toàn: nguồn `youpass:<id>` + `source_rev` (ngày cập nhật YouPass), hash nội dung.

## Ánh xạ chính
| YouPass | Mia |
|---|---|
| quiz `type` 1/9, 2/10, 3/7, 4/8 | `mia_skill` reading / listening / writing / speaking |
| `quiz_type` 3 (bài lẻ) | `_mia_listed = 1` |
| mock test `quizzes.full` | `_mia_kind = full`, `_mia_group` = tên bộ, `menu_order` = thứ tự |
| `tags[].code` | taxonomy `mia_tag` (bộ lọc: Passage/Section/Task, Nguồn đề, Loại câu hỏi, Dạng đề) |
| part `passage`, `writing_task_type`, `speaking_part_type` | `_mia_part` |
| `vocabs` (đoạn/câu) | block `passage.paras` (Reading) / `audio.transcript` (Listening) |
| `locate_info.paragraph_ranges`, `time_ranges` | `question.evidence.ranges/time` |
| `explain` | `question.explanation.vi` |
| `instruction`, `writing_logical_frame` | `extra.guide_html`, `extra.outline` |
| `sample_answers`, `audio_url`, `time_limit` | `question.samples`, `question.audio`, `question.time_limit` |

## Kiểm tra chất lượng (`convert.problems` + push)
Thiếu tiêu đề / câu hỏi / đáp án, trùng số câu, bài đọc < 400 ký tự, thiếu audio Listening, đề Writing trống,
câu Speaking trống, media chưa chép được. Đề có lỗi → Nháp, kèm lý do trong báo cáo.

## Thống kê
Xem mục cuối (cập nhật sau mỗi lần đồng bộ).

### 2026-12-04 — đồng bộ toàn bộ lần đầu
| Kỹ năng | Bài lẻ (xuất bản) | Full đề (xuất bản) |
|---|---|---|
| Reading | 556 | 76 |
| Listening | 731 | 73 |
| Writing | 904 | — |
| Speaking | 2.498 | — |
- Phong bì: 4.855; xuất bản 4.827; bị từ chối 28 (đề định dạng cũ trùng số câu ở nguồn, thiếu câu hỏi/audio/tiêu đề).
- Media chép về Hostinger: 3.425 file (ảnh thẻ, audio Listening, ảnh Writing, ảnh trong đề). 2.497 audio giám khảo Speaking
  trả 404 ở nguồn → bỏ khỏi đề, giao diện đọc câu hỏi bằng giọng máy. 1 file lỗi chuyển hướng 307.
- Raw sink đã tắt (xoá option `mia_raw_token`).
