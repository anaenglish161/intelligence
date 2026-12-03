# Đặc tả YouPass quan sát được (2026-12-04, viewport 1440×900, tài khoản PRO)

Ký hiệu: **[QS]** quan sát trực tiếp; **[API]** thấy trong request/response; **[SUY]** suy luận, chưa xác minh.

## 1. Danh sách đề `youpass.vn/luyen-thi/ielts/<skill>`
- [QS] Sidebar trái (cây): YouPass Collect · Reading (Bài lẻ: Passage, Nguồn đề, Loại câu hỏi; Full đề: Nguồn đề) ·
  Listening (Bài lẻ: Section, Nguồn đề, Loại câu hỏi; Full đề; Dictation) · Writing (Bài lẻ: Task, Nguồn đề, Dạng đề) ·
  Speaking (Bài lẻ: Part, Nguồn đề; Full đề; Shadowing). Mỗi bộ lọc mở menu chọn một giá trị, mặc định "Tất cả".
- [QS] Thanh tab kỹ năng trên cùng (Reading / Listening / Writing / Speaking / Bài mẫu Writing 8.0+).
- [QS] Tab "Bài chưa làm" / "Bài đã làm" (`status=unfinished|finished`), ô "Tìm theo tên bài tập" + nút "Tìm kiếm",
  link "Xem lịch sử làm bài".
- [QS] Lưới thẻ 4 cột: ảnh minh hoạ, nhãn "<n> lượt làm bài" (góc trên), nhãn Passage/Section/Task/Part (màu theo số),
  tiêu đề, danh sách dạng câu hỏi; hover hiện nút "Luyện đề". Phân trang cuộn.
- [API] Bài lẻ: `GET /v1/quizzes?types=<a>&types=<b>&quiz_types=3&is_test=true&status=published&sort=practice_listing_priority.desc,date_created.desc&submitted_status=…`
  (Reading 1,9 · Listening 2,10 · Writing 3,7 · Speaking 4,8).
- [QS] Full đề (`quiz_type=mocktest&mock_source=<nguồn>`): đoạn giới thiệu chế độ; nhóm theo nguồn ("YouPass Collect",
  thanh "Hoàn thành: 3/16"); thẻ có huy hiệu band đạt được, "Lần nộp bài cuối <ngày>", dấu ✓ đã làm, nút "Xem lại" + "Làm bài".
  [API] `GET /v1/mock-test?skill_id=<1..4>&source=<nguồn>&sort=priority.desc`.

## 2. Chọn giao diện làm bài (modal khi bấm thẻ)
- [QS] Tiêu đề đề, 2 lựa chọn có ảnh minh hoạ: **Giao diện Luyện tập** (mặc định chọn; tra từ, gợi ý…) và
  **Giao diện Thi thật** ("Giống 100%", mô phỏng giao diện thi trên máy). Nút "Bắt đầu làm bài". Nút đóng (×).

## 3. Màn hình làm bài Reading — giao diện Luyện tập (`e-learning.youpass.vn/practice/reading/<id>`)
- [QS] Thanh trên nền kem `#FBEFE4`: nút thoát (×) trái; **đồng hồ đếm lên** dạng viên thuốc xanh `#13A62E` `00:01:34`;
  phải: "Xem note", "Cài đặt" (nút bo 28px, viền `#E5E5EA`).
- [QS] Cột công cụ trái "Công cụ": **Highlight (phím H)**, **Notes (phím N)**, **Tra từ vựng (phím T)** — nút viền xanh, bật = nền xanh.
- [QS] 2 cột chia bởi thanh kéo được: bài đọc (tiêu đề 20px đậm, đoạn 15.8px/23.7px) | câu hỏi (tiêu đề nhóm
  "Questions 1 - 5" 20px đậm, hướng dẫn, câu có số trong vòng tròn xanh nhạt `#E5F6E9` chữ `#13A62E`).
- [QS] Lựa chọn radio tròn 20px, nhãn bo 8px; TFNG hiện 3 lựa chọn TRUE/FALSE/NOT GIVEN dạng radio (không phải dropdown).
- [QS] Gap filling: ô nhập nằm trong đoạn/bảng ghi chú, có số câu.
- [QS] Thanh dưới: bảng số câu trong khung viền xanh 2px; số chưa làm nền xanh nhạt, **đã làm nền xanh đặc**; bấm để nhảy.
  Nút "Hoàn thành" phải: xám khi chưa làm câu nào, cam khi đã có câu trả lời.
- [QS] Cài đặt: "Chế độ bảo vệ mắt" (bật/tắt, nền ngả vàng), "Kích cỡ chữ" S / M / L.
- [QS] Tra từ: bật công cụ rồi bấm một từ → bảng dưới bài đọc: từ, IPA, loại từ, nút nghe, nghĩa ngắn, "Giải thích nghĩa
  tiếng Việt" theo ngữ cảnh, "Từ/Cấu trúc liên quan", "Ví dụ", "Dịch nghĩa cả câu"; nút 👍/👎, "Lưu từ vựng", "Sao chép".
  [API] `GET /v1/vocabs?parent_id=<sentence id>&word=<w>` (nghĩa theo câu, sinh sẵn/theo yêu cầu [SUY]);
  danh mục sổ từ `GET /v1/users/vocab-categories` (Topic 1..5).
- [QS] Highlight/Notes: bôi đen đoạn → tô màu / thêm ghi chú; "Xem note" liệt kê ghi chú; "Ẩn note", "Xoá tất cả note".
- [QS] **Tải lại trang giữ tiến độ** (đồng hồ chạy tiếp, câu trả lời còn) [SUY: lưu cục bộ hoặc server].
- [QS] Báo lỗi: "Nhấn giữ chuột 2 giây vào chỗ bị lỗi để báo" → form chọn loại lỗi (Nội dung sai/thiếu, Lỗi tính năng,
  Đề xuất tính năng, Lý do khác) + mô tả.
- [QS] Nộp: modal "Hoàn thành bài tập — Bạn có chắc chắn muốn nộp…" nút "Quay lại" / "Hoàn thành".
  [API] `POST /v2/quizzes/<id>/answer` → `GET /v1/answers/<answerId>`.

## 4. Kết quả `…/<id>/result?answerId=`
- [QS] Thẻ trái: lời động viên theo điểm + minh hoạ. Thẻ phải "Kết quả làm bài": vòng tròn tiến độ "1/13 câu đúng",
  chú thích Đúng / Sai / Bỏ qua, "Thời gian làm bài 00:03:13", nút "Xem giải thích". (Không hiện band cho bài lẻ.)
- [QS] "Bảng dữ liệu chi tiết": Loại câu hỏi · Số câu · Đúng · Sai · Bỏ qua.
- [QS] "Học vocab trong bài vừa rồi" + 3 cụm từ của bài.

## 5. Xem lại / giải thích `?type=review&answerId=`
- [QS] Thanh trên: thời gian làm, "1/13 câu đúng", "Xem note", "Cài đặt", "Chia sẻ bài làm".
- [QS] Đáp án đúng tô xanh; câu sai gạch đỏ; mỗi câu có biểu tượng giải thích → khung "Câu n - Giải thích đáp án"
  (Bước 1 Hiểu câu hỏi, Bước 2 Tìm keywords paraphrase, …) và **tô xanh câu chứa thông tin trong bài đọc**
  (dữ liệu `locate_info.paragraph_ranges` theo đoạn/câu/từ của cây `vocabs`).
- [QS] Thanh dưới: "Học vocab", "Sửa từng bước" (PRO), "Làm bài khác".

## 6. Listening — Luyện tập
- [QS] Một cột câu hỏi, ảnh minh hoạ góc phải; công cụ Highlight, Notes.
- [QS] Thanh phát audio dưới: thanh tua, `00:11 / 06:59`, âm lượng, lùi 5s / phát–dừng / tới 5s, "Tốc độ: 1x". Tự phát khi vào.
- [QS] Matching kéo–thả: "List of options" bên phải; kéo thả vào ô hoặc bấm đáp án rồi bấm ô; đáp án đã dùng biến khỏi danh sách; × để gỡ.
- [QS] Xem lại: transcript bên trái theo đoạn, công tắc **"Focus theo từ"**, mỗi câu hỏi có nút ▶ phát từ mốc thời gian,
  "Đáp án: …", biểu tượng "Xem vị trí" → cuộn và tô câu trong transcript. Transcript = `vocabs` (câu có `meta.from/to/speaker`).

## 7. Writing, Speaking, Giao diện Thi thật
Chưa khảo sát chi tiết — xem `matrix.md` (trạng thái "cần khảo sát").
