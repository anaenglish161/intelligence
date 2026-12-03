# Checklist trước khi nhập một đề

- [ ] `validate.py` báo `ok`.
- [ ] Mỗi câu tự chấm có `answer`; cách viết khác (colour/color, số/chữ) để trong `accept`.
- [ ] Số câu liên tục (Reading 1–40 trong đề full; đề lẻ có thể bắt đầu từ 14, 27…). "Choose TWO/THREE" là `multi_choice`, `answer` đủ 2/3 chữ cái.
- [ ] Ô trống trong bảng/ghi chú dùng `<span class="mia-gap" data-q="qN"></span>` và `data-q` trùng `key` câu hỏi.
- [ ] TRUE/FALSE/NOT GIVEN và YES/NO/NOT GIVEN: `interaction: select` với `options` đúng bộ chữ.
- [ ] Listening: block `audio` có `url`/`media` và `transcript_html` (chỉ hiện sau khi nộp).
- [ ] Writing: block html đề bài (+ block image cho Task 1), `extra.task`, `extra.guide_html`, `extra.outline` (dàn ý + bài mẫu).
- [ ] Speaking: mỗi câu `prompt_html`, `time_limit` (giây), Part 2 có `cue_card_html`; `samples` nếu có.
- [ ] Giải thích (`explanation.vi`) viết bằng tiếng Việt, có trích câu trong bài làm bằng chứng.
- [ ] `duration_sec` đúng (Reading 1 passage ≈ 1200, full 3600; Listening 1 part ≈ 600, full 1800).
- [ ] `source` cố định, không đổi giữa các lần nhập.
