# Workflow: báo cáo đánh giá học viên (Claude qua MCP)

Chạy theo yêu cầu hoặc định kỳ (ví dụ tối Chủ nhật, phiên Claude cloud có lịch).

1. `mia_list_students` → các học viên đang hoạt động (không còn lớp học, D-56).
2. Với mỗi học viên: `mia_get_student` (band từng kỹ năng 5 bài gần nhất, xu hướng, điểm yếu theo dạng câu,
   lượt làm gần đây, báo cáo cũ).
3. Viết báo cáo **tiếng Việt**, ngắn (≤ 250 từ), gồm:
   - Tóm tắt tuần: số bài, band trung bình từng kỹ năng, so với tuần/kỳ trước (tăng/giảm).
   - 2 điểm mạnh, 2 điểm yếu (dạng câu tỉ lệ đúng thấp nhất, ví dụ "Matching Heading 40%").
   - 3 việc cụ thể tuần tới (ví dụ "làm 2 đề Reading có TFNG, đọc kỹ phần giải thích").
   - Nếu không làm bài ≥ 7 ngày: nhắc nhẹ.
4. `mia_save_report`: `title` "Báo cáo tuần 2026-W49", `period` "2026-W49", `body` HTML.
5. Tổng kết chung mọi học viên (tuỳ chọn): `mia_class_overview` → báo cáo cho admin trong chat (không lưu vào hồ sơ học viên).

Không so sánh tên học viên với nhau trong báo cáo cá nhân. Không gửi báo cáo ra ngoài (email, chat) khi chưa được chủ dự án cho phép.
