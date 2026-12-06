# Dàn ý: Mia Admin, một mục quản trị duy nhất trên wp-admin (2026-12-06)

Chủ dự án chốt qua 4 nhóm câu hỏi ngày 2026-12-06. Thiết kế tạm thời, đổi được khi repo `design` chốt
(token: `design/tokens/admin.tokens.json` ↔ CSS `mia-core/assets/admin/tokens.css`, biến `--mia-a-*`).

## 1. Quyết định đã chốt
| Chủ đề | Chốt |
|---|---|
| Phạm vi | Gom **tất cả** vào 1 mục "Mia": học viên, lớp, đội ngũ, chấm bài, báo cáo, **Đề + báo lỗi đề**, xuất dữ liệu, cài đặt, **Data API** (bỏ khỏi Công cụ) |
| Kiểu trang | **Ứng dụng 1 trang** (SPA) trong wp-admin, thanh điều hướng trái, không tải lại trang |
| Phong cách | Riêng theo thương hiệu Mia (navy / sky / đỏ, Open Sans, thẻ bo góc) |
| Người dùng | Admin và giáo viên **trên máy tính** (màn hình ≥ 1280px; dưới 1024px vẫn dùng được, không tối ưu điện thoại) |
| Vai trò mới | **Giáo vụ / Quản lý**, **Trợ giảng**, **Biên soạn đề** (thêm vào Admin, Giáo viên, Claude agent, Học viên) |
| Phân quyền | **Bảng tick quyền theo vai trò + cấp thêm / bớt riêng từng người** |
| Phạm vi thấy | **Mọi vai trò thấy tất cả học viên** (quyền "Xem tất cả" bật mặc định; bỏ tick được) |
| Nhật ký | Có trang Nhật ký: ai làm gì, lọc theo người / loại thao tác / ngày |
| Dashboard | Việc cần làm · Số liệu nhanh + biểu đồ · Hoạt động trực tiếp · Chi phí AI |
| Mật khẩu buổi học | Cấp **từng học viên** như hiện tại (lẻ hoặc chọn nhiều) |
| Tiện ích | Tìm nhanh **Ctrl+K** · **Ngăn chi tiết trượt bên phải** · **Thao tác hàng loạt** |
| Thông báo | **Chuông** trong Mia (tự cập nhật) + **email** như hiện tại |
| Đề | Quản lý trong Mia (danh sách, lọc, xuất bản/ẩn hàng loạt, xem trước, báo lỗi, số lượt làm); **sửa nội dung vẫn bằng trình soạn WordPress** |
| Ngôn ngữ | Việt + Anh theo ngôn ngữ tài khoản |
| Chi phí AI | Mia tự đếm token từ nay, **chỉ ước tính để xem** (không hạn mức, không chặn) |
| Triển khai | **Làm hết rồi deploy một lần**, sau khi chủ dự án duyệt trên local; trang cũ bị gỡ |

## 2. Khung giao diện
```
┌──────────────┬───────────────────────────────────────────────────────────┐
│  MIA  (logo) │ [🔍 Tìm nhanh…  Ctrl+K]                   🔔3   Tên ▾     │  topbar 56px
│              ├───────────────────────────────────────────────────────────┤
│ ▣ Tổng quan  │  Tiêu đề trang                       [Hành động chính]    │
│ ☺ Học viên   │  bộ lọc · tìm · chip                                      │
│ ▤ Lớp học    │  ┌─────────────────────────────────────────────┐ ┌──────┐ │
│ ✎ Chấm bài 4 │  │ bảng / thẻ                                   │ │ngăn  │ │
│ ▥ Báo cáo    │  │ ☐ chọn nhiều → thanh hành động hàng loạt     │ │chi   │ │
│ ❏ Đề       2 │  └─────────────────────────────────────────────┘ │tiết  │ │
│ ⚑ Đội ngũ    │                                                  │560px │ │
│ ☰ Nhật ký    │                                                  └──────┘ │
│ ⚙ Cài đặt    │                                                           │
└──────────────┴───────────────────────────────────────────────────────────┘
```
- Menu trái chỉ hiện mục người dùng có quyền. Số đỏ = việc chờ (bài chờ chấm, báo lỗi đề mới).
- URL dạng `admin.php?page=mia#/students?class=12&q=an` → giữ được bộ lọc khi tải lại, gửi link cho người khác.
- Thành phần dùng chung: bảng (sắp xếp, phân trang, chọn nhiều), ngăn chi tiết, hộp thoại xác nhận, toast,
  trạng thái rỗng, khung tải (skeleton), chip trạng thái, biểu đồ SVG nhẹ (không thư viện ngoài).
- Kỹ thuật: JS thuần (ES modules, không bước build, giống `assets/exam/`), REST `mia-core/v1/admin/*`,
  mọi endpoint kiểm tra quyền phía server (giao diện ẩn nút chỉ là phụ).

## 3. Các trang
1. **Tổng quan**
   - Việc cần làm: bài chờ chấm · AI lỗi · tài khoản bị khoá · báo lỗi đề mới · học viên mật khẩu sắp hết hạn → bấm là xử lý.
   - Số liệu: học viên hoạt động 7 ngày, lượt làm hôm nay / tuần, band TB theo 4 kỹ năng (so với kỳ trước).
   - Biểu đồ: lượt làm 30 ngày theo kỹ năng; band TB theo tuần.
   - Hoạt động trực tiếp (tự cập nhật 30 giây): đang làm bài, vừa nộp, vi phạm bảo mật.
   - Chi phí AI: hôm nay / tháng này (USD ước tính), số bài AI đã chấm, biểu đồ theo ngày.
2. **Học viên**: bảng (mã, tên, lớp, trạng thái, mật khẩu còn hạn, lần cuối hoạt động, band theo kỹ năng); lọc lớp / trạng thái / chương trình.
   - Hàng loạt: cấp mật khẩu buổi học (hiện danh sách để in / sao chép), chuyển lớp, khoá / mở khoá, xuất CSV, xoá.
   - Ngăn chi tiết: hồ sơ, sửa thông tin, lịch sử bài làm, biểu đồ tiến bộ, điểm yếu, ghi chú / báo cáo, nhật ký bảo mật.
   - Thêm học viên: lẻ hoặc dán / tải CSV ngay trong hộp thoại, in phiếu tài khoản.
3. **Lớp học**: thẻ lớp (sĩ số, giáo viên, band TB); tạo / sửa / xoá; mở lớp → học viên + báo cáo lớp.
4. **Chấm bài**: hàng chờ (lọc trạng thái AI / kỹ năng / lớp); màn chấm chia đôi (bài làm + kết quả AI | form điểm điền sẵn); "Chấm lại bằng AI".
5. **Báo cáo**: theo lớp / học viên / kỹ năng / khoảng thời gian; xuất CSV.
6. **Đề**: bảng đề (kỹ năng, chương trình, trạng thái, số lượt làm, band TB, báo lỗi); xuất bản / ẩn hàng loạt; xem trước; "Sửa" mở trình soạn WordPress; tab Báo lỗi đề (mới / đã xử lý).
7. **Đội ngũ & phân quyền**: danh sách người quản trị (vai trò, lớp phụ trách, lần đăng nhập); thêm người; tab **Bảng quyền** (mục 4); ngăn chi tiết người → cấp thêm / bớt quyền riêng.
8. **Nhật ký**: bảng thời gian · người · thao tác · đối tượng · IP; lọc người / loại / ngày; dùng bảng `mia_data_log` sẵn có.
9. **Cài đặt** (tab): Chung · Chấm AI (khoá OpenAI, model, bảng giá token) · Bảo mật học viên · Xuất dữ liệu & sao lưu · Kết nối Claude (OAuth / MCP) · Data API.

Thanh trên: **Tìm nhanh** (học viên, lớp, đề, mã bài làm, lệnh như "Thêm học viên"); **Chuông** (khoá tài khoản, AI lỗi, báo lỗi đề; đã đọc / chưa đọc theo người).

## 4. Phân quyền
Quyền (WordPress capability `mia_*`); Admin luôn có tất cả, không sửa được. Đề xuất mặc định:

| Quyền | Giáo vụ | Giáo viên | Trợ giảng | Biên soạn đề |
|---|:-:|:-:|:-:|:-:|
| Xem tổng quan | ✓ | ✓ | ✓ | ✓ |
| Xem tất cả học viên (không chỉ lớp mình) | ✓ | ✓ | ✓ | – |
| Thêm / sửa / xoá học viên | ✓ | – | – | – |
| Cấp mật khẩu buổi học | ✓ | ✓ | ✓ | – |
| Khoá / mở khoá học viên | ✓ | ✓ | – | – |
| Quản lý lớp | ✓ | – | – | – |
| Chấm / sửa điểm | – | ✓ | – | – |
| Chấm lại bằng AI | – | ✓ | – | – |
| Xem báo cáo | ✓ | ✓ | ✓ | – |
| Viết ghi chú / báo cáo học viên | ✓ | ✓ | ✓ | – |
| Xem đề | ✓ | ✓ | ✓ | ✓ |
| Sửa / xuất bản đề, xử lý báo lỗi đề | – | – | – | ✓ |
| Xuất dữ liệu | ✓ | – | – | – |
| Quản lý đội ngũ & quyền | – | – | – | – |
| Xem nhật ký | ✓ | – | – | – |
| Xem chi phí AI | – | – | – | – |
| Cài đặt, khoá API, Data API, kết nối Claude | – | – | – | – |

- Cấp riêng từng người: trong ngăn chi tiết của người đó, mỗi quyền có 3 trạng thái *Theo vai trò / Cho phép / Chặn*.
- Mỗi lần đổi vai trò / quyền đều ghi Nhật ký. Không ai tự nâng quyền cho chính mình; chỉ Admin vào được "Đội ngũ & phân quyền".
- Claude agent giữ quyền như hiện tại (MCP / ingest). Học viên không vào được wp-admin.

## 5. Dữ liệu mới
- Chi phí AI: bảng `mia_ai_usage` (thời gian, lượt làm, bước, model, token vào / ra / audio, USD ước tính); bảng giá sửa được ở Cài đặt.
- Thông báo: option + user meta "đã đọc đến".
- Quyền theo vai trò: lưu vào role WordPress; quyền riêng: user capability (`true` / `false`).

## 6. Thứ tự làm (deploy 1 lần)
1. Khung SPA + token CSS + router + thành phần dùng chung + REST nền tảng.
2. Phân quyền (vai trò mới, bảng quyền, cấp riêng) + Nhật ký.
3. Tổng quan + chuông + tìm nhanh + đếm chi phí AI.
4. Học viên (+ ngăn chi tiết, hàng loạt, thêm / CSV), Lớp học.
5. Chấm bài, Báo cáo.
6. Đề + báo lỗi đề.
7. Cài đặt (gom Settings cũ + Xuất dữ liệu + Data API).
8. Gỡ menu cũ (Mia con, Đề, Công cụ → Mia Data API), dịch vi, smoke test, chủ dự án duyệt trên local → deploy.

## 7. Trạng thái (2026-12-06)
- Đã code xong bước 1–8, deploy ngày 2026-12-06 (wordpress commit 3f7110e, plugin 0.10.0). php -l, node --check, smoke.php, ai-smoke.php, admin-smoke.php (admin) đều PASS.
- Chủ dự án chọn kiểm tra thẳng trên production. Đã thử giao diện local bằng dữ liệu thật giả lập (mọi trang, không lỗi JS).
