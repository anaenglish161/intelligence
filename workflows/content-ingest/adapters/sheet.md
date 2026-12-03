# Adapter: Excel / Google Sheets mẫu

File mẫu: `../templates/sheet-template.csv` (mở bằng Excel/Sheets, lưu lại dạng CSV UTF-8 hoặc .xlsx).
Chuyển đổi: `python ../scripts/sheet_to_items.py <file.csv|file.xlsx> out/<ngày>/`.

## Cột
| Cột | Ý nghĩa |
|---|---|
| `item_key` | Mã đề (cố định). Các dòng cùng `item_key` thuộc một đề. `source` = `sheet:<item_key>` |
| `program`, `skill`, `title`, `kind`, `duration_min`, `task` | Ghi ở dòng đầu tiên của đề (các dòng sau để trống) |
| `section` | Mã phần (`p1`, `p2`…). `section_title`, `section_html` (bài đọc), `audio_url`, `transcript_html`, `image_url` ở dòng đầu của phần |
| `group` | Mã nhóm câu (`g1`…). `interaction`, `question_type`, `instructions`, `group_options` (`A=text|B=text` hoặc `TRUE|FALSE|NOT GIVEN`), `content_html` ở dòng đầu của nhóm |
| `number` | Số câu |
| `prompt` | Nội dung câu hỏi |
| `options` | Lựa chọn riêng của câu: `A=text|B=text|C=text` |
| `answer` | Đáp án (nhiều đáp án cho `multi_choice`: `A|C`) |
| `accept` | Cách viết khác được chấp nhận: `colour|color` |
| `explanation_vi` | Giải thích tiếng Việt |
| `extra_json` | (Writing/Speaking) JSON cho `extra`, ví dụ `{"guide_html": "...", "outline": [...]}` hoặc `time_limit`, `cue_card_html` cho câu Speaking |

Writing: một dòng, `interaction=essay`, `section_html` là đề bài. Speaking: mỗi câu một dòng, `interaction=speech`.
