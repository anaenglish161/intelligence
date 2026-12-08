# PHIẾU YÊU CẦU SỐ 01 — CẢI TIẾN WEBSITE LUYỆN THI IELTS MIA

| Thuộc tính | Giá trị |
|---|---|
| Mã phiếu | REQ-01 |
| Sản phẩm | Website 1 — Hệ thống học IELTS của MIA |
| Domain | `derival.online` (tạm thời; sẽ chuyển sang domain chính thức) |
| Thương hiệu | **MIA** (Mia English Education). "Derival" không phải thương hiệu |
| Repository | `anaenglish161/wordpress` (private), nhánh `main` |
| Phạm vi code | `wp-content/plugins/mia-core` (v0.11.1 tại thời điểm lập phiếu) và `wp-content/themes/mia-theme` |
| Hosting | Hostinger; deploy GitHub Actions → SSH → rsync |
| Ngày lập | 2026-12-08 · Phiên bản 1.0 |
| Tài liệu liên quan | `00_BAO_CAO_PHAN_TICH_HIEN_TRANG_VA_KHA_THI.md`, `01_QUYET_DINH_VA_VAN_DE_MO.md`, `03_RTM_TRUY_VET_YEU_CAU.md` |

Quy ước: **PHẢI** = bắt buộc; **NÊN** = khuyến nghị; **[OQ-x]** = phụ thuộc câu hỏi mở chưa chốt (mục 28). Mọi tham chiếu code là trạng thái commit `08ea857`.


> **Bản 1.1 (2026-12-08):** toàn bộ câu hỏi mở mục 28 đã được chốt; quyết định chi tiết tại `01_QUYET_DINH_VA_VAN_DE_MO.md` (bảng "Bổ sung"), **ưu tiên hơn** mọi đề xuất/giá trị mặc định khác trong phiếu này.

---

## 1. Project Overview

Website 1 là nền tảng luyện thi IELTS 4 kỹ năng đã vận hành (~4.845 đề, chấm tự động Reading/Listening, chấm AI Writing/Speaking bằng OpenAI, console giáo viên `/teacher/`, bảo mật học viên theo khung giờ học). Đợt cải tiến này chuyển website từ mô hình **"học viên tự chọn đề trong kho"** sang mô hình **"giáo viên giao bài đích danh, theo dõi tiến độ thời gian thực"**, đồng thời bịt các lỗ hổng truy cập dữ liệu, mở rộng bảo mật sang giáo viên, ẩn thương hiệu nguồn YouPass trên giao diện và thiết kế lại giao diện giáo viên/học viên theo ADN MIA.

## 2. Business Context

- MIA dùng website để giao bài IELTS cho học viên và theo dõi việc học. Kho đề được cấp phép từ YouPass; MIA cần bảo vệ kho đề khỏi sao chép hàng loạt.
- Hiện học viên thấy toàn bộ kho đề và tự luyện; giáo viên không điều phối được lộ trình, không thấy học viên đang làm câu nào.
- Website độc lập hoàn toàn với Website 2 (miaenglish.online): không SSO, không đồng bộ dữ liệu, không dùng chung tài khoản.
- Quy mô: dưới 10 giáo viên, dưới 30 học viên làm bài đồng thời, dưới 200 học viên/năm.

## 3. Objectives

| ID | Mục tiêu | Đo lường |
|---|---|---|
| OBJ-01 | Học viên chỉ tiếp cận bài được giao | 0 đề ngoài danh sách giao mở được bằng giao diện, URL hoặc API (kiểm thử SEC) |
| OBJ-02 | Giáo viên giao/thu hồi bài nhanh | Giao 5 đề cho 10 học viên trong ≤ 6 thao tác, ≤ 60 giây |
| OBJ-03 | Theo dõi Reading/Listening thời gian thực | Lựa chọn đáp án của học viên hiện trên màn giáo viên trong ≤ 5 giây (p95) |
| OBJ-04 | Không lộ dữ liệu khi chưa đăng nhập | 100% URL/endpoint trong danh mục kiểm thử trả 302/401/403 khi không có session |
| OBJ-05 | Giáo viên vi phạm bị khoá như học viên | Khoá + huỷ mọi session/token trong cùng request phát hiện vi phạm |
| OBJ-06 | Không hiển thị "YouPass" trên giao diện | 0 chuỗi "YouPass" (không phân biệt hoa thường) trong HTML/JSON giao diện ở danh mục trang kiểm thử |
| OBJ-07 | Dashboard giúp giáo viên ra quyết định | Mọi nhận định trên dashboard có liên kết tới dữ liệu gốc |

## 4. Scope

1. Hệ thống giao bài cá nhân (1-n, n-1, n-n), trạng thái bài giao, thu hồi, thời hạn bài, gia hạn, giao lại.
2. Thay đổi quyền truy cập: học viên chỉ thấy bài được giao; giáo viên xem toàn kho và làm thử.
3. Quyền xem kết quả/lịch sử của học viên tách khỏi quyền làm bài.
4. Theo dõi thời gian thực Reading/Listening tới từng câu; theo dõi trạng thái Writing/Speaking.
5. Dashboard giáo viên: phân tích điểm mạnh/yếu, tiến bộ, cảnh báo, gợi ý có căn cứ.
6. Thông báo trong hệ thống cho học viên.
7. Bảo mật toàn website (mọi lớp), mở rộng phát hiện vi phạm cho giáo viên, khoá/mở khoá giáo viên.
8. Ẩn thông tin nguồn YouPass trên giao diện (lọc khi hiển thị).
9. Thiết kế lại giao diện học viên và giáo viên theo Design System MIA.

## 5. Out of Scope

| Mục | Lý do |
|---|---|
| SSO / đồng bộ với Website 2 | Hai sản phẩm độc lập (quyết định đã chốt) |
| CAPTCHA | Đã chốt không cần |
| Thông báo SMS / email / Zalo cho học viên | Chưa phê duyệt |
| Đổi tiêu đề, slug, meta nguồn trong database để bỏ YouPass | Đã chốt chỉ lọc khi hiển thị (D-W1-06) |
| Thay đổi Mia Data API, endpoint `/export`, `/backup` | Đã chốt giữ nguyên (D-W1-08); ghi nhận rủi ro ở mục 26 |
| Thêm ngày hết hạn tài khoản dài hạn | "Thời hạn tài khoản" = khung giờ học hiện có (D-W1-02) |
| Rút ngắn thời gian giữ đăng nhập của giáo viên (1 năm) | Không được chọn (D-W1-05) |
| Thay nhà cung cấp chấm AI (OpenAI) | Không thuộc yêu cầu |
| Nạp thêm đề, đồng bộ YouPass | Không thuộc yêu cầu (luồng `intelligence/workflows/content-ingest` giữ nguyên) |
| Giao bài cho cả lớp bằng một mặc định | Yêu cầu: không mặc định giao toàn lớp (vẫn được chọn nhanh cả lớp, xem ASG-02) |

## 6. Existing System Analysis

Tóm tắt (chi tiết: `00_BAO_CAO...` mục 1).

| Thành phần | Có sẵn | Thay đổi trong phiếu này |
|---|---|---|
| CPT `mia_item`, `_mia_content` v2, phiên bản đề | Có | Giữ; bỏ lộ `_mia_content` qua REST (SEC-02) |
| Bảng `mia_attempts`, `mia_attempt_answers`, `mia_drafts` | Có | Thêm `assignment_id`; khoá nháp theo bài giao (DB-02, DB-03) |
| Lớp học nhiều giáo viên (`_mia_teacher` nhiều giá trị) | Có | Giữ |
| Giáo viên thấy mọi học viên (`mia_view_all` mặc định) | Có | Giữ (D-W1-04) |
| Tự đăng ký + duyệt + khung giờ học 1–4 giờ + ân hạn 3 giờ | Có | Giữ (D-W1-02, D-W1-07) |
| Bảo mật học viên (IP, rate, mở đề, màn hình 3 lần) | Có | Giữ; mở rộng cho giáo viên (SEC-05) |
| Tường đăng nhập trang + REST | Có (thiếu media, xmlrpc, REST core) | Hoàn thiện (SEC-01..04, SEC-09) |
| Danh sách đề cho học viên `/tests/`, lịch sử `/my/` | Có | Thay bằng "Bài được giao"; `/my/` chỉ hiện bài được cấp quyền xem |
| "Hoạt động trực tiếp" (poll, theo đề) | Có | Mở rộng tới từng câu (RT-*) |
| Chuông thông báo staff | Có | Thêm thông báo học viên (NTF-*) |
| Chấm AI Writing/Speaking tức thì | Có | Giữ; gắn trạng thái bài giao |
| Console SPA, token `--mia-a-*` | Có | Redesign theo DS (UI-*) |

## 7. User Roles & Permissions

| Quyền / hành động | Học viên | Giáo viên | Admin |
|---|:-:|:-:|:-:|
| Đăng nhập trong khung giờ học | ✓ (bắt buộc khung giờ) | ✓ (không khung giờ) | ✓ |
| Xem danh sách bài được giao của mình | ✓ | – | – |
| Mở/làm bài được giao còn hiệu lực | ✓ | – | – |
| Xem kho đề, lọc, xem trước, làm thử (chế độ Preview) | ✗ | ✓ | ✓ |
| Giao bài / gia hạn / giao lại / thu hồi | ✗ | ✓ (mọi học viên — D-W1-04) | ✓ |
| Theo dõi realtime | ✗ | ✓ | ✓ |
| Xem toàn bộ lịch sử bài làm học viên | ✗ (chỉ bài được cấp quyền xem) | ✓ | ✓ |
| Cấp / thu quyền xem lại kết quả cho học viên | ✗ | ✓ | ✓ |
| Chấm/sửa điểm Writing/Speaking | ✗ | ✓ (`mia_grade`) | ✓ |
| Duyệt đăng ký, mở khung giờ học | ✗ | ✓ (`mia_approve_access`) | ✓ |
| Khoá/mở khoá **học viên** | ✗ | ✓ (`mia_lock_students`, như hiện tại) | ✓ |
| Mở khoá **giáo viên** | ✗ | ✗ | ✓ (chỉ admin) |
| Quản lý đội ngũ, bảng quyền, cài đặt bảo mật | ✗ | ✗ | ✓ |

Quyền mới (capability) PHẢI thêm vào catalog `Perms::catalog()`:
- `mia_assign` — Giao, gia hạn, giao lại, thu hồi bài (mặc định: giáo viên ✓).
- `mia_monitor_live` — Xem theo dõi realtime (mặc định: giáo viên ✓).
- `mia_grant_review` — Cấp/thu quyền xem kết quả cho học viên (mặc định: giáo viên ✓).
- `mia_unlock_staff` — Mở khoá giáo viên (**ADMIN_ONLY**, không xuất hiện trong bảng quyền giáo viên).

Phạm vi: các quyền trên áp cho học viên mà người dùng "thấy được" theo `Students::can_see_student()` (giáo viên mặc định thấy tất cả do `mia_view_all`; admin có thể bỏ tick theo từng người, khi đó phạm vi thu về lớp phụ trách).

## 8. Functional Requirements

Mỗi chức năng: Mô tả · Mục đích · Đối tượng · Điều kiện đầu vào · Xử lý · Đầu ra · Ngoại lệ · Nghiệm thu.

### 8.1. Truy cập nội dung (ACC)

#### ACC-01 — Trang "Bài được giao" của học viên
- **Mô tả:** Trang chủ của học viên sau đăng nhập (thay thế `/tests/` cho học viên) liệt kê bài được giao còn hiệu lực.
- **Mục đích:** Học viên chỉ thấy việc cần làm.
- **Đối tượng:** Học viên.
- **Đầu vào:** Học viên đã đăng nhập, trong khung giờ học.
- **Xử lý:** Truy vấn bài giao `status = active` của học viên; tính trạng thái hiển thị (BL-01); sắp xếp: Quá hạn → Đang thực hiện → Chưa bắt đầu (hạn gần trước, không hạn sau) → Đã nộp/Hoàn thành trong 7 ngày gần nhất (chỉ dòng tóm tắt, không có nút xem lại trừ khi được cấp quyền xem).
- **Đầu ra:** Mỗi dòng: kỹ năng (icon), tên đề (đã lọc YouPass), số câu/thời lượng, người giao, ngày giao, hạn (giờ Việt Nam), trạng thái, nút Bắt đầu/Tiếp tục.
- **Ngoại lệ:** Chưa có bài → trạng thái rỗng "Chưa có bài được giao. Giáo viên sẽ giao bài cho bạn." (không hiện kho đề). Bài bị thu hồi → biến mất khỏi danh sách ngay lần tải sau.
- **Nghiệm thu:** (1) Học viên chưa được giao bài thấy trạng thái rỗng, không có liên kết tới đề nào. (2) Giao 3 bài → cả 3 hiện đúng thứ tự BL-01. (3) Thu hồi 1 bài → còn 2 sau khi tải lại.

#### ACC-02 — Chặn kho đề và truy cập trực tiếp với học viên
- **Mô tả:** Học viên không truy cập được `/tests/` (archive), `/test/<slug>/` của đề không được giao, bộ lọc kho đề, và mọi API liên quan tới đề không được giao.
- **Mục đích:** Bảo vệ kho đề; thực thi OBJ-01.
- **Đối tượng:** Học viên (role `mia_student`, không có `edit_posts`).
- **Đầu vào:** Request tới trang/endpoint đề.
- **Xử lý:** `/tests/` với học viên → chuyển hướng 302 tới ACC-01. `/test/<slug>/` → kiểm tra có bài giao `active` cho (học viên, item) hoặc đang có lượt làm dở trong ân hạn; không có → 404 (không tiết lộ đề tồn tại). Áp tương tự cho `POST attempts`, `GET/PUT/DELETE drafts/{item}`, `POST recordings`, `GET tts`, `POST attempts/{id}/ai`, `lookup`, sự kiện realtime (SEC-04).
- **Đầu ra:** Chỉ đề được giao mở được.
- **Ngoại lệ:** Bài bị thu hồi khi học viên đang làm → BL-05. Đề bị chuyển Nháp/xoá sau khi giao → bài giao hiển thị "Bài không còn khả dụng", không mở được, giáo viên nhận thông báo.
- **Nghiệm thu:** Với tài khoản học viên test: mở URL đề không được giao → 404; `POST /wp-json/mia-core/v1/attempts` với `item_id` không được giao → 403; `PUT drafts/{item}` không được giao → 403; `/tests/` → 302 về trang Bài được giao.

#### ACC-03 — Kho đề và chế độ làm thử của giáo viên
- **Mô tả:** Giáo viên duyệt toàn kho (bộ lọc kỹ năng, phần, dạng câu, trạng thái), xem trước và làm thử như học viên.
- **Mục đích:** Chọn bài phù hợp trước khi giao.
- **Đối tượng:** Giáo viên, admin (`mia_view_tests`, `mia_take_tests`).
- **Đầu vào:** Đăng nhập staff.
- **Xử lý:** Lượt làm thử lưu `mode = 'preview'`, gắn người làm là giáo viên; **loại khỏi** thống kê đề, dashboard, báo cáo học viên, đếm "lượt làm bài". Từ kho đề có nút "Giao bài" mở ASG-02 với đề đã chọn sẵn.
- **Đầu ra:** Màn làm bài đầy đủ công cụ; kết quả + giải thích.
- **Ngoại lệ:** Làm thử Writing/Speaking: **không** gọi chấm AI mặc định (tiết kiệm chi phí); có nút "Chấm thử bằng AI" (ghi chi phí vào `mia_ai_usage` với cờ preview). [OQ-W1-05]
- **Nghiệm thu:** Giáo viên làm thử 1 đề Reading → kết quả hiện; số "lượt làm" của đề và thống kê dashboard không tăng.

#### ACC-04 — Khung giờ học = thời hạn tài khoản
- **Mô tả:** Giữ nguyên cơ chế `Access`/`Security`: học viên chỉ đăng nhập trong khung 1–4 giờ do giáo viên/admin mở; hết khung không mở bài mới; được hoàn thành bài đang mở trong ân hạn 3 giờ.
- **Mục đích:** Đáp ứng "thời hạn tài khoản" (D-W1-02).
- **Đối tượng:** Học viên; giáo viên/admin mở khung.
- **Xử lý bổ sung:** Trang Bài được giao hiển thị "Giờ học còn lại: hh:mm" (từ `_mia_pw_until`). Khi còn ≤ 10 phút: banner cảnh báo + thông báo NTF-06.
- **Ngoại lệ:** Bài giao có hạn rơi vào lúc học viên không có khung giờ → bài vẫn chuyển "Quá hạn" theo BL-03; học viên làm được ở khung giờ sau (D-W1-09).
- **Nghiệm thu:** Hết khung giờ khi đang làm bài → vẫn nộp được trong 3 giờ; không mở được bài khác; banner 10 phút hiện đúng.

### 8.2. Giao bài (ASG)

#### ASG-01 — Khu vực "Bài tập" trong console giáo viên
- **Mô tả:** Mục menu mới "Bài tập" trong console (`/teacher/` và wp-admin Mia) gồm 3 tab: **Giao bài**, **Đang theo dõi** (danh sách bài giao), **Trực tiếp** (RT-03).
- **Mục đích:** Một nơi quản lý toàn bộ vòng đời bài giao.
- **Đối tượng:** Người có `mia_assign`.
- **Nghiệm thu:** Menu chỉ hiện với người có quyền; URL hash giữ bộ lọc (theo chuẩn console hiện tại).

#### ASG-02 — Giao bài hàng loạt (n đề × m học viên)
- **Mô tả:** Màn hình 2 cột: trái chọn đề (tìm kiếm, lọc kỹ năng/phần/dạng câu, giỏ đề đã chọn), phải chọn học viên (tìm, lọc lớp, ô "chọn cả lớp" chỉ là thao tác chọn nhanh từng học viên — không tạo bản ghi "giao cho lớp"). Thanh dưới: hạn nộp (tuỳ chọn, ngày + giờ, giờ Việt Nam), ghi chú cho học viên (≤ 500 ký tự), nút "Giao N bài cho M học viên" kèm xem trước số bản ghi sẽ tạo.
- **Mục đích:** OBJ-02.
- **Đối tượng:** `mia_assign`.
- **Đầu vào:** ≥ 1 đề `publish`, ≥ 1 học viên trạng thái `active` hoặc `pending`? → **chỉ `active`** (pending chưa được duyệt).
- **Xử lý:** Tạo 1 bản ghi `mia_assignments` cho mỗi cặp (đề, học viên) trong 1 transaction, cùng `batch_id`. Ghim `item_version` = phiên bản hiện tại của đề tại lúc giao. Bỏ qua cặp đã có bài giao `active` chưa nộp (BL-06) và báo lại. Tạo thông báo NTF-01 cho từng học viên. Ghi nhật ký `assign.create` (người giao, số lượng, batch).
- **Đầu ra:** Toast "Đã giao X bài; bỏ qua Y (đang có bài chưa nộp)". Danh sách chi tiết bỏ qua có thể mở xem.
- **Ngoại lệ:** Hạn ở quá khứ → lỗi "Hạn nộp phải sau thời điểm hiện tại". > 500 bản ghi/lần → lỗi "Tối đa 500 bài mỗi lần giao". Học viên bị khoá → không chọn được (hiển thị mờ, tooltip lý do).
- **Nghiệm thu:** Giao 5 đề × 10 học viên → 50 bản ghi, 10 học viên mỗi người 5 thông báo gộp (xem NTF-01); thao tác ≤ 6 bước (chọn đề ×1 bằng giỏ, chọn lớp ×1, đặt hạn, xác nhận).

#### ASG-03 — Danh sách bài giao & bộ lọc
- **Mô tả:** Bảng bài giao: học viên, đề, kỹ năng, người giao, ngày giao, hạn, trạng thái (BL-01), điểm (nếu có), trễ hạn (cờ), quyền xem (cờ). Lọc: học viên, lớp, kỹ năng, trạng thái, người giao, khoảng ngày, "chỉ quá hạn", "chờ chấm". Chọn nhiều → hành động hàng loạt: gia hạn, thu hồi, cấp/thu quyền xem, nhắc nhở (NTF-07).
- **Đối tượng:** `mia_assign` (xem), `mia_grant_review` (cấp quyền xem).
- **Nghiệm thu:** Lọc "Quá hạn" chỉ trả bài có `due_at < now` và chưa nộp; hành động hàng loạt áp đúng số dòng chọn và ghi nhật ký.

#### ASG-04 — Thu hồi bài
- **Mô tả:** Thu hồi 1 hoặc nhiều bài giao.
- **Xử lý:** Đặt `status = revoked`, `revoked_at`, `revoked_by`, lý do (tuỳ chọn). **Không xoá** bài giao, nháp, lượt làm, ghi âm, kết quả. Huỷ quyền xem kết quả liên quan (đặt `review_access = none`). Học viên nhận NTF-04. Nhật ký `assign.revoke`.
- **Đầu ra:** Bài biến mất khỏi danh sách học viên; giáo viên vẫn xem đầy đủ trong ASG-03 (lọc "Đã thu hồi") và lịch sử học viên.
- **Ngoại lệ:** Học viên đang làm → BL-05. Thu hồi bài đã nộp → vẫn cho phép (ẩn khỏi tóm tắt học viên), kết quả giữ nguyên trong thống kê.
- **Nghiệm thu:** Sau thu hồi: học viên mở URL đề → 404; API draft/attempt → 403; giáo viên xem được bài làm, câu trả lời, điểm; số dòng DB của attempt/draft không đổi.

#### ASG-05 — Khôi phục bài đã thu hồi
- **Mô tả:** Giáo viên khôi phục bài thu hồi (`status = active`) nếu học viên chưa có bài giao `active` khác cho cùng đề.
- **Nghiệm thu:** Khôi phục bài chưa nộp có nháp → học viên "Tiếp tục" được với câu trả lời cũ.

#### ASG-06 — Gia hạn / sửa hạn
- **Mô tả:** Đổi `due_at` (đặt mới, xoá hạn) cho 1 hoặc nhiều bài chưa nộp.
- **Xử lý:** Lưu lịch sử hạn (`due_history` JSON: giá trị cũ, người đổi, thời điểm). Nếu hạn mới > now và bài đang "Quá hạn" → trở về trạng thái tương ứng. Bài nộp trễ trước khi gia hạn **giữ cờ trễ** (không sửa lịch sử).
- **Nghiệm thu:** Gia hạn bài quá hạn chưa bắt đầu → hiển thị "Chưa bắt đầu"; lịch sử hạn ghi đủ.

#### ASG-07 — Giao lại (làm thêm lần)
- **Mô tả:** Với bài đã nộp, giáo viên "Giao lại" để học viên làm lần mới (D-W1-10: mỗi bài giao 1 lần làm).
- **Xử lý:** Tạo bản ghi bài giao mới (`parent_assignment_id` = bài cũ), ghim phiên bản đề hiện tại. Bài cũ và kết quả giữ nguyên.
- **Nghiệm thu:** Lịch sử học viên hiển thị 2 lần làm của cùng đề với 2 kết quả riêng.

#### ASG-08 — Nhiều giáo viên cùng giao
- **Mô tả:** Mọi người có `mia_assign` giao được cho học viên trong phạm vi (D-W1-04). Mỗi bài giao ghi `assigned_by`; mọi giáo viên trong phạm vi đều thấy, gia hạn, thu hồi được bài do giáo viên khác giao.
- **Ngoại lệ:** Hai giáo viên giao cùng đề cho cùng học viên gần như đồng thời → ràng buộc duy nhất (DB-01) đảm bảo chỉ 1 bản ghi active chưa nộp; người sau nhận "bỏ qua".
- **Nghiệm thu:** Giáo viên B thu hồi bài do A giao → thành công, nhật ký ghi B.

### 8.3. Kết quả & lịch sử (HIS)

#### HIS-01 — Học viên xem kết quả ngay sau khi nộp (một lần)
- **Mô tả:** Theo D-W1-03: ngay sau khi nộp, học viên thấy màn kết quả **đầy đủ như hiện tại** (điểm/band, đáp án đúng, giải thích, transcript, bằng chứng, kết quả AI Writing/Speaking khi có). Khi rời màn đó, học viên **không mở lại được** trừ khi được cấp quyền xem (HIS-03).
- **Xử lý:** Sau khi nộp, server cấp một "phiếu xem kết quả" gắn với (attempt, session token hiện tại), hiệu lực tới khi học viên rời trang hoặc tối đa **[OQ-W1-01: đề xuất 30 phút]**, phục vụ cả polling chấm AI. `GET attempts/{id}` với học viên PHẢI kiểm tra: (phiếu còn hiệu lực) HOẶC (`review_access = granted`). `/my/<attempt>/` áp cùng quy tắc.
- **Ngoại lệ:** Writing/Speaking: AI chưa chấm xong khi học viên rời trang → học viên không xem được kết quả AI cho tới khi được cấp quyền; giáo viên thấy trạng thái "AI đã chấm — học viên chưa xem" trong ASG-03. [OQ-W1-02]
- **Nghiệm thu:** Nộp bài → thấy đầy đủ; tải lại trang sau khi phiếu hết hạn hoặc mở lại `/my/<id>/` → thông báo "Kết quả đã đóng. Hãy hỏi giáo viên nếu muốn xem lại." và API trả 403.

#### HIS-02 — Trang lịch sử của học viên
- **Mô tả:** `/my/` chỉ liệt kê lượt làm có `review_access = granted`; mặc định trống với nội dung "Giáo viên chưa mở bài nào để bạn xem lại."
- **Nghiệm thu:** Học viên có 5 lượt làm, 1 được cấp → `/my/` hiện đúng 1.

#### HIS-03 — Cấp / thu quyền xem lại
- **Mô tả:** Giáo viên cấp quyền xem lại cho 1 hoặc nhiều bài giao, chọn mức: **Điểm** (chỉ điểm/band, nhận xét giáo viên) hoặc **Đầy đủ** (đáp án, giải thích, transcript, bài mẫu); thời hạn xem: không hạn hoặc tới ngày X.
- **Xử lý:** Lưu `review_access`, `review_level`, `review_until`, người cấp; NTF-05 cho học viên. Thu quyền → đặt về `none` ngay.
- **Ngoại lệ:** Bài bị thu hồi → không cấp được (phải khôi phục trước).
- **Nghiệm thu:** Cấp mức "Điểm" → học viên không thấy đáp án/giải thích trong UI lẫn JSON API.

#### HIS-04 — Lịch sử đầy đủ cho giáo viên
- **Mô tả:** Ngăn chi tiết học viên có tab "Lịch sử bài tập": mọi bài giao (kể cả thu hồi, quá hạn), mọi lượt làm, nháp đang dở, câu trả lời từng câu, điểm, nhận xét AI/giáo viên, mốc thời gian (giao, bắt đầu, lần lưu cuối, nộp), cờ trễ, dòng thời gian sự kiện realtime (RT-01) cho Reading/Listening.
- **Nghiệm thu:** Bài thu hồi khi đang làm vẫn hiển thị nháp và sự kiện chọn đáp án.

### 8.4. Theo dõi thời gian thực (RT)

#### RT-01 — Ghi sự kiện chọn đáp án (Reading/Listening)
- **Mô tả:** Mỗi khi học viên chọn/đổi/xoá đáp án (choice, multi_choice, select, gap), client gửi sự kiện tới `POST /mia-core/v1/live/answer`.
- **Xử lý:** Client gộp sự kiện trong 700 ms (debounce theo câu), mỗi sự kiện gồm `assignment_id`, `question_key`, `value`, `client_seq` (tăng dần), `client_at`. Server: kiểm tra quyền (SEC-04), ghi vào `mia_live_events` (append-only), cập nhật trạng thái câu trong nháp (`answers`, `saved_at`), trả `saved_seq`. Không chấm đúng/sai ở response cho học viên.
- **Trạng thái đáp án (định nghĩa bắt buộc):**
  | Trạng thái | Định nghĩa | Nơi thấy |
  |---|---|---|
  | Đang chọn | Đã chọn trên trình duyệt, chưa được server xác nhận lưu | Học viên (chấm tròn rỗng "đang lưu"); giáo viên **không** thấy |
  | Đã lưu | Server đã ghi sự kiện (có `saved_seq`) | Học viên (dấu tích nhỏ); giáo viên thấy ngay |
  | Đã xác nhận | Đáp án nằm trong bài đã nộp (`mia_attempts`) | Giáo viên, kết quả |
  | Đúng / Sai | Server so với đáp án của phiên bản đề đã ghim; **chỉ trả cho giáo viên** khi ở trạng thái Đã lưu; cho học viên chỉ sau khi nộp | Giáo viên |
- **Ngoại lệ:** Sự kiện đến sai thứ tự → bỏ sự kiện có `client_seq` nhỏ hơn giá trị đã lưu cho câu đó. Mất mạng → RT-02. Bài đã nộp/thu hồi → 409/403, client dừng gửi.
- **Nghiệm thu:** Chọn đáp án → giáo viên thấy trong ≤ 5 giây (p95, 30 học viên đồng thời); đổi đáp án 3 lần → dòng thời gian có 3 sự kiện, trạng thái cuối đúng.

#### RT-02 — Chống mất dữ liệu khi mất kết nối
- **Mô tả:** Hàng đợi sự kiện trong `localStorage` (khoá theo assignment); gửi lại theo thứ tự khi có mạng; giữ cơ chế lưu nháp 8 giây + khi ẩn tab hiện tại.
- **Xử lý:** UI hiển thị "Mất kết nối — câu trả lời được giữ trên máy" khi có sự kiện chưa lưu > 10 giây. Nộp bài khi còn sự kiện chưa gửi → gửi kèm toàn bộ answers trong request nộp (server dùng answers trong request nộp là nguồn sự thật cuối).
- **Nghiệm thu:** Ngắt mạng 2 phút, chọn 5 đáp án, nối lại → 5 sự kiện được lưu đúng thứ tự; nộp khi offline rồi online → nộp thành công, không mất câu.

#### RT-03 — Màn theo dõi trực tiếp (giáo viên)
- **Mô tả:** Tab "Trực tiếp": danh sách học viên đang làm bài (có hoạt động ≤ 2 phút). Chọn 1 học viên → lưới câu hỏi của đề: mỗi ô = số câu, màu theo trạng thái (chưa làm / đã lưu-đúng / đã lưu-sai / bỏ qua), câu hiện tại được đánh dấu (câu có sự kiện gần nhất hoặc đang focus nếu client gửi `focus`), đáp án đang lưu, thời điểm, tiến độ x/y, thời gian đã làm/còn lại.
- **Xử lý:** Poll `GET /mia-core/v1/admin/live/assignments?since=<cursor>` mỗi **3 giây** khi tab hiển thị (dừng khi ẩn); server chỉ trả thay đổi sau cursor.
- **Ngoại lệ:** Học viên mất kết nối > 60 giây → nhãn "Mất kết nối"; > 5 phút không hoạt động → rời danh sách "đang làm" (vẫn ở ASG-03 là "Đang thực hiện").
- **Nghiệm thu:** 30 học viên test giả lập đồng thời, mỗi người 1 sự kiện/10 giây: màn giáo viên cập nhật đúng; thời gian phản hồi API poll p95 ≤ 800 ms trên Hostinger production.

#### RT-04 — Theo dõi Writing/Speaking
- **Mô tả:** Với bài Writing/Speaking, màn trực tiếp hiển thị: đang làm (thời gian), Writing: số từ hiện tại theo nháp (cập nhật theo chu kỳ lưu nháp 8 giây), Speaking: câu/phần đang ghi, số bản ghi đã tải lên; trạng thái: Chưa bắt đầu / Đang làm / Đã nộp / Đang chấm AI / AI đã chấm / Giáo viên đã chấm / AI lỗi.
- **Xử lý:** Chỉ chấm (AI hoặc giáo viên) sau khi nộp (giữ `Ai_Grader::queue` trên `mia_attempt_submitted`). Giáo viên mở xem nội dung nháp Writing đang viết (chỉ đọc).
- **Nghiệm thu:** Học viên gõ 120 từ → giáo viên thấy ~120 (sai số theo chu kỳ 8 giây); trước khi nộp không có bản ghi `mia_ai_usage` nào cho lượt đó.

### 8.5. Dashboard giáo viên (DSH)

#### DSH-01 — Trang tổng quan giáo viên (tinh gọn)
- **Mô tả:** Một trang, tối đa 4 khu vực, không thêm tab: (1) **Cần chú ý** (danh sách hành động), (2) **Đang làm bài** (rút gọn RT-03), (3) **Tiến độ bài giao** (tỉ lệ hoàn thành 7 ngày theo lớp), (4) **Học viên cần hỗ trợ** (DSH-03).
- **Nghiệm thu:** Mọi số liệu có liên kết tới danh sách chi tiết đã lọc tương ứng.

#### DSH-02 — Hồ sơ năng lực học viên
- **Mô tả:** Trong ngăn chi tiết học viên: band/tỉ lệ đúng theo 4 kỹ năng (lần gần nhất, TB 5 lần, xu hướng); tỉ lệ đúng theo dạng câu hỏi (tận dụng `mia_attempt_answers.question_type`, `Mia_weak_types`); tiêu chí Writing/Speaking (TR/CC/LR/GR, FC/PR/LR/GR) theo thời gian; thời gian làm so với thời lượng chuẩn; tỉ lệ nộp đúng hạn.
- **Quy tắc dữ liệu:** Chỉ dùng lượt làm `mode != preview`, đã chấm (`graded`, `ai_graded`, `approved`). Điểm Writing/Speaking: ưu tiên điểm giáo viên (`approved`), nếu chưa có dùng điểm AI và **gắn nhãn "AI"**.
- **Ngoại lệ:** < 3 lượt làm trong một dạng câu → hiển thị "Chưa đủ dữ liệu (n/3)" thay vì tỉ lệ.
- **Nghiệm thu:** Với bộ dữ liệu test cố định, các tỉ lệ khớp tính tay; dạng câu < 3 lượt hiện "Chưa đủ dữ liệu".

#### DSH-03 — Cảnh báo & gợi ý có căn cứ
- **Mô tả:** Bộ luật xác định (rule-based), mỗi thẻ hiển thị **căn cứ** (số liệu + liên kết lượt làm):
  | Mã | Điều kiện | Gợi ý |
  |---|---|---|
  | AL-01 | ≥ 2 bài quá hạn chưa bắt đầu | Nhắc học viên / mở khung giờ học |
  | AL-02 | Dạng câu có tỉ lệ đúng < 50% trên ≥ 3 lượt | Giao thêm đề có dạng câu này (nút mở ASG-02 lọc sẵn dạng câu) |
  | AL-03 | Band kỹ năng giảm ≥ 1.0 so với TB 3 lần trước | Xem lại 3 lượt gần nhất |
  | AL-04 | Không hoạt động ≥ 7 ngày nhưng có bài giao chưa làm | Liên hệ học viên |
  | AL-05 | Thời gian làm < 40% thời lượng chuẩn và tỉ lệ đúng < 40% | Có thể làm qua loa |
  | AL-06 | Writing/Speaking AI chấm xong, giáo viên chưa duyệt > 48 giờ | Duyệt bài |
  | AL-07 | Học viên bị cảnh báo vi phạm màn hình trong khung giờ | Xem nhật ký bảo mật |
- **AI (tuỳ chọn, có kiểm soát):** Nút "Tóm tắt bằng AI" tạo đoạn nhận xét từ **chỉ** dữ liệu đã hiển thị; output gắn nhãn "Do AI soạn — cần giáo viên kiểm tra", trích dẫn số liệu dùng; không lưu vào hồ sơ trừ khi giáo viên bấm Lưu (vào `mia_report`, trạng thái nháp). [OQ-W1-06: dùng OpenAI (khoá hiện có) hay tắt]
- **Ngoại lệ:** Không có dữ liệu → không tạo thẻ (không suy đoán).
- **Nghiệm thu:** Mỗi luật có test dữ liệu đúng/sai biên; thẻ luôn có liên kết căn cứ; tắt dữ liệu → không có thẻ.

### 8.6. Thông báo (NTF)

Kênh duy nhất: **trong hệ thống** (chuông ở thanh trên trang học viên + danh sách thông báo). Không SMS/email/Zalo.

| ID | Sự kiện | Người nhận | Nội dung tối thiểu | Thời điểm |
|---|---|---|---|---|
| NTF-01 | Bài mới được giao | Học viên | "Bạn có N bài mới" (gộp theo batch), tên đề, hạn | Ngay khi giao |
| NTF-02 | Bài sắp hết hạn | Học viên | Tên đề, còn X giờ | 24 giờ và 2 giờ trước hạn (chỉ bài chưa nộp) |
| NTF-03 | Bài quá hạn | Học viên; giáo viên giao | Tên đề, "đã quá hạn, vẫn có thể làm" | Khi qua hạn (cron 15 phút) |
| NTF-04 | Bài bị thu hồi | Học viên | Tên đề | Ngay khi thu hồi |
| NTF-05 | Được mở xem lại kết quả | Học viên | Tên đề, mức xem, hạn xem | Ngay |
| NTF-06 | Giờ học sắp hết | Học viên | Còn 10 phút | Khi còn 10 phút |
| NTF-07 | Giáo viên nhắc nhở | Học viên | Lời nhắc (≤ 200 ký tự) | Thủ công |
| NTF-08 | Học viên nộp bài | Giáo viên giao | Học viên, đề, điểm/“chờ chấm” | Ngay (chuông staff hiện có) |
| NTF-09 | Bài được giáo viên chấm xong | Học viên | "Bài X đã được chấm" — **không** kèm điểm nếu chưa được cấp quyền xem | Khi `approved` |

- **Xử lý chung:** Bảng `mia_notifications`; học viên lấy qua `GET /mia-core/v1/notifications` (poll 60 giây khi trang mở + khi tải trang), đánh dấu đã đọc. Giữ 90 ngày rồi xoá.
- **Nghiệm thu:** Mỗi sự kiện tạo đúng 1 thông báo cho đúng người; NTF-02 không gửi lặp; bài đã nộp không nhận NTF-02/03.

### 8.7. Bảo mật (SEC) — xem thêm mục 17

#### SEC-01 — Tường đăng nhập hoàn chỉnh
- **Mô tả:** Khi chưa đăng nhập chỉ truy cập được: `/login/`, `/register/`, `POST /mia-core/v1/access/wait` (cookie chờ), tài nguyên tĩnh **của theme/plugin** cần cho 2 trang đó (CSS/JS/font/logo), `robots.txt`, và các endpoint máy-với-máy có xác thực riêng (giữ: MCP, OAuth + `/.well-known/oauth-*`, Data API, export/backup, raw — D-W1-08).
- **Xử lý:** `robots.txt` trả `Disallow: /`. Trang chủ `/` chuyển về `/login/`. `/mia-core/v1/status` chỉ trả `{"ok":true}` khi chưa đăng nhập (phiên bản/commit chỉ cho admin).
- **Nghiệm thu:** Chạy danh mục kiểm thử TC-SEC (mục 24) không cookie → mọi URL ngoài danh sách cho phép trả 302 tới `/login/` (trang) hoặc 401 (REST/AJAX) hoặc 403 (file).

#### SEC-02 — Không lộ nội dung đề qua REST core
- **Mô tả:** Khắc phục SEC-F01: không người dùng nào ngoài người có `edit_posts` đọc được `meta._mia_content`, `_mia_source*`, `_mia_tags_hash` qua `/wp/v2/mia-items`, `/wp/v2/search`, `/wp/v2/types`, hay endpoint core khác.
- **Xử lý (yêu cầu kết quả, không áp đặt cách làm):** Học viên nhận 401/403 với `/wp/v2/mia-items*`; meta nhạy cảm chỉ trả trong ngữ cảnh `edit` cho người có quyền sửa. Rà các route core khác (`/wp/v2/users`, `/wp/v2/media`, `/wp/v2/comments`, taxonomy `mia_tag`) để học viên không liệt kê được người dùng, media, nguồn.
- **Nghiệm thu:** Tài khoản học viên: `GET /wp-json/wp/v2/mia-items?per_page=100` → 403; `GET /wp-json/wp/v2/users` → không quá chính mình; `GET /wp-json/wp/v2/media` → 403. Giáo viên (không `edit_posts`): `mia-items` không chứa `_mia_content`.

#### SEC-03 — Bảo vệ file media và file tĩnh nhạy cảm
- **Mô tả:** Khắc phục SEC-F02: audio, ảnh, PDF của đề trong `uploads/` và cache `uploads/mia-tts/` không tải được khi chưa đăng nhập; học viên chỉ tải được media của đề đang được giao (hoặc đã được cấp quyền xem).
- **Xử lý:** Chặn truy cập trực tiếp ở web server cho thư mục media đề (Hostinger hỗ trợ `.htaccess`; xác minh LiteSpeed/hcdn tôn trọng quy tắc); phục vụ qua PHP gatekeeper kiểm tra session + quyền, hỗ trợ `Range` (tua audio), `Cache-Control: private`, không để CDN cache công khai. Logo/ảnh giao diện của theme vẫn công khai. Đường dẫn trong `_mia_content` được viết lại khi render (không đổi dữ liệu gốc).
- **Ngoại lệ:** File lớn (audio > 20 MB) → stream theo khối; lỗi đọc → 404.
- **Nghiệm thu:** URL media đề lấy từ một lượt làm → không cookie: 403; học viên khác không được giao đề đó: 403; học viên được giao: 200 và tua audio được (206). Hiệu năng: tải audio 10 MB ≤ 3 giây trên kết nối 50 Mbps.

#### SEC-04 — Kiểm tra quyền theo bài giao ở mọi API học viên
- **Mô tả:** Mọi endpoint học viên dùng (attempts, drafts, recordings, tts, attempts/{id}/ai, lookup, vocab với `item_id`, live/answer, issues báo lỗi đề) PHẢI kiểm tra (học viên, assignment, item) hợp lệ và trạng thái cho phép.
- **Nghiệm thu:** Ma trận test: 9 endpoint × 5 trạng thái (không giao, active, revoked, submitted, đề không publish) → kết quả đúng bảng mong đợi (mục 24, TC-SEC-04).

#### SEC-05 — Phát hiện vi phạm cho giáo viên
- **Mô tả:** Áp cho role `mia_teacher` (không áp admin, `mia_agent`, MCP, Data API) 3 cơ chế (D-W1-05):
  | Cơ chế | Ngưỡng giáo viên | Ghi chú |
  |---|---|---|
  | 2 phiên ở 2 IP khác nhau cùng hoạt động | Cùng cửa sổ với học viên (`mia_ip_window`, mặc định 5 phút) | Khoá ngay |
  | Request dồn dập | Option riêng `mia_rate_min_staff` (mặc định **[OQ-W1-03]**, đề xuất 120/phút) | Không tính route console poll/live/notifications |
  | Mở nhiều đề khác nhau | Option riêng `mia_rate_tests_staff` (đề xuất 60 đề/10 phút) | Chỉ đếm mở trang làm đề/xem trước |
  | Vi phạm màn hình (PrintScreen, snip, in, lưu, DevTools) | `mia_viol_max` (mặc định **3**, như học viên) | Đếm theo **cửa sổ 24 giờ** (giáo viên không có khung giờ học) [OQ-W1-04]; lần 1–2 cảnh báo |
- **Xử lý:** `guard.js` (chặn copy/chuột phải/in, watermark, 1 tab, báo vi phạm) nạp cho giáo viên trên **trang làm đề/xem trước và trang kho đề**; **không** nạp ở console quản lý (để giáo viên sao chép tên/ghi chú học viên). [OQ-W1-07]
- **Nghiệm thu:** Giáo viên test bấm PrintScreen 3 lần trên trang đề → bị khoá; mở 61 đề trong 10 phút → khoá; dùng 2 IP đồng thời → khoá.

#### SEC-06 — Khoá giáo viên: chấm dứt mọi phiên và token
- **Mô tả:** Khi giáo viên bị khoá (tự động hoặc admin): `_mia_status = locked`, ghi `_mia_lock` (lý do, chi tiết, IP, thời điểm), **huỷ mọi session** (kể cả cookie 1 năm), **vô hiệu hoá Application Passwords và OAuth token** của người đó, ghi sự kiện bảo mật (method `SECURITY`), cảnh báo admin trong console + email (như học viên).
- **Xử lý:** Kiểm tra trạng thái khoá ở **mỗi request** đã xác thực (cookie, Application Password, Bearer) → 401/đăng xuất. Đăng nhập bằng mật khẩu đúng khi đang khoá → thông báo "Tài khoản đã bị khoá vì lý do bảo mật. Liên hệ quản trị viên."
- **Nghiệm thu:** Sau khoá: trình duyệt khác đang đăng nhập bị đăng xuất ở request kế tiếp; gọi REST bằng Application Password cũ → 401; Bearer cũ → 401.

#### SEC-07 — Mở khoá giáo viên chỉ bởi admin
- **Mô tả:** Danh sách "Tài khoản bị khoá" trong console có tab Giáo viên; nút Mở khoá chỉ hiện với `mia_unlock_staff`. Giáo viên có `mia_lock_students` **không** mở khoá được giáo viên khác hoặc chính mình.
- **Xử lý:** Mở khoá: xoá dữ liệu khoá + bộ đếm vi phạm; **không** khôi phục Application Password/OAuth token đã thu hồi (phải tạo mới). Nhật ký `staff.unlock`.
- **Nghiệm thu:** Giáo viên gọi API mở khoá giáo viên → 403; admin mở khoá → giáo viên đăng nhập lại được.

#### SEC-08 — Giữ nguyên cơ chế học viên
- **Mô tả:** Không đổi ngưỡng học viên (`mia_rate_min` 60/phút, `mia_rate_tests` 15/10 phút, `mia_ip_window` 5 phút, `mia_viol_max` 3/khung giờ, throttle 5 lần sai/15 phút). Bổ sung: route `live/answer` và `notifications` được xếp vào nhóm route làm bài (không tính rate) nhưng có giới hạn riêng `live/answer` ≤ 120 sự kiện/phút/học viên (vượt → 429, không khoá).
- **Nghiệm thu:** Hồi quy `tools/ai-smoke.php` (phần bảo mật) PASS; học viên làm bài 40 câu nhanh không bị khoá.

#### SEC-09 — Gia cố nền
- Tắt `xmlrpc.php` (trả 403) trừ khi có lý do sử dụng [đã kiểm tra: code không dùng].
- Header: `X-Frame-Options: SAMEORIGIN` (hoặc CSP `frame-ancestors 'self'`), `Referrer-Policy: same-origin`, `X-Content-Type-Options: nosniff`, `Strict-Transport-Security` (sau khi xác nhận HTTPS toàn site), `Cache-Control: private, no-store` cho mọi trang đã đăng nhập; đảm bảo CDN Hostinger không cache trang/REST có cookie đăng nhập.
- Xác định IP thật sau CDN (SEC-F07): cấu hình `mia_client_ip` theo header tin cậy của Hostinger (chỉ khi request đến từ dải IP CDN), có test.
- **Nghiệm thu:** Quét header trên 5 trang mẫu đủ các header; `xmlrpc.php` → 403; hai học viên sau cùng một CDN node không bị khoá nhầm vì trùng IP CDN.

#### SEC-10 — Bộ kiểm thử bảo mật tự động
- **Mô tả:** Script `tools/security-smoke.php` (hoặc tương đương) chạy được local và chế độ đọc trên production với tài khoản test, bao phủ 9 kịch bản yêu cầu (mục 24).
- **Nghiệm thu:** Script chạy PASS toàn bộ trước mỗi lần deploy đợt này.

#### SEC-11 — Rủi ro chấp nhận: Data API và backup
- **Mô tả:** Theo D-W1-08 không thay đổi Data API, `/export`, `/backup`. Phiếu yêu cầu chỉ bắt buộc: (1) không làm yếu thêm; (2) mọi lần dùng tiếp tục được ghi nhật ký; (3) trang Cài đặt hiển thị cảnh báo rõ khi Data API đang bật.
- **Nghiệm thu:** Không có thay đổi hành vi Data API trong diff; cảnh báo hiển thị khi bật.

### 8.8. Ẩn thương hiệu nguồn (BRD)

#### BRD-01 — Lọc "YouPass" khi hiển thị
- **Mô tả:** Theo D-W1-06: không sửa dữ liệu; mọi nơi render cho giao diện (học viên và giáo viên) áp bộ lọc thương hiệu nguồn.
- **Phạm vi bắt buộc:** tiêu đề đề (danh sách, màn làm bài, `<title>`, kết quả, lịch sử, thông báo, console, tìm nhanh Ctrl+K, dashboard, MCP **không** áp), nhãn bộ lọc "Nguồn tài liệu" và tên term `mia_tag`, nội dung HTML trong `_mia_content` (tiêu đề phần, hướng dẫn) nếu có chuỗi nguồn, thuộc tính `alt`, thông báo lỗi.
- **Quy tắc lọc:** Bảng ánh xạ cấu hình được (admin): mặc định `"[YouPass Collect] - " → ""`, `"YouPass Collect" → "Collect"`, `"YouPass Simulation" → "Simulation"`, `"YouPass Collect đề thi" → "Đề thi sưu tầm"`, rồi xoá mọi chuỗi còn lại khớp `/you\s*pass/i` và chuẩn hoá khoảng trắng/dấu gạch đầu. [OQ-W1-08: nhãn thay thế chính xác]
- **Ngoại lệ & giới hạn đã chấp nhận:** Slug URL (`/test/youpass-13438/`) **vẫn chứa "youpass"** (quyết định không đổi dữ liệu) → hiển thị trên thanh địa chỉ. Ghi vào rủi ro R-07. Export dữ liệu cho admin giữ nguyên nguồn (không phải giao diện).
- **Nghiệm thu:** Crawl có xác thực (giáo viên + học viên test) 50 trang mẫu và các JSON API giao diện → 0 kết quả `/you\s*pass/i` trong nội dung hiển thị (trừ URL/href).

#### BRD-02 — Ẩn meta nguồn khỏi payload giao diện
- **Mô tả:** `_mia_source`, `_mia_source_url`, `_mia_source_rev`, `_mia_tags_hash`, URL `cms.youpass.vn` không xuất hiện trong HTML/JS/JSON gửi tới trình duyệt của học viên hoặc giáo viên (MCP/Data API/export cho admin được giữ).
- **Nghiệm thu:** Tìm `youpass:` và `cms.youpass.vn` trong `MIA_EXAM`, danh sách đề, console API → 0 kết quả.

### 8.9. Giao diện (UI) — chi tiết mục 15–16

#### UI-01 — Giao diện học viên
Trang: Đăng nhập/Đăng ký/Chờ duyệt · Bài được giao (ACC-01) · Màn làm bài (giữ đầy đủ công cụ hiện có) · Kết quả (HIS-01) · Xem lại (HIS-02) · Sổ từ vựng (giữ) · Thông báo. Thanh trên: logo MIA, chuông, giờ học còn lại, tài khoản.
**Nghiệm thu:** Mọi chức năng hiện có của màn làm bài (highlight, ghi chú, tra từ, sổ từ vựng, cỡ chữ, bảo vệ mắt, đánh dấu câu, 2 giao diện Luyện tập/Thi thật) vẫn hoạt động (hồi quy `tools/smoke.php` + checklist thủ công).

#### UI-02 — Giao diện giáo viên
Console giữ kiến trúc SPA; menu tối đa: Tổng quan · Bài tập (Giao bài / Đang theo dõi / Trực tiếp) · Học viên · Lớp học · Chấm bài · Kho đề · Báo cáo · (admin: Đội ngũ, Nhật ký, Cài đặt). Không thêm tab trong Tổng quan.
**Nghiệm thu:** Tất cả trang console hiện có hoạt động sau redesign (hồi quy `tools/admin-smoke.php`).

## 9. Non-functional Requirements

| ID | Yêu cầu | Tiêu chí |
|---|---|---|
| NFR-01 | Hiệu năng trang học viên | TTFB ≤ 800 ms, LCP ≤ 2,5 s (4G, trang Bài được giao) |
| NFR-02 | Realtime | Độ trễ chọn đáp án → màn giáo viên ≤ 5 s p95; API live ≤ 800 ms p95 |
| NFR-03 | Tải đồng thời | 30 học viên làm bài + 10 giáo viên mở console mà không lỗi 5xx, CPU/entry process trong giới hạn gói Hostinger (đo khi kiểm thử tải) |
| NFR-04 | Toàn vẹn dữ liệu | Không mất câu trả lời đã "Đã lưu"; nộp bài là thao tác idempotent (gửi lại không tạo lượt trùng) |
| NFR-05 | Tương thích | Chrome, Edge, Safari, Firefox 2 phiên bản gần nhất; iOS 16+, Android 10+; giao diện học viên dùng tốt từ 360 px |
| NFR-06 | Trợ năng | WCAG 2.2 AA cho trang học viên (tương phản, focus, nhãn form, bàn phím) |
| NFR-07 | Ngôn ngữ | Mọi chuỗi mới có bản dịch `vi` trong `.po`; mặc định tiếng Việt, `?lang=en` |
| NFR-08 | Nhật ký | Mọi thao tác giao/thu hồi/gia hạn/cấp quyền xem/khoá/mở khoá ghi `mia_data_log` (ai, lúc nào, đối tượng, IP) |
| NFR-09 | Múi giờ | Lưu UTC; hiển thị & nhập theo `Asia/Ho_Chi_Minh` (UTC+7) |
| NFR-10 | Chuẩn code | Theo `intelligence/conventions/wordpress.md`: PHP 8.3, `declare(strict_types=1)`, escape output, prepared SQL, text domain `mia-core` |

## 10. Business Logic

**BL-01 — Trạng thái hiển thị bài giao** (tính từ dữ liệu, không lưu trùng):

| Trạng thái | Điều kiện | Học viên thấy |
|---|---|---|
| Đã thu hồi | `status = revoked` | Không |
| Chưa bắt đầu | active, không nháp, không lượt nộp, (không hạn hoặc `due_at ≥ now`) | Có |
| Đang thực hiện | active, có nháp/sự kiện, chưa nộp, (không hạn hoặc `due_at ≥ now`) | Có |
| Quá hạn | active, chưa nộp, `due_at < now` (kể cả đang làm dở) | Có (nhãn đỏ "Quá hạn — vẫn có thể làm") |
| Đã nộp | đã nộp, lượt làm ở `pending_review`, `ai_grading`, `ai_failed`, `ai_draft` | Có (7 ngày, dạng tóm tắt) |
| Đã hoàn thành | đã nộp, lượt làm ở `graded`, `ai_graded`, `approved` | Có (7 ngày, dạng tóm tắt) |

Cờ phụ: **Trễ hạn** = `submitted_at > due_at` tại thời điểm nộp (bất biến sau đó). **Có quyền xem** = `review_access = granted` và (`review_until` rỗng hoặc ≥ now).

**BL-02 — Thời hạn:** Thời hạn tài khoản = khung giờ học (`_mia_pw_until`) và thời hạn bài (`due_at`) **độc lập**. Hạn bài lưu UTC, giáo viên nhập theo giờ Việt Nam; mặc định giờ là 23:59 nếu chỉ chọn ngày. Hạn so sánh theo giây.

**BL-03 — Quá hạn (D-W1-09):** Bài quá hạn (chưa bắt đầu hoặc đang làm) **vẫn bắt đầu/tiếp tục và nộp được**; nộp sau hạn → cờ Trễ hạn. Không bao giờ tự xoá nháp/dữ liệu khi quá hạn.

**BL-04 — Một lần làm/bài giao (D-W1-10):** Bài giao có tối đa 1 lượt nộp. Nộp xong nút "Bắt đầu" biến mất. "Làm lại" chỉ qua ASG-07. Nút "Làm lại" (`restart=1`) hiện tại PHẢI ẩn với học viên; học viên được "Bắt đầu lại" nháp **trước khi nộp** (xoá nháp, giữ sự kiện realtime cũ trong log).

**BL-05 — Thu hồi khi đang làm:** Ở request kế tiếp (lưu nháp, sự kiện, nộp) server trả 403 `mia_revoked`; màn làm bài hiện "Bài đã được giáo viên thu hồi" và chuyển về trang Bài được giao. Nháp và sự kiện đã lưu được giữ; câu trả lời chưa lưu trong `localStorage` được gửi kèm một lần vào endpoint `drafts/{assignment}/final-snapshot` để giáo viên xem (không tạo lượt nộp). [OQ-W1-09]

**BL-06 — Chống trùng:** Một (học viên, đề) có tối đa **1 bài giao `active` chưa nộp**. Giao trùng → bỏ qua, báo lại.

**BL-07 — Phiên bản đề:** Bài giao ghim `item_version` lúc giao. Nếu đề được sửa (phiên bản mới) trước khi học viên bắt đầu → vẫn dùng phiên bản đã ghim (đảm bảo đồng nhất với các học viên khác cùng batch). Nháp không bị xoá vì đề đổi phiên bản (khác hành vi hiện tại của `enqueue_exam`).

**BL-08 — Khung giờ học vs bài giao:** Hết khung giờ học khi đang làm → ân hạn 3 giờ chỉ cho bài đang mở có nháp (giữ `Security::guard_page`); thêm điều kiện: nháp đó thuộc bài giao `active`.

**BL-09 — Bài không còn khả dụng:** Đề chuyển khỏi `publish` sau khi giao → học viên thấy "Bài không còn khả dụng" (không mở được), giáo viên thấy cảnh báo trong ASG-03; khi đề publish lại → tự trở lại bình thường.

**BL-10 — Kết quả cho học viên:** Theo HIS-01/HIS-03. Nguồn điểm hiển thị: điểm giáo viên (nếu `approved`) thay điểm AI.

## 11. User Flows

**UF-01 Giáo viên giao bài:** Đăng nhập → Bài tập › Giao bài → tìm/lọc đề → thêm vào giỏ (hoặc từ Kho đề bấm "Giao bài") → chọn học viên (lọc lớp, chọn nhanh cả lớp, bỏ bớt) → đặt hạn (tuỳ chọn) + ghi chú → xem trước "Giao 5 bài × 10 học viên = 50 (bỏ qua 2)" → Xác nhận → toast + chuyển tab Đang theo dõi lọc theo batch.

**UF-02 Học viên làm bài:** Đăng nhập (trong khung giờ) → Bài được giao (chuông báo bài mới) → Bắt đầu → chọn giao diện Luyện tập/Thi thật → làm bài (mỗi lựa chọn hiện "đang lưu" → "đã lưu") → Nộp → màn kết quả đầy đủ (một lần) → Về danh sách (bài chuyển "Đã hoàn thành"/"Đã nộp").

**UF-03 Giáo viên theo dõi trực tiếp:** Bài tập › Trực tiếp → danh sách đang làm → chọn học viên → lưới câu hỏi cập nhật mỗi 3 giây → bấm câu xem lịch sử chọn đáp án của câu.

**UF-04 Thu hồi:** Đang theo dõi → chọn dòng → Thu hồi → xác nhận (hiện "Dữ liệu bài làm được giữ lại") → học viên nhận thông báo.

**UF-05 Cấp quyền xem lại:** Đang theo dõi (lọc Đã hoàn thành) → chọn → "Cho xem lại" → mức Điểm/Đầy đủ, hạn → học viên thấy trong `/my/`.

**UF-06 Giáo viên bị khoá:** Vi phạm lần 3 → request trả về trang đăng nhập "Tài khoản bị khoá…" → mọi thiết bị đăng xuất → admin nhận email + chuông → admin mở Tài khoản bị khoá › Giáo viên → xem lý do → Mở khoá → giáo viên đăng nhập lại.

**UF-07 Mất mạng khi làm bài:** chọn đáp án → biểu tượng "chưa lưu" → banner sau 10 s → có mạng → tự gửi hàng đợi → biểu tượng chuyển "đã lưu".

## 12. Data Structure

**Bài giao** (`assignment`): id · item_id · item_version · student_id · assigned_by · assigned_at · batch_id · due_at (UTC, null) · due_history (JSON) · note · status (`active`/`revoked`) · revoked_at · revoked_by · revoke_reason · parent_assignment_id · attempt_id (null tới khi nộp) · started_at · last_activity_at · submitted_at · is_late · review_access (`none`/`granted`) · review_level (`score`/`full`) · review_until · review_granted_by · review_granted_at.

**Sự kiện realtime** (`live_event`): id · assignment_id · student_id · item_id · question_key · event (`answer`/`clear`/`focus`) · value (JSON, ≤ 2 KB) · client_seq · client_at · server_at.

**Thông báo** (`notification`): id · user_id · type (NTF-xx) · assignment_id (null) · payload (JSON) · created_at · read_at.

**Phiếu xem kết quả** (`result_ticket`): attempt_id · user_id · session_hash · expires_at (lưu transient hoặc bảng nhỏ).

**Bổ sung vào thực thể hiện có:** attempt.assignment_id (0 = luyện tự do cũ/preview) · attempt.mode thêm `preview` · draft.assignment_id.

**Cấu hình mới (options):** `mia_rate_min_staff`, `mia_rate_tests_staff`, `mia_viol_window_staff` (giờ), `mia_brand_filters` (JSON ánh xạ), `mia_result_ticket_min`, `mia_notif_retention_days`, `mia_live_poll_sec`.

## 13. Database Requirements

| ID | Yêu cầu |
|---|---|
| DB-01 | Bảng `{prefix}mia_assignments` với khoá chính `id`; index (`student_id`, `status`, `due_at`), (`item_id`), (`batch_id`), (`assigned_by`); ràng buộc nghiệp vụ BL-06 thực thi trong transaction (khoá hàng `SELECT … FOR UPDATE` theo (student, item)) vì MySQL không có unique có điều kiện |
| DB-02 | `mia_attempts` thêm cột `assignment_id bigint unsigned NOT NULL DEFAULT 0` + index; dữ liệu cũ = 0 |
| DB-03 | `mia_drafts`: chuyển khoá sang (`user_id`, `item_id`, `assignment_id`) — `assignment_id` mặc định 0 cho nháp cũ/preview. Migration không mất nháp hiện có |
| DB-04 | Bảng `{prefix}mia_live_events` (append-only), index (`assignment_id`, `id`), (`server_at`); dọn dữ liệu > **180 ngày** [OQ-W1-10] bằng cron |
| DB-05 | Bảng `{prefix}mia_notifications`, index (`user_id`, `read_at`, `created_at`); dọn > 90 ngày |
| DB-06 | Migration qua `dbDelta` có tăng `DB_VERSION`; PHẢI có bước sao lưu database trước khi deploy đợt này (thủ công qua hPanel hoặc `/backup`) và kịch bản hoàn tác (giữ cột mới không gây lỗi bản cũ) |
| DB-07 | Không xoá/sửa dữ liệu `_mia_content`, tiêu đề, slug, meta nguồn (D-W1-06) |
| DB-08 | Dữ liệu lượt làm cũ (`assignment_id = 0`) vẫn hiển thị cho giáo viên trong lịch sử với nhãn "Luyện tự do (trước khi có giao bài)"; học viên không thấy (không có quyền xem) |

## 14. API Requirements

Namespace hiện có `mia-core/v1`. Mọi route PHẢI có `permission_callback` thực chất (không `__return_true`), nonce `X-WP-Nonce` cho cookie auth, trả lỗi JSON `{code, message, data.status}`.

| Method | Route | Quyền | Mục đích |
|---|---|---|---|
| GET | `/me/assignments` | Học viên | Danh sách ACC-01 |
| POST | `/live/answer` | Học viên (bài active của mình) | RT-01; body `{assignment_id, events:[{q, v, seq, at, type}]}` → `{saved_seq}` |
| GET/PUT/DELETE | `/drafts/{assignment}` | Học viên | Thay `/drafts/{item}` (giữ route cũ cho staff preview) |
| POST | `/attempts` | Học viên | Thêm `assignment_id` bắt buộc với học viên; idempotency key `client_attempt_uuid` |
| GET | `/attempts/{id}` | Chủ (phiếu xem/quyền xem) / staff | HIS-01 |
| GET | `/notifications`, POST `/notifications/read` | Người dùng đăng nhập | NTF |
| GET | `/media/{token|path}` | Đăng nhập + quyền theo đề | SEC-03 |
| POST | `/admin/assignments` | `mia_assign` | Tạo hàng loạt (`items[]`, `students[]`, `due_at`, `note`) → `{created, skipped[]}` |
| GET | `/admin/assignments` | `mia_assign` | Lọc ASG-03, phân trang |
| POST | `/admin/assignments/bulk` | `mia_assign` / `mia_grant_review` | `do = revoke|restore|extend|grant_review|revoke_review|remind|reassign` |
| GET | `/admin/live/assignments?since=` | `mia_monitor_live` | RT-03 |
| GET | `/admin/students/{id}/timeline` | staff thấy học viên | HIS-04 |
| POST | `/admin/staff/{id}/unlock` | `mia_unlock_staff` | SEC-07 |

## 15. UI/UX Requirements

- **Laws of UX áp dụng:** Hick (menu ≤ 8 mục, Tổng quan ≤ 4 khu vực), Fitts (nút chính ≥ 44×44 px trên di động), Jakob (màn làm bài giữ bố cục thi trên máy quen thuộc: bài đọc | câu hỏi), Miller (lưới câu chia nhóm theo phần), Doherty (phản hồi "đang lưu/đã lưu" ≤ 400 ms trên giao diện).
- **Apple HIG (tinh thần):** rõ ràng, phân cấp, phản hồi trạng thái; icon nét mảnh đồng bộ một bộ (đề xuất bộ icon outline dùng chung console hiện tại).
- **Hạn chế card:** danh sách dùng bảng/dòng; card chỉ cho khu vực tóm tắt dashboard.
- **Trạng thái bắt buộc cho mọi màn:** đang tải (skeleton), rỗng (kèm hướng dẫn), lỗi (kèm hành động thử lại), không có quyền.
- **Học viên:** ưu tiên theo thứ tự: bài được giao → trạng thái → tiến độ → hạn → thông báo → kết quả được phép xem.
- **Giáo viên:** ưu tiên: học viên → bài tập (giao/thu hồi) → trực tiếp → lịch sử → đánh giá.
- **Không sao chép YouPass:** không dùng bố cục trang danh sách đề, màu cam, mascot, kiểu thẻ đề của YouPass; màn làm bài giữ chức năng nhưng phải restyle theo DS MIA. Kiểm tra bằng so sánh ảnh chụp với `intelligence/reverse-engineering/youpass/` khi review thiết kế.
- **Không AI Slop:** không gradient tím-xanh trang trí, không emoji trang trí, không icon 3D, không câu chữ sáo rỗng, không thẻ lồng thẻ.
- Mockup (Figma hoặc artifact HTML) cho UI-01/UI-02 PHẢI được chủ dự án duyệt **trước khi code** giao diện.

## 16. Design System Requirements

- Nguồn sự thật: repo `design` — `tokens/base.tokens.json`, `tokens/admin.tokens.json` (màu navy `#0B3C7F`, sky `#52BCFD`, red `#E82D28` cho CTA hiếm, red-dark `#9C0F0F`, slate `#63758C`; Open Sans; radius 12 px).
- PHẢI bổ sung vào repo `design` (trước khi code UI): token spacing scale, shadow (≤ 2 mức), motion (thời lượng 120/200/320 ms, easing chuẩn), breakpoint (360/768/1024/1280), trạng thái (focus ring sky), màu trạng thái bài giao (6 trạng thái BL-01) đạt tương phản AA.
- CSS theme/plugin dùng biến `--mia-*` / `--mia-a-*` ánh xạ từ token; không mã màu cứng mới.
- Component cần chuẩn hoá (tài liệu trong `design/docs/`): bảng có chọn nhiều, chip trạng thái, ngăn chi tiết, hộp thoại xác nhận, toast, lưới câu hỏi realtime, chuông thông báo, banner cảnh báo, trạng thái rỗng.
- Thành phần dùng chung được với Website 2 chỉ ở mức **token + nguyên tắc + đặc tả component** (sao chép, không phụ thuộc chéo).

## 17. Security Requirements

Ma trận lớp bảo vệ (tất cả PHẢI đạt):

| Lớp | Yêu cầu | Chức năng |
|---|---|---|
| Frontend | Không hiển thị nội dung khi chưa đăng nhập; không render đề không được giao; guard.js cho học viên + giáo viên (trang đề) | SEC-01, ACC-02, SEC-05 |
| Backend (template) | `template_redirect` chặn; 404 cho đề không được giao | SEC-01, ACC-02 |
| REST | Tường 401; `permission_callback` theo bài giao; ẩn REST core nhạy cảm | SEC-01, SEC-02, SEC-04 |
| AJAX (`admin-ajax.php`) | Rà mọi action `wp_ajax_nopriv_*` (core + plugin) — không lộ dữ liệu | SEC-01 |
| Database | Prepared statements; không truy vấn ghép chuỗi từ input; quyền theo học viên ở tầng truy vấn | NFR-10 |
| File uploads | Ghi âm giữ ở `mia-private` (deny); media đề qua gatekeeper; kiểm tra MIME khi tải lên | SEC-03 |
| Static assets | Chỉ asset giao diện công khai; media đề không công khai | SEC-03 |
| Cache | Không cache công khai trang/REST có cookie; `private, no-store` | SEC-09 |
| Session | Huỷ toàn bộ session khi khoá; 1 tab (học viên + giáo viên trang đề) | SEC-06 |
| Authentication | Throttle đăng nhập; khoá chặn cả Application Password & Bearer | SEC-06 |
| Authorization | Capability mới; giáo viên không mở khoá giáo viên | SEC-07, mục 7 |

9 kịch bản kiểm tra bắt buộc → TC-SEC-01..09 (mục 24).

## 18. AI Integration Requirements

- Giữ nguyên chấm AI Writing/Speaking (OpenAI, `class-ai-grader.php`) và đo chi phí (`mia_ai_usage`). Chấm **chỉ sau khi nộp**.
- Lượt làm thử của giáo viên: không tự chấm AI (ACC-03).
- Dashboard: nhận định mặc định bằng luật xác định (DSH-03); tóm tắt AI tuỳ chọn, chỉ dùng dữ liệu thật, gắn nhãn, không tự lưu.
- AI không được tạo điểm, kết quả hoặc dữ liệu học tập không tồn tại; mọi nhận định AI phải kèm số liệu nguồn.
- MCP Claude hiện có: giữ; công cụ MCP mới (tuỳ chọn) `mia_list_assignments` chỉ đọc. Không áp bộ lọc YouPass cho MCP (công cụ nội bộ).

## 19. Error Handling

| Tình huống | Hành vi |
|---|---|
| Mất mạng khi chọn đáp án | Hàng đợi localStorage, banner, gửi lại (RT-02) |
| Lưu nháp lỗi 5xx | Thử lại lũy tiến 2/4/8/16 s, tối đa 5 lần; giữ local |
| Nộp bài lỗi mạng | Nút "Nộp lại", idempotency key tránh lượt trùng |
| 403 `mia_revoked` | BL-05 |
| 401 `mia_expired` (hết khung giờ ngoài ân hạn) | Về trang đăng nhập kèm lý do (giữ hành vi hiện tại) |
| 403 `mia_locked` | Về trang đăng nhập "Tài khoản bị khoá" |
| Giao bài trùng | Bỏ qua + danh sách lý do |
| Media lỗi | Thông báo trong màn làm bài "Không tải được âm thanh, thử lại", nút tải lại; báo lỗi đề (Issues) |
| AI chấm lỗi 3 lần | `ai_failed` → hàng chờ giáo viên (giữ) + trạng thái bài giao "Đã nộp" |
| Cron không chạy (NTF-02/03) | Cấu hình cron Hostinger gọi `wp-cron.php` mỗi 5 phút; nếu trễ > 1 giờ hiển thị cảnh báo admin |

## 20. Edge Cases

1. Học viên được giao cùng đề bởi 2 giáo viên → BL-06 (1 bài giao).
2. Học viên bị chuyển lớp → bài giao giữ nguyên (gắn học viên, không gắn lớp).
3. Học viên bị khoá khi đang làm → session huỷ; nháp giữ; mở khoá → tiếp tục được nếu bài còn active.
4. Đề có phiên bản mới giữa lúc giao và lúc làm → BL-07.
5. Hạn rơi giữa lúc làm → nộp sau hạn: Trễ hạn; trạng thái hiển thị Quá hạn trong lúc làm.
6. Gia hạn sau khi đã nộp trễ → cờ trễ giữ nguyên.
7. Thu hồi rồi khôi phục khi phiếu xem kết quả còn hiệu lực → phiếu vẫn theo HIS-01.
8. Học viên mở 2 tab cùng bài → guard.js đá tab cũ (giữ); sự kiện theo `client_seq` của tab còn lại.
9. Đồng hồ máy học viên sai → server dùng `server_at` cho mọi tính toán; `client_at` chỉ tham khảo.
10. Học viên `pending` → không được giao (ASG-02).
11. Bài giao Full test (`_mia_kind = full`, nhiều phần) → 1 bài giao = 1 lượt làm đầy đủ; tiến độ realtime theo tổng số câu.
12. Speaking: tải lên ghi âm thất bại → giữ cơ chế hiện có; trạng thái RT-04 "Thiếu ghi âm câu x".
13. Giáo viên bị khoá trong khi có bài đang được học viên làm → không ảnh hưởng học viên.
14. Xoá tài khoản học viên → **chặn** nếu có bài giao/lượt làm; chỉ cho "Khoá" (bảo toàn lịch sử) [OQ-W1-11].
15. Học viên tự đăng ký mới được duyệt → chưa có bài giao → trạng thái rỗng ACC-01.

## 21. Performance Requirements

- API `live/answer`: ≤ 150 ms xử lý server p95 (1 INSERT + 1 UPDATE).
- Poll trực tiếp 3 s × ≤ 10 giáo viên ≈ ≤ 3,3 req/s; sự kiện 30 học viên × ≤ 6/phút ≈ 3 req/s → tổng ≤ 10 req/s phần realtime. PHẢI đo trên gói Hostinger thực tế (giới hạn entry process/CPU) trước khi phát hành [OQ-W1-12 gói hosting].
- Truy vấn danh sách bài giao ≤ 200 ms với 20.000 bản ghi.
- Gatekeeper media hỗ trợ `Range`, đọc theo khối 1 MB, không nạp toàn bộ file vào RAM.
- Không tăng thời gian tải màn làm bài quá 10% so với hiện tại.

## 22. Deployment Requirements

- Giữ quy trình: push `main` → GitHub Actions (`deploy.yml`) → `php -l` → rsync **chỉ** `mia-theme` và `mia-core` → WP-CLI → kiểm tra `deploy.json`. Không đồng bộ core/`wp-config.php`/`uploads`/database.
- Trước deploy đợt này PHẢI: (1) sao lưu database; (2) chạy smoke + security smoke local với dữ liệu giả lập; (3) chuẩn bị thông báo cho học viên/giáo viên về thay đổi "chỉ thấy bài được giao".
- Bật tính năng theo cờ (feature flag) `mia_assign_mode`: `off` (như cũ) → `on` (chỉ bài được giao). Deploy code với `off`, giáo viên giao bài trước, rồi admin bật `on` → tránh học viên thấy trang trống đột ngột.
- Quy tắc `.htaccess` cho media (SEC-03) nằm ngoài 2 thư mục deploy → PHẢI được ghi bằng code plugin khi kích hoạt (như `mia-private`) hoặc hướng dẫn thủ công có kiểm tra tự động trạng thái trong trang Cài đặt.
- Rollback: chạy lại workflow với commit trước; migration DB tương thích ngược (cột thêm mới, không xoá cột).
- Domain đổi trong tương lai: không mã cứng `derival.online` trong code mới (dùng `home_url()`); `deploy.yml` có `SITE_URL`/kiểm tra `DEPLOY_PATH` phải cập nhật khi đổi domain (ghi chú vận hành).

## 23. Acceptance Criteria (tổng hợp mức phiếu)

| AC | Tiêu chí | Liên quan |
|---|---|---|
| AC-01 | Học viên test không truy cập được bất kỳ đề không được giao qua UI/URL/API | ACC-02, SEC-04 |
| AC-02 | Giao 5 đề × 10 học viên ≤ 60 s, ≤ 6 thao tác, đúng 50 bản ghi | ASG-02 |
| AC-03 | Thu hồi ẩn bài với học viên, giữ 100% dữ liệu | ASG-04 |
| AC-04 | Bài quá hạn vẫn làm/nộp được, gắn cờ trễ | BL-03 |
| AC-05 | Học viên thấy kết quả đầy đủ ngay sau nộp; không xem lại khi chưa được cấp | HIS-01..03 |
| AC-06 | Lựa chọn đáp án hiện ở màn giáo viên ≤ 5 s p95 với 30 học viên | RT-01, RT-03 |
| AC-07 | Mất mạng 2 phút không mất câu trả lời | RT-02 |
| AC-08 | Không cookie: mọi URL/endpoint ngoài danh sách cho phép bị chặn; media đề 403 | SEC-01, SEC-03 |
| AC-09 | Học viên không đọc được `_mia_content` qua REST core | SEC-02 |
| AC-10 | Giáo viên vi phạm (IP/rate/mở đề/màn hình 3 lần) bị khoá, mọi phiên & token mất hiệu lực; chỉ admin mở khoá | SEC-05..07 |
| AC-11 | 0 chuỗi YouPass trong nội dung giao diện (trừ URL) | BRD-01, BRD-02 |
| AC-12 | Thông báo NTF-01..09 tạo đúng | NTF |
| AC-13 | Mọi nhận định dashboard có căn cứ dữ liệu | DSH |
| AC-14 | Hồi quy: smoke.php, ai-smoke.php, admin-smoke.php PASS; chức năng màn làm bài giữ nguyên | UI-01, UI-02 |
| AC-15 | Mockup được chủ dự án duyệt trước khi code UI | mục 15 |

## 24. Testing Requirements

**Kiểm thử bảo mật (bắt buộc, tự động hoá trong SEC-10):**

| TC | Kịch bản (từ yêu cầu gốc) | Mong đợi |
|---|---|---|
| TC-SEC-01 | Truy cập URL trực tiếp (trang chủ, `/tests/`, `/test/<slug>/`, `/my/1/`, `/teacher/`, `/wp-admin/`, media URL) không cookie | 302 `/login/` hoặc 403 (file) |
| TC-SEC-02 | Gọi API không session: mọi route `mia-core/v1/*` (trừ danh sách mở), `/wp/v2/*`, `admin-ajax.php` các action | 401/403, không dữ liệu |
| TC-SEC-03 | Tài khoản không có quyền: học viên gọi `/admin/*`, giáo viên gọi `/admin/staff/{id}/unlock`, cài đặt | 403 |
| TC-SEC-04 | Truy cập bài của người khác: học viên A đọc attempt/draft/recording/assignment của B (đoán ID tuần tự) | 403/404 |
| TC-SEC-05 | Tải hàng loạt bài tập: script mở/GET 100 đề, REST `per_page=100` | Học viên: 404/403 với đề không giao; khoá theo ngưỡng; không có `_mia_content` |
| TC-SEC-06 | Script thu thập: 200 request/phút với cookie học viên & giáo viên | Khoá theo ngưỡng tương ứng |
| TC-SEC-07 | Bot đăng nhập/truy cập bất thường: 6 lần sai mật khẩu; 2 IP đồng thời; xmlrpc multicall | Throttle 15 phút; khoá IP; xmlrpc 403 |
| TC-SEC-08 | Dò quét endpoint: liệt kê `/wp-json/`, `/wp-json/wp/v2/users`, `?author=1`, `/wp-content/uploads/` listing, `/readme.html`, `/wp-content/plugins/mia-core/deploy.json` | Không lộ danh sách route nội bộ/user/thư mục khi chưa đăng nhập [OQ-W1-13: `deploy.json` công khai đang dùng để kiểm tra deploy] |
| TC-SEC-09 | Khai thác phân quyền: học viên sửa `assignment_id`/`item_id` trong request nộp; giả `mode=preview`; gửi `review_access` trong body | Server bỏ qua/403; không leo thang |

**Kiểm thử chức năng:** test case cho mọi AC của từng chức năng mục 8 (đặt tên `TC-<ID>-nn`). **Kiểm thử tải:** 30 học viên ảo (script) + 10 giáo viên poll, 30 phút, trên môi trường production ngoài giờ học hoặc bản sao. **Hồi quy:** 3 smoke script hiện có. **UAT:** chủ dự án + 1 giáo viên dùng thử luồng UF-01..07 với tài khoản QA (`mia-qa`, lớp QA loại khỏi báo cáo).

## 25. Development Phases

| Giai đoạn | Nội dung | Điều kiện hoàn thành |
|---|---|---|
| P0 — Chuẩn bị | Trả lời Open Questions ưu tiên cao; sao lưu DB; mockup UI-01/UI-02; bổ sung token DS | Chủ dự án duyệt mockup |
| P1 — Bảo mật khẩn | SEC-02, SEC-03, SEC-09, SEC-01 (hoàn thiện) | TC-SEC-01,02,05,08 PASS |
| P2 — Giao bài lõi | DB-01..03, ASG-01..08, ACC-01..03 (flag `off`), HIS-01..04, BL-* | AC-01..05 PASS ở flag `on` trên local |
| P3 — Realtime | RT-01..04, DB-04 | AC-06, AC-07 PASS + kiểm thử tải |
| P4 — Thông báo & dashboard | NTF-*, DSH-*, DB-05 | AC-12, AC-13 |
| P5 — Bảo mật giáo viên | SEC-05..08, SEC-10 | AC-10, TC-SEC-* PASS |
| P6 — YouPass & redesign | BRD-*, UI-01, UI-02 | AC-11, AC-14, AC-15 |
| P7 — Phát hành | Deploy flag `off` → giáo viên giao bài → bật `on`; theo dõi 1 tuần | Không lỗi nghiêm trọng 7 ngày |

## 26. Risks & Dependencies

| ID | Rủi ro / phụ thuộc | Mức | Giảm thiểu |
|---|---|---|---|
| R-01 | Deploy thẳng production, không staging | Cao | Feature flag, sao lưu DB, smoke trước deploy |
| R-02 | Hostinger giới hạn tài nguyên với realtime/gatekeeper media | Trung bình | Đo tải P3; poll 3 s; Range streaming; [OQ-W1-12] |
| R-03 | CDN Hostinger cache media/trang | Trung bình | `Cache-Control: private`; kiểm tra thực tế |
| R-04 | Data API & `/backup` giữ nguyên (chấp nhận rủi ro D-W1-08): lộ một khoá = lộ toàn bộ DB/file | **Cao** | Bảo quản khoá; nhật ký; cảnh báo trong Cài đặt; khuyến nghị xem lại định kỳ |
| R-05 | Giáo viên thấy tất cả học viên + cookie 1 năm | Trung bình | Phát hiện vi phạm SEC-05; khoá huỷ mọi token |
| R-06 | Học viên mất quyền xem lại kết quả gây phản hồi tiêu cực | Thấp | Thông điệp rõ; giáo viên cấp quyền hàng loạt |
| R-07 | Slug URL vẫn chứa "youpass" | Thấp–Trung bình | Chấp nhận theo quyết định; có thể xem lại sau |
| R-08 | Guard.js gây phiền giáo viên/khoá nhầm | Trung bình | Chỉ nạp ở trang đề; ngưỡng riêng; admin mở khoá nhanh |
| R-09 | Chấm AI khi học viên rời trang kết quả → học viên không thấy điểm AI | Thấp | [OQ-W1-02] |
| R-10 | Phụ thuộc repo `design` cập nhật token trước UI | Trung bình | P0 |
| R-11 | Quyết định cũ trong `intelligence/memory` mâu thuẫn (YouPass-giống-100%, học viên thấy kết quả không giới hạn) | Trung bình | Cập nhật memory/ADR khi bắt đầu triển khai |

## 27. Future Roadmap

- Đổi sang domain chính thức (cập nhật `home_url`, workflow, OAuth metadata, cookie).
- Đổi slug/tiêu đề trong DB nếu muốn bỏ hoàn toàn "youpass" khỏi URL.
- Thông báo email/Zalo khi được phê duyệt.
- Lộ trình học tự động (gợi ý bài giao dựa trên DSH-03).
- Đẩy realtime qua dịch vụ pub/sub nếu quy mô > 100 học viên đồng thời.
- Rà soát lại Data API/backup (giới hạn IP, tắt mặc định).
- Staging trên subdomain.

## 28. Open Questions

| ID | Câu hỏi | Đề xuất mặc định | Ảnh hưởng |
|---|---|---|---|
| OQ-W1-01 ✅ **Đã chốt → D-W1-13** | Phiếu xem kết quả sau nộp hiệu lực bao lâu (nếu học viên tải lại trang)? | 30 phút, mất khi rời trang | HIS-01 |
| OQ-W1-02 ✅ **Đã chốt → D-W1-14** | Writing/Speaking: học viên rời trang trước khi AI chấm xong có được xem điểm AI khi chấm xong không? | Có: giữ phiếu tới khi AI chấm xong + 30 phút, hiện qua thông báo NTF | HIS-01 |
| OQ-W1-03 ✅ **Đã chốt → D-W1-12** | Ngưỡng rate limit giáo viên (request/phút) và số đề mở/10 phút | 120/phút; 60 đề/10 phút | SEC-05 |
| OQ-W1-04 ✅ **Đã chốt → D-W1-12** | Bộ đếm 3 vi phạm màn hình của giáo viên reset theo chu kỳ nào? | 24 giờ | SEC-05 |
| OQ-W1-05 ✅ **Đã chốt → D-W1-15** | Giáo viên làm thử Writing/Speaking có tự chấm AI không? | Không, có nút chấm thử | ACC-03, chi phí |
| OQ-W1-06 ✅ **Đã chốt → D-W1-16** | Có dùng AI (OpenAI) cho "Tóm tắt bằng AI" trên dashboard không? | Có, tuỳ chọn, không tự lưu | DSH-03 |
| OQ-W1-07 ✅ **Đã chốt → D-W1-17** | guard.js với giáo viên chỉ ở trang đề/kho đề hay cả console? | Chỉ trang đề + kho đề | SEC-05 |
| OQ-W1-08 ✅ **Đã chốt → D-W1-11** | Nhãn thay thế cho "YouPass Collect", "YouPass Simulation", "YouPass Collect đề thi" | "Collect", "Simulation", "Đề thi sưu tầm" | BRD-01 |
| OQ-W1-09 ✅ **Đã chốt → D-W1-18** | Khi thu hồi lúc đang làm, có lưu bản chụp cuối từ trình duyệt không? | Có (chỉ để giáo viên xem) | BL-05 |
| OQ-W1-10 ✅ **Đã chốt → D-W1-19** | Giữ sự kiện realtime bao lâu? | 180 ngày | DB-04 |
| OQ-W1-11 ✅ **Đã chốt → D-W1-20** | Có cho xoá học viên đã có lịch sử không? | Không, chỉ khoá | Edge 14 |
| OQ-W1-12 ✅ **Đã chốt → D-W1-23** | Gói Hostinger hiện tại của derival.online (shared/Business/Cloud/VPS)? | Cần kiểm tra hPanel | Hiệu năng |
| OQ-W1-13 ✅ **Đã chốt → D-W1-21** | `deploy.json` và `/status` đang công khai để kiểm tra deploy — có chuyển sang chỉ admin/khoá không? | Chỉ trả commit khi có header khoá riêng | SEC-01, TC-SEC-08 |
| OQ-W1-14 ✅ **Đã chốt → D-W1-22** | Học viên vẫn dùng Sổ từ vựng và tra từ ngoài bài giao? | Có (dữ liệu của chính học viên) | UI-01 |

## 29. Ghi chú triển khai (mia-core 0.12.0, 2026-12-08)

Đã code và deploy (commit `9e30b65`). Các điểm khác so với đặc tả ở trên:

| Hạng mục | Đặc tả | Triển khai | Lý do |
|---|---|---|---|
| Khoá bản nháp | `(assignment_id)` | Giữ khoá `(user_id, item_id)`, thêm cột `assignment_id` | Mỗi học viên chỉ có tối đa 1 bài giao đang mở cho một đề; giao lại chỉ sau khi đã nộp → không xung đột. Không phải đổi khoá bảng đang có dữ liệu. |
| Route nháp | `/assignments/{id}/draft` | Giữ `/drafts/{item}`; máy chủ tự suy ra bài giao | Màn hình làm bài không phải đổi; chặn ở `rest_pre_dispatch` (`mia_revoked` 403, `mia_already_submitted` 409, `mia_not_assigned` 403). |
| Chế độ giao bài | Bật khi go-live | Tuỳ chọn `mia_assign_mode`, **tắt mặc định** | Không đổi hành vi production khi deploy. Bật ở Console → Cài đặt → Giao bài sau khi đã giao đề. |
| Bảo vệ media (SEC-03) | Bắt buộc | Tuỳ chọn `mia_media_guard`, **tắt mặc định**, ghi luật vào `.htaccess` | Cần thử trên hosting thật (LiteSpeed) để chắc audio vẫn phát/tua được. |
| Cảnh báo AL-01..07 | Có nút tóm tắt AI | Chỉ luật cố định, không AI | OQ-W1-06 = Không. |
| Khoá giáo viên | — | Ngưỡng 120 yêu cầu/phút, 60 đề/10′, 3 vi phạm/24h; IP đôi dùng chung cửa sổ `mia_ip_window` với học viên | D-W1-17. Lưu ý: giáo viên mở Mia đồng thời trên 2 mạng khác nhau (Wi-Fi + 4G) trong cửa sổ này sẽ bị khoá. |

Kiểm thử: `tools/smoke.php`, `admin-smoke.php`, `ai-smoke.php`, `assign-smoke.php`, `security-smoke.php` — tất cả PASS trên local trước khi push.
