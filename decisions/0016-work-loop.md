# ADR 0016 — Luồng tư duy cho vá lỗi, phát triển, nâng cấp: skill `work-loop`

- Trạng thái: Chấp nhận, chủ dự án cho gộp 2026-12-26 (D-61)
- Liên quan: ADR 0014 (vòng chấm mù), ADR 0015, `memory/15`, `memory/17`, `workflows/bug-fix/`

## Bối cảnh
Chủ dự án có prompt "Vòng lặp tư duy: nghiên cứu, phản biện, làm, kiểm, chấm" và muốn hấp thụ **luồng tư duy và các bước**, dùng cho cả phát triển,
vá lỗi và nâng cấp, tốt dần theo thời gian. Các con số (9 điểm, 10 vòng) được phép bỏ.

Bằng chứng từ dự án:
- **16 bug report đợt 2026-12-19:** 4 cùng gốc chữ/link YouPass (#3, #6, #7, #16), 3 do dữ liệu hoặc hiểu sai nguồn (#5, #9, #12), 2 do luật số từ (#10, #15),
  6 là yêu cầu mới hoặc đổi chính sách, 1 không đủ thông tin.
- **Có tiêu chí nhưng không có phép kiểm:** BRD-01 đòi quét 50 trang ra 0 chữ "YouPass"; `wordpress/tools/` chỉ kiểm hàm `Brand::clean`, không quét trang.
- **Sửa một chỗ, sót chỗ cùng gốc:** bug #15 (`str_word_count` bỏ sót số) đã sửa cho Writing, nhưng phần Speaking của `class-ai-grader.php`
  (dòng 994, 1020, 1133, 1245, bản `dbb8d07`) vẫn dùng hàm cũ. "I was born in 2008, so I am 18 years old." đếm 9 thay vì 11, dưới ngưỡng 10 từ nên không được chấm. Đã đếm lại bài thật: chưa học viên nào bị.
- **Vòng chấm điểm lãi giảm nhanh:** D-54 đi 6,59 → 7,59 → 7,69 → 7,92 → 7,97, dao động giữa agent ±0,25.
- **Tài liệu cũ không được sửa khi quyết định đổi:** `workflows/reports/README.md` còn gọi `mia_list_classes` đã bị gỡ (D-56).

## Phương án
| Phương án | Kết luận |
|---|---|
| Chép nguyên prompt | Bỏ: quá dài cho một bug nhỏ, có chỗ trái quy tắc xin phép, không có gì riêng của Mia |
| Skill chỉ cho việc lớn (`deep-loop`, bản nháp trước của ADR này) | Bỏ: loại đúng phần có nhiều bằng chứng nhất là vá lỗi, và gần như không có bước học |
| Ba skill riêng cho ba luồng | Bỏ: phần chung lặp ba lần, dễ lệch nhau |
| **Một skill, bảy bước chung, ba luồng, có cơ chế học** | **Chọn** |

## Quyết định
1. Bảy bước: hiểu, nghi, chọn, làm, kiểm, soát, học. Cùng một luồng, độ sâu theo rủi ro.
2. Ánh xạ từ prompt gốc: vòng nhỏ (mục A) → bước 2–3; trước vòng 1 (B) → bước 1; mở rộng và chọn hướng (C1–C2) → bước 2–3; làm, kiểm, chấm (C3–C5)
   → bước 4–6; học từ vòng này (C7) → bước 7.
3. Bỏ: mốc 9 điểm, số vòng cố định, bốn người chấm, sổ ghi riêng, lấy điểm thấp nhất.
4. **Bậc thang học:** memory → bảng kiểm sống → script tự động. Đây là phần làm hệ thống tốt dần; bảy bước chỉ là khung.

## Thử nghiệm (2026-12-26)
Một agent mới đi thử ba việc theo bản nháp:
- **Vá lỗi (giả định):** bước "grep mọi chỗ cùng gốc" lộ ra `class-reports.php` so ngày lọc thẳng với giờ UTC, nên báo cáo và export có thể xếp
  bài 00:00–06:59 giờ VN sang hôm trước. [XÁC MINH trong code, chưa thử trên production]
- **Tính năng (tải PDF bài Writing):** bước "nghi" lộ ra xung đột với D-52 (học viên bị chặn in) trước khi viết dòng code nào.
- **Đi tiếp bước "nghi" trên lỗi đó** lộ ra gốc lớn hơn: site chạy UTC, nên sửa riêng bộ lọc là vô ích và mọi hạn nộp lệch 7 tiếng (D-57). Bài học:
  xem cấu hình và dữ liệu thật trước khi chốt cách sửa.
- **Nhìn lại:** chưa đếm được lỗi lặp giữa hai đợt vì bảng bug thiếu cột Gốc và Lọt ở bước; đã thêm vào quy trình.
Agent nêu 2 điểm nặng (trả `needinfo` quá sớm; phạm vi "chạm dữ liệu" quá rộng), đã sửa. Bản sửa cuối chưa có agent mới xem lại.

## Tự nhắc (chủ dự án yêu cầu 2026-12-26: "không muốn nhắc, phải tự biết")
- `CLAUDE.md` nạp sẵn ở mọi phiên có repo này, nhưng dễ mờ dần trong phiên dài. Vì vậy thêm hook `UserPromptSubmit`: mỗi yêu cầu kèm vài dòng nhắc.
- Phiên cloud gắn nhiều repo **không chạy hook đặt trong repo**. Nên setup script của môi trường "MIA WEBSITE" gọi `.claude/hooks/install.sh` để cài vào
  cấu hình người dùng. Đừng thêm `.claude/settings.json` có hook vào repo: không chạy ở phiên nhiều repo, và bị nhắc hai lần ở phiên một repo.
- Sửa nội dung nhắc ở `.claude/hooks/work-loop-reminder.sh`. Môi trường khác hoặc máy cá nhân: chạy `install.sh` một lần (cần `sh`, `jq`).

## Hệ quả
- Mỗi việc sửa code đọc thêm một file ngắn. `workflows/bug-fix` nối vào luồng này.
- Văn bản không cưỡng chế được. Thử đối chứng bản nháp trước (mỗi bên một lần): agent không có skill cũng xử lý đúng gần hết 6 tình huống.
  Nên kỳ vọng lợi ích chính nằm ở bậc thang tới script, không ở lời dặn.
- **Xét lại** sau 3 đợt bug report. Nếu số bug cùng gốc lặp lại không giảm thì rút gọn skill và dồn công vào script.
