# Adapter: tài liệu (PDF / Word / ảnh chụp)

Dùng khi chủ dự án hoặc giáo viên đưa file đề (đề tự soạn, sách đã có bản quyền) vào phiên Claude.

1. Đọc toàn bộ file. Xác định: kỹ năng, số passage/part, các nhóm câu ("Questions 1–7"), dạng câu, đáp án
   (thường ở cuối sách / file đáp án riêng), transcript (Listening).
2. Mỗi đề (hoặc mỗi passage, nếu muốn luyện từng phần) thành một envelope. `source`: `doc:<tên-sách-viết-tắt>-<test>-<passage>`,
   ví dụ `doc:mia-book1-t1-p2`.
3. Chép **nguyên văn** bài đọc vào block `html` (giữ đoạn `<p>`, tiêu đề, A–H cho Matching Heading).
4. Ánh xạ dạng câu → `interaction` (README §1). Bảng/ghi chú có ô trống → `content_html` với `mia-gap`.
5. Viết `explanation.vi` ngắn cho từng câu: vì sao đúng + câu trích trong bài.
6. Ảnh/biểu đồ/audio: tải lên bằng `mia_upload_media` (base64 từ file) trước, rồi tham chiếu id.
7. Chạy `validate.py`, rồi `ingest.py`. Đề vào trạng thái **Nháp**.

Không đoán đáp án khi tài liệu không có: để trống câu đó và ghi vào báo cáo cuối "cần giáo viên bổ sung đáp án"
(validate sẽ báo lỗi, nên tách câu thiếu đáp án ra hoặc hỏi chủ dự án).
