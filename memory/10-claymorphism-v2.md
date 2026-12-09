# 10 — Claymorphism v2 (2026-12-09): quá trình và tư duy

## Yêu cầu
Chủ dự án gửi ảnh mẫu claymorphism (Dribbble 27571529 và hai ảnh Clay Dashboard). Yêu cầu chất liệu, bo góc, độ bóng và cảm giác tương tác phải "giống nguyên si"; màu vẫn của Mia. Làm hai bước:
1. Phân tích, chưa code. Kết quả là artifact "Mia clay audit" với bảng chênh lệch token.
2. Sau khi chủ dự án chốt "Chọn A, bỏ Lora, cho phép clay", mới viết code.

## Cách đo
- Lấy mẫu màu trực tiếp trên ảnh. Ví dụ:
  - nền #F6F4F9, thẻ #F9F7FA;
  - nút #9287E3 → #685ACC, cao 54px, bo khoảng 16;
  - lựa chọn cao khoảng 75px, bo khoảng 20.
- Đối chiếu với setproduct, Smashing Magazine, superdesign và clay.css.
- Kết luận về chất liệu: mặt thẻ cùng tông với nền, không viền; bóng rộng cùng sắc độ; vệt sáng trên, bóng tối dưới; nút là gối gradient không có gờ; khi bấm thì lún bằng scale.

## Đã làm
- **design 2.0.0:**
  - token mới: `mist`, `surface-raised`, `gradient.*` (kèm hỗ trợ trong build), các bóng clay, `tile`, `press-scale`, `easing.clay`;
  - thang bo góc mới; bỏ Lora; Open Sans 300–800;
  - 83 cặp tương phản AA.
- **mia-theme:**
  - nút gradient, nút CTA bo tròn hẳn;
  - header nổi, menu đang chọn là gối nổi, chọn ngôn ngữ dạng giếng lõm;
  - khối cầu clay ở hero;
  - số bước dạng ô số clay; dải CTA thành tấm clay navy; footer bo tròn.
- **mia-core:**
  - practice.css: đăng nhập dùng nền gradient và khối cầu; thẻ đề có cửa sổ ảnh lõm; tab và chip dạng gối; dòng bài được giao dạng viên clay;
  - exam.css: Luyện tập dùng nền tông navy, lựa chọn clay, số câu dạng ô số clay; Thi thật được reset về phẳng;
  - console: thẻ và nút dạng gối.
- **mia-site:** trang đăng nhập có khối cầu; tab gối nổi; chủ đề Speaking dạng ô clay; bong bóng chat clay; console giống trên.

## Kiểm tra
- Lint consumer sạch; build đạt 83 cặp tương phản.
- Playwright + axe trên trang chủ, đăng nhập, đề Reading, trang đăng nhập của site, trang bài được giao (375 và 1280px): 0 vi phạm, không tràn ngang.
- Sửa sau khi chụp: lựa chọn trắng trên giấy trắng không nổi, nên đổi nền khung câu hỏi sang canvas; khối cầu ở hero chạm hàng facts, nên dời xuống.

## Còn mở
- Minh hoạ 3D nhân vật đất sét như ảnh mẫu (cần nguồn hình).
- Ảnh logo trên trang đăng nhập bị cắt mép chữ (có từ trước, cần xem lại file logo).
