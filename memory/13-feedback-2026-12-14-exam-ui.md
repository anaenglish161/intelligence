# 13 — Góp ý giáo viên 2026-12-14: giao diện Thi thật / Luyện tập (D-52)

Nguồn: bảng phản hồi Google Form (9 phiếu: Quỳnh, Uyên, Minh Anh, Doanh, Thái; Reading + Listening, Simulation Test 1–16),
18 video quay màn hình trên Drive. Video quay **ngày 14/12, trước đợt D-44 (15/12)**: thanh số câu lúc đó còn 4 hàng,
kéo thả còn dùng HTML5 draggable. mia-core 0.15.0.

## Cách phân tích (làm lại được)
- Tải video từ link Drive "anyone with link": `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`.
- `ffmpeg`: chia đều 9–27 khung/video, ghép lưới 3×3 có mốc thời gian để xem nhanh; video Listening chỉ có tiếng bài nghe.
- Tái hiện trên WordPress local (SQLite, `php -S`) bằng **tài khoản học viên** (lỗi chính chỉ xảy ra với học viên vì
  `guard.js` chỉ nạp cho học viên): đề mẫu cùng cấu trúc YouPass (passage, TFNG, gap, matching kéo thả dùng lại đáp án,
  2 phần, audio), kịch bản Playwright in OK/BUG từng mục. Không chép đề thật qua connector (tốn ngữ cảnh), không đụng site thật
  (chủ dự án chọn "chỉ kiểm tra local").

## Nguyên nhân đã kiểm chứng
| Góp ý | Nguyên nhân |
|---|---|
| Tô sáng / ghi chú không dùng được (8/9 phiếu), tra từ không tra được bài đọc | `guard.js` đặt `user-select: none` và chặn `selectstart` cho mọi chỗ không phải ô nhập → học viên không bôi đen được. Tài khoản quản trị không bị guard nên khi kiểm thử không thấy. |
| Thi thật không có highlight | `tools.js` cố ý tắt công cụ ở chế độ exam (`no-rail`). |
| Nút mũi tên ◀ ▶ không chạy | `step()` đọc `.is-current` đầu tiên trong palette = nhóm "Phần" → NaN → luôn về câu 1; `goTo()` luôn đánh dấu câu đầu của khối nhiều câu. |
| Bấm chọn đáp án kéo thả "không có tín hiệu" (Thi thật) | `.mia-exam.is-exam .mia-x-chip { box-shadow: none }` đè viền `.is-picked`. |
| Kéo thả không được, một đáp án cho 2 câu | Đã sửa ở D-44 (pointer drag, dùng lại đáp án); local xác nhận chạy đúng. |
| Nộp bài rồi audio vẫn phát; trang kết quả hiện thanh audio | Không có lệnh dừng khi `submit`; thanh audio nằm ngoài vùng bị ẩn. Xem lại sau Thi thật: thanh audio vẫn khoá như lúc thi. |
| Trang kết quả "mất hình", vòng tròn chỉ có màu xanh | Ô trái chỉ có chấm trang trí; `ring()` chỉ vẽ phần đúng. |
| Tra từ chậm, thiếu nghĩa Việt, không nghe được | 3 request lần lượt (dictionaryapi + MyMemory từ + MyMemory câu, mỗi cái timeout 8 s); MyMemory hay rỗng; nút loa không có chữ. |

## Còn để ngỏ / không đổi
- Ngôn ngữ giao diện Thi thật: theo VI/EN học viên chọn (chủ dự án chọn, không ép tiếng Anh).
- Listening chỉ tra từ khi xem lại (giữ).
- Doanh: "thanh số câu Thi thật không đẹp bằng Luyện tập": kiểu phẳng giống máy thi, đã gọn thành một hàng ở D-44; chưa đổi thêm.
- _(Đã xong ở 0.18.1, D-55: `gpt-5.6-luna`)_ Model tra từ mặc định `gpt-4.1-mini`: OpenAI tắt dòng gpt-4.1 ngày 2027-01-14 → đổi cùng lúc với model chấm (Cài đặt → AI → "Model tra từ").
