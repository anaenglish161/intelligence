# Feature Coverage Matrix — YouPass ↔ Mia

Cập nhật liên tục. Trạng thái triển khai (TK) / kiểm thử (KT): ✅ xong · 🟡 một phần · ⬜ chưa · ➖ ngoài phạm vi.
Mức tương đồng: A giống (bố cục + hành vi) · B giống hành vi, khác trình bày · C khác có chủ đích (ghi lý do).
Bằng chứng: mục trong `spec.md` (§) và ảnh `screens/`. Code: đường dẫn trong repo `wordpress` (`mia-core`).

| ID | Phân hệ | Chức năng | YouPass (§) | Dữ liệu | Code Mia | TK | KT | Tương đồng | Khác biệt / xử lý |
|---|---|---|---|---|---|---|---|---|---|
| L-01 | Danh sách | Sidebar cây kỹ năng + bộ lọc (Passage/Section/Task/Part, Nguồn đề, Loại câu hỏi) | §1 | taxonomy skill/qtype/collection, meta part | templates/archive-test.php | ✅ | ✅ | A | Sidebar cây kỹ năng + bộ lọc theo mã tag YouPass (filters.json) |
| L-02 | Danh sách | Tab Bài chưa làm / Bài đã làm | §1 | attempts | class-practice.php | ✅ | ✅ | A | Đã có query status; cần UI tab |
| L-03 | Danh sách | Tìm theo tên | §1 | | class-practice.php | ✅ | 🟡 | A | Đã có, chưa thử tìm kiếm có dấu |
| L-04 | Danh sách | Thẻ đề: ảnh, lượt làm, nhãn phần, dạng câu, hover "Luyện đề" | §1 | thumbnail, attempt count | archive-test.php | ✅ | ✅ | A | Lượt làm = lượt trên Mia (không chép số YouPass) |
| L-05 | Danh sách | Full đề: nhóm theo nguồn, tiến độ hoàn thành, band đạt, lần nộp cuối, Xem lại / Làm bài | §1 | kind=full, collection | archive-test.php | ✅ | 🟡 | A | Nhóm theo bộ đề, tiến độ, band, Xem lại / Làm bài; chờ dữ liệu đủ |
| L-06 | Danh sách | Link "Xem lịch sử làm bài" | §1 | | history.php | ✅ | ✅ | B | |
| L-07 | Danh sách | Tab kỹ năng ngang trên cùng | §1 | | archive-test.php | ✅ | ✅ | A | |
| L-08 | Danh sách | Responsive (sidebar thành bộ lọc thu gọn trên mobile) | §1 | | practice.css | ✅ | ✅ | A | Nút "Bộ lọc" mở sidebar trên mobile |
| M-01 | Chọn chế độ | Modal Luyện tập / Thi thật + Bắt đầu | §2 | | practice.js | ✅ | ✅ | A | Modal + gợi ý làm tiếp bài dở |
| R-01 | Reading | Bố cục 2 cột + thanh chia kéo được | §3 | | practice.js/css | ✅ | ✅ | A | Kéo được, nhớ tỉ lệ |
| R-02 | Reading | Đồng hồ đếm lên (luyện tập) / đếm ngược + tự nộp (thi thật) | §3, §7 | duration | practice.js | ✅ | ✅ | A | Hiện chỉ đếm ngược |
| R-03 | Reading | Công cụ Highlight (H) | §3 | draft.state | practice.js | ✅ | ✅ | A | Lưu theo nháp |
| R-04 | Reading | Notes (N) + Xem/Ẩn/Xoá tất cả note | §3 | draft.state | practice.js | ✅ | ✅ | A | |
| R-05 | Reading | Tra từ vựng (T): IPA, nghĩa, ví dụ, nghe, Lưu từ, Sao chép | §3 | dictionary | class-vocab.php | ✅ | ✅ | C | Từ điển mở (dictionaryapi.dev) + dịch máy MyMemory; không có giải thích AI theo ngữ cảnh như YouPass |
| R-06 | Reading | Cài đặt: bảo vệ mắt, cỡ chữ S/M/L | §3 | localStorage | practice.js | ✅ | ✅ | A | Có 1 nút cỡ chữ |
| R-07 | Reading | Dạng câu: TFNG/YNNG (radio), MCQ 1 / nhiều, gap trong đoạn/bảng, matching (dropdown/kéo thả), headings | §3 | content v2 | practice.js | ✅ | ✅ | A | TFNG radio, MCQ, nhiều đáp án, gap, kéo thả, matrix |
| R-08 | Reading | Bảng số câu: đã làm / chưa / đang xem; bấm nhảy | §3 | | practice.js | ✅ | ✅ | A | |
| R-09 | Reading | Hoàn thành: xám khi chưa làm, modal xác nhận | §3 | | practice.js | ✅ | ✅ | A | confirm() → modal |
| R-10 | Reading | Tải lại / thoát / quay lại giữ tiến độ | §3 | attempt in_progress | class-attempts.php | ✅ | ✅ | A | Nháp trên server (bảng mia_drafts) |
| R-11 | Reading | Báo lỗi (giữ chuột 2 giây) | §3 | mia_issue | class-issues.php | ✅ | 🟡 | A | Giữ chuột 2 giây + nút 🐞; xem trong Tests → Error reports |
| K-01 | Kết quả | Thẻ kết quả: vòng tròn đúng/tổng, Đúng/Sai/Bỏ qua, thời gian | §4 | | practice.js | ✅ | ✅ | A | |
| K-02 | Kết quả | Bảng theo dạng câu hỏi | §4 | attempt_answers | practice.js | ✅ | ✅ | A | |
| K-03 | Kết quả | Band cho đề đủ 40 câu / full | §4 | scale | class-grader.php | ✅ | ✅ | B | Band chỉ hiện khi ≥ 26 câu (YouPass không hiện cho bài lẻ) |
| V-01 | Xem lại | Đáp án đúng xanh, sai đỏ; số câu trên bảng đổi màu | §5 | | practice.js | ✅ | ✅ | A | |
| V-02 | Xem lại | Giải thích từng câu (khung trượt) + tô câu chứa thông tin | §5 | explanation, evidence ranges | practice.js | ✅ | ✅ | A | Thiếu tô bằng chứng |
| V-03 | Xem lại | Làm bài khác / Làm lại | §5 | | practice.js | ✅ | ✅ | A | |
| LS-01 | Listening | Thanh audio: tua, thời gian, âm lượng, ±5s, tốc độ | §6 | audio | practice.js | ✅ | ✅ | A | Hiện dùng audio mặc định |
| LS-02 | Listening | Thi thật: phát 1 lần, không tua | §7 | | practice.js | ✅ | 🟡 | A | Phát 1 lần, tự sang phần sau |
| LS-03 | Listening | Matching kéo thả + bấm chọn | §6 | options | practice.js | ✅ | ✅ | A | |
| LS-04 | Listening | Xem lại: transcript theo câu có mốc giờ, "Focus theo từ", ▶ nghe từ mốc, "Xem vị trí" | §6 | vocabs meta from/to | practice.js | ✅ | ✅ | B | Đồng bộ theo câu (dữ liệu chỉ có mốc theo câu, không theo từ) |
| LS-05 | Listening | Map/diagram labelling (ảnh + chọn) | §6 | image | practice.js | 🟡 | ⬜ | B | Ảnh + chọn/kéo thả; chưa đặt ô lên ảnh |
| W-01 | Writing | Đề (ảnh Task 1) trái, "Bài làm của bạn" + đếm từ phải | §7 | | practice.js | ✅ | ✅ | A | |
| W-02 | Writing | "Câu hỏi bạn gửi giáo viên" | §7 | attempt.student_question | practice.js | ✅ | ✅ | A | Giáo viên thấy trong trang chấm |
| W-03 | Writing | Đồng hồ đếm lên, nộp bài khi có nội dung | §7 | | practice.js | ✅ | ✅ | A | |
| W-04 | Writing | Tự lưu bài viết (server) | — | draft | class-attempts.php | ✅ | 🟡 | A | |
| W-05 | Writing | Kết quả: chờ chấm → band 4 tiêu chí + nhận xét (giáo viên duyệt) | — | review | practice.js | ✅ | 🟡 | C | Claude nháp → giáo viên duyệt (quyết định nhóm 6) |
| W-06 | Writing | Bài mẫu / hướng dẫn / dàn ý | §7 | extra | practice.js | ✅ | 🟡 | B | Hiện sau khi nộp; YouPass ít đề có bài mẫu |
| S-01 | Speaking | Intro → kiểm tra micro → từng câu | §7 | | practice.js | ✅ | ✅ | A | |
| S-02 | Speaking | Thời gian suy nghĩ, thời gian nói, tự dừng | §7 | time_limit | practice.js | ✅ | 🟡 | A | |
| S-03 | Speaking | Ghi âm, nghe lại, ghi lại | §7 | recordings | practice.js | ✅ | 🟡 | A | Tải lên ngay sau mỗi câu |
| S-04 | Speaking | Chuyển giọng nói thành chữ (OpenAI) để chấm | — | transcript | class-transcribe.php | ✅ | ⬜ | C | Cần chủ dự án nhập khoá OpenAI |
| S-05 | Speaking | Bài mẫu + từ vựng | — | samples | practice.js | ✅ | 🟡 | A | |
| E-01 | Thi thật | Giao diện kiểu thi trên máy: header, "Part n" + hướng dẫn, nav dưới, ← → , ✓ nộp | §7 | | exam.css | ✅ | ✅ | A | |
| E-02 | Thi thật | Matching headings kéo vào ô trên đoạn văn | §7 | | practice.js | 🟡 | ✅ | B | Kéo thả ở cột câu hỏi, chưa đặt ô vào giữa đoạn văn |
| H-01 | Lịch sử | Danh sách lượt làm, mở lại kết quả | — | attempts | history.php | ✅ | ✅ | B | |
| VB-01 | Sổ từ vựng | Danh sách từ đã lưu, nhóm (Topic), xoá | — | mia_vocab | class-vocab.php | ✅ | 🟡 | B | Danh sách, chủ đề 1–5, xoá, flashcard |
| D-01 | Dữ liệu | Nạp đề, media về Hostinger, kiểm tra chất lượng | — | | intelligence/workflows | ✅ | ✅ | A | 4.827 đề xuất bản; 28 đề lỗi nguồn; audio giám khảo Speaking 404 ở nguồn → giọng máy; xem data.md |
| ➖ | | Chatbot AI, Practice Plan, Khoá học, Dictation, Shadowing, bình luận, Sửa từng bước | | | | ➖ | ➖ | | Hoãn (nhóm 6) |
