#!/bin/sh
# UserPromptSubmit: chữ in ra được đưa vào ngữ cảnh của Claude ở mỗi yêu cầu (D-61, ADR 0016).
cat <<'TXT'
[Quy trình Mia, chủ dự án yêu cầu tự áp dụng, không cần nhắc]
- Yêu cầu là vá lỗi, phát triển, nâng cấp, đánh giá hoặc phản biện: đọc skill work-loop (intelligence/.claude/skills/work-loop/SKILL.md) nếu chưa đọc trong phiên này, rồi đi theo bảy bước, độ sâu theo rủi ro.
- Nạp đề, báo cáo học viên, đối chiếu điểm: theo workflow riêng trong intelligence/workflows. Hỏi đáp ngắn: trả lời thẳng.
- Phân biệt đã kiểm với suy luận. Chưa được phép thì không code. Luôn hỏi trước khi deploy.
TXT
