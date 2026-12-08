# BÁO CÁO PHÂN TÍCH HIỆN TRẠNG & NGHIÊN CỨU KHẢ THI — HAI WEBSITE MIA

| Thuộc tính | Giá trị |
|---|---|
| Ngày lập | 2026-12-08 |
| Loại tài liệu | Báo cáo phân tích (Giai đoạn 1–2), đầu vào cho hai phiếu yêu cầu |
| Phạm vi | Website 1 (`anaenglish161/wordpress`, derival.online) · Website 2 (`anaenglish161/site`, miaenglish.online) |
| Nguyên tắc | Chỉ đọc. Không sửa repo, không commit, không deploy, không đổi database |

Ký hiệu độ tin cậy dùng trong tài liệu:
- **[XÁC MINH]**: đã đọc trực tiếp trong source code / dữ liệu / tài liệu chính thức.
- **[SUY LUẬN]**: kết luận rút ra từ code nhưng chưa kiểm chứng trên production.
- **[CHƯA RÕ]**: chưa xác định được, cần người yêu cầu hoặc kiểm tra thêm.

---

## 0. Cách thực hiện khảo sát

| Nguồn | Trạng thái | Ghi chú |
|---|---|---|
| `D:\2_MIA\wordpress` (clone của `anaenglish161/wordpress`) | Đã `git fetch`, nhánh `main` khớp `origin/main` (commit `08ea857`, mia-core 0.11.1) | Có thêm nhánh `origin/claude/festive-lovelace-tdqe8d` (chưa merge, không thuộc phạm vi) |
| `D:\2_MIA\site` (clone của `anaenglish161/site`) | Đã `git fetch`, chỉ có **1 commit "Initial commit"** và **1 file `README.md`** (nội dung "# site / Main Site") | **Website 2 chưa có source code** |
| `D:\2_MIA\design` (`anaenglish161/design`) | Đọc tokens, brand, docs kiến trúc | Design System còn tạm thời |
| `D:\2_MIA\intelligence` (`anaenglish161/intelligence`) | Đọc memory, decisions, workflow | Chứa các quyết định trước đây của chủ dự án |
| Production derival.online | Chỉ đọc qua MCP Mia (2 lệnh liệt kê) | Xác nhận dữ liệu YouPass trong tiêu đề/URL; MCP thấy 0 lớp học |
| Tài liệu OpenAI / Anthropic | Tìm kiếm web ngày 2026-12-08 | Xem mục 4; một số nguồn là thứ cấp, đã ghi rõ |

Website 1: đã đọc toàn bộ các lớp lõi (`mia-core.php`, Content, Schema, Attempts, Students, Access, Security, Login_Wall, Practice, Perms, Console, Admin_Api live/notifications, Export, Raw_Sink, OAuth, MCP, Ai_Grader, Ai_Usage), workflow deploy, `guard.js`, `exam/core.js` (cơ chế lưu nháp), dữ liệu bộ lọc. Các lớp còn lại (Vocab, Issues, Reports, Data API, admin JS từng trang) được rà bằng tìm kiếm có chủ đích, chưa đọc từng dòng.

---

## 1. WEBSITE 1 — derival.online (repo `wordpress`)

### 1.1. Kiến trúc hiện tại [XÁC MINH]

| Lớp | Hiện trạng |
|---|---|
| WordPress core, `wp-config.php`, `uploads/`, database | **Nằm trên server Hostinger, không có trong GitHub** (`.gitignore`, ADR 0001) |
| Theme | `wp-content/themes/mia-theme` — classic theme, font Open Sans tự host, logo Mia |
| Plugin lõi | `wp-content/plugins/mia-core` v0.11.1 — ~15.000 dòng code riêng (PHP 8.3, JS thuần không build) |
| Plugin bên thứ ba | Không có trong repo (akismet/hello chỉ có ở bản local) |
| Deploy | **GitHub Actions** (`.github/workflows/deploy.yml`): push `main` có thay đổi `wp-content/**` → `php -l` → rsync qua SSH **chỉ 2 thư mục** `mia-theme` và `mia-core` (có `--delete` trong đúng 2 thư mục) → WP-CLI kích hoạt → kiểm tra `deploy.json` khớp commit. Có chạy tay + dry run. **Không dùng tính năng Git của Hostinger.** |
| Migration DB | `dbDelta` chạy lúc `init` khi option phiên bản bảng thay đổi (không có bước migration/rollback riêng) |
| Staging | **Không có** — push `main` = production (quyết định cũ của chủ dự án) |
| Ngôn ngữ UI | vi mặc định, `?lang=en`; chuỗi tiếng Anh trong code + `languages/mia-core-vi.po` |

Lưu ý thuật ngữ: yêu cầu ghi "Auto Deploy từ GitHub". Thực tế website 1 là **GitHub Actions → SSH/rsync**, không phải "Git deployment" của hPanel. Phiếu số 1 sẽ dùng đúng cơ chế này.

### 1.2. Mô hình dữ liệu [XÁC MINH]

| Thành phần | Lưu ở đâu |
|---|---|
| Đề/bài tập | CPT `mia_item` (`public=true`, `show_in_rest=true`, archive `/tests/`, URL `/test/<slug>/`) |
| Nội dung đề | post meta `_mia_content` (JSON schema v2: sections → blocks → groups → questions, gồm **đáp án, giải thích, transcript, bài mẫu**) |
| Phân loại | taxonomy `mia_program` (IELTS/Academic/General), `mia_skill`, `mia_question_type`, `mia_tag` (mã bộ lọc nguồn YouPass) |
| Meta khác | `_mia_source` (`youpass:<id>`), `_mia_source_hash`, `_mia_version`, `_mia_part`, `_mia_kind` (full), `_mia_listed`, `_mia_thumb`, `_mia_duration`, `_mia_needs_review` |
| Phiên bản đề | bảng `mia_item_versions` (giữ bản cũ khi sửa đề đã có lượt làm) |
| Lượt làm | bảng `mia_attempts` (user, item, version, class_id, thời gian, điểm, `status`, `mode`, answers JSON, review JSON) |
| Đáp án từng câu | bảng `mia_attempt_answers` (đúng/sai, điểm, dạng câu) |
| Bài dở | bảng `mia_drafts` — **khoá chính (user_id, item_id): mỗi học viên chỉ 1 nháp/đề** |
| Sổ từ vựng | bảng `mia_vocab` |
| Chi phí AI | bảng `mia_ai_usage` |
| Nhật ký | bảng `mia_data_log` (Data API audit, dùng chung cho log hệ thống/bảo mật) |
| Lớp học | CPT `mia_class` (không public); giáo viên phụ trách = post meta `_mia_teacher` **nhiều giá trị** |
| Học viên ↔ lớp | user meta `_mia_class` **nhiều giá trị** |
| Báo cáo học viên | CPT `mia_report` |
| Ghi âm Speaking | `uploads/mia-private/rec/<user>/<yyyymm>/<uuid>.<ext>` (có `.htaccess` deny), phát qua REST có kiểm tra quyền |
| Media đề (audio Listening, ảnh) | **Thư viện Media WordPress (`uploads/`) — public tĩnh** (~3.425 file theo audit 2026-12-04) |
| Trạng thái tài khoản | user meta `_mia_status` (pending/active/locked), `_mia_lock`, `_mia_pw_until` (hết giờ học), `_mia_req`, `_mia_sess`, `_mia_viol` |

Quy mô dữ liệu: ~4.845 đề đã xuất bản (Reading 561, Listening 743, Writing 899, Speaking 2.493, Full 149) — nguồn `intelligence/reverse-engineering/youpass/audit-2026-12-04.md`.

### 1.3. Vai trò & phân quyền hiện tại [XÁC MINH]

| Vai trò | Hiện trạng |
|---|---|
| `administrator` | Mọi quyền `mia_*` + `mia_manage_team`, `mia_manage_settings` |
| `mia_teacher` | Mặc định: `mia_access, mia_view_students, **mia_view_all**, mia_manage_students, mia_approve_access, mia_issue_password, **mia_lock_students**, mia_write_notes, mia_grade, mia_ai_regrade, mia_view_reports, mia_view_tests, mia_take_tests`. Làm việc ở `/teacher/` (SPA), bị chặn khỏi wp-admin |
| `mia_agent` | Tài khoản cho Claude (MCP/ingest) |
| `mia_student` | `mia_take_tests` |
| Bảng quyền | Admin sửa quyền theo vai trò + cấp/chặn riêng từng người (3 trạng thái) |

Một lớp **đã hỗ trợ nhiều giáo viên** (khớp yêu cầu). Nhưng mặc định giáo viên có `mia_view_all` → **thấy tất cả học viên**, không chỉ lớp mình (quyết định 2026-12-06 trong `intelligence/memory/07-plan-admin-console.md`).

### 1.4. Luồng truy cập học viên hiện tại [XÁC MINH]

1. Học viên **tự đăng ký** ở `/register/` (không email, có đồng ý xử lý dữ liệu, honeypot, tối đa 10 đăng ký/IP/giờ) → trạng thái `pending`.
2. Đăng nhập ngoài "khung giờ học" → tạo yêu cầu, màn hình chờ tự đăng nhập khi được mở.
3. Giáo viên/admin mở **khung giờ học 1, 2, 3 hoặc 4 tiếng** (`_mia_pw_until`); duyệt đăng ký mới = mở khung đầu tiên.
4. Hết khung: không mở đề mới, không đăng nhập lại; **được làm nốt bài đang mở trong 3 giờ ân hạn** (`Security::GRACE`).
5. Tài khoản học viên cũ (cấp bởi admin) đã bị khoá hàng loạt với lý do "đăng ký lại" (migration 2026-12-06).

### 1.5. Bảo mật hiện tại [XÁC MINH]

**Tường đăng nhập (mọi người dùng):**
- Mọi trang front-end chuyển về `/login/` nếu chưa đăng nhập (`template_redirect` ưu tiên 0); trừ `robots.txt`.
- Mọi REST route trả 401 nếu chưa đăng nhập, **trừ** danh sách mở: `/mia-core/v1/status` (public, lộ phiên bản), `/mia-data/v1` (API key), `/mia-core/v1/export` và `/backup` (export key), `/mia-core/v1/mcp` (Application Password/OAuth), `/mia-core/v1/oauth/*`, `/mia-core/v1/raw` (token, đang tắt), `/mia-core/v1/access/wait` (cookie chờ). Endpoint `/.well-known/oauth-*` public.
- Chống dò mật khẩu: 5 lần sai / 15 phút theo (login + IP) cho mọi tài khoản.

**Bảo vệ riêng học viên** (`class-security.php`; giáo viên, admin, MCP **được miễn**):

| Cơ chế | Ngưỡng mặc định (option) | Hậu quả |
|---|---|---|
| 2 phiên ở 2 IP khác nhau cùng hoạt động trong cửa sổ | 5 phút (`mia_ip_window`) | Khoá |
| Request dồn dập (không tính route làm bài) | > 60 request/phút (`mia_rate_min`, tối thiểu 20) | Khoá |
| Mở nhiều đề khác nhau | > 15 đề / 10 phút (`mia_rate_tests`, tối thiểu 3) | Khoá |
| Vi phạm màn hình (PrintScreen, snip, in, lưu, DevTools) | **3 lần / mỗi khung giờ học** (`mia_viol_max`); lần 1–2 cảnh báo; "blur" chỉ ghi log | Khoá |
| Chống chụp/sao chép (`guard.js`) | chặn copy/chuột phải/in, làm mờ khi mất tiêu điểm, watermark tên + giờ, 1 tab | Biện pháp răn đe phía client |

**Khi khoá:** `_mia_status=locked`, lưu lý do, **huỷ toàn bộ session** (`WP_Session_Tokens::destroy_all`), cảnh báo trong console + email admin; người có quyền `mia_lock_students` (mặc định gồm cả **giáo viên**) mở khoá.

**Đối chiếu yêu cầu "ngưỡng 3 lần vi phạm":** khớp với `mia_viol_max = 3`, nhưng chỉ áp cho **vi phạm màn hình**, đếm lại **mỗi khung giờ học**. Các cơ chế khác (IP, rate, mở đề) khoá **ngay lần đầu** vượt ngưỡng, không đếm 3 lần.

### 1.6. Giao bài, trạng thái, lịch sử, realtime — hiện trạng so với yêu cầu

| Yêu cầu mới | Hiện trạng | Đánh giá |
|---|---|---|
| Học viên chỉ thấy bài được giao | Học viên duyệt **toàn bộ kho** `/tests/` (bộ lọc kỹ năng/nguồn/dạng), mở bất kỳ đề `publish` qua URL, nộp bài không kiểm tra quyền theo đề | **Chưa có** — thay đổi lớn nhất |
| Giao bài cá nhân / nhiều-nhiều | Không có bảng giao bài | **Chưa có** |
| Trạng thái Chưa bắt đầu/Đang làm/Hoàn thành/Đã nộp/Quá hạn/Đã thu hồi | Chỉ có trạng thái lượt làm: `graded, pending_review, ai_grading, ai_graded, ai_draft, approved, ai_failed` + bản nháp | Cần mô hình trạng thái **của bài giao** (khác trạng thái chấm) |
| Thu hồi (ẩn, giữ dữ liệu) | Không có | **Chưa có** |
| Thời hạn bài tập | Không có | **Chưa có** |
| Thời hạn tài khoản | Có "khung giờ học" 1–4 giờ; **không có** ngày hết hạn tài khoản dài hạn (quyết định cũ "không thời hạn tài khoản") | **Mâu thuẫn cần làm rõ** (xem câu hỏi) |
| Học viên không mặc định xem lịch sử | Học viên có trang `/my/` xem **mọi** lượt làm; xem kết quả, đáp án, giải thích, transcript **ngay sau khi nộp**; điểm AI Writing/Speaking hiện ngay | **Mâu thuẫn với hành vi hiện tại** |
| Giáo viên xem toàn bộ lịch sử | Có (console: ngăn chi tiết học viên, hàng chờ chấm, MCP) | Có, cần mở rộng theo bài giao |
| Realtime thấy đáp án khi chọn | Nháp tự lưu **mỗi 8 giây** + khi ẩn tab/đóng trang; dashboard "Hoạt động trực tiếp" (poll) chỉ hiện **ai đang làm đề nào + thời gian**, cập nhật 30–60 giây; đúng/sai chỉ tính khi nộp | **Chưa đủ** — cần lưu theo từng thay đổi và màn theo dõi từng câu |
| Writing/Speaking: theo dõi, chấm sau khi nộp | Có: AI chấm (OpenAI) ngay khi nộp, học viên thấy điểm AI ngay; giáo viên duyệt/sửa sau | Có — cần quyết định học viên có còn thấy điểm AI ngay không |
| Dashboard hỗ trợ giáo viên | Có tổng quan, việc cần làm, band TB, điểm yếu theo dạng câu (`mia_weak_types`), cảnh báo học viên không hoạt động, báo cáo AI qua MCP Claude | Có nền tảng tốt để mở rộng |
| Thông báo học viên | **Không có** (chuông chỉ dành cho staff: khoá TK, AI lỗi, báo lỗi đề) | **Chưa có** |
| Ẩn YouPass | Tên YouPass xuất hiện ở: **tiêu đề đề** (vd "Listening - YouPass Collect Test 10", "[YouPass Collect] - ..."), **slug URL** (`/test/youpass-13438/`), **nhãn bộ lọc "Nguồn tài liệu"** (`YouPass Simulation`, `YouPass Collect đề thi`), tên term `mia_tag`, meta `_mia_source` (lộ qua REST), mô tả/ảnh có thể còn trỏ `cms.youpass.vn` (audit ghi 6 đề cũ) | **Cần xử lý nhiều lớp** |

### 1.7. Phát hiện bảo mật (đọc code) — cần xác minh trên production

| ID | Mức | Phát hiện | Căn cứ |
|---|---|---|---|
| SEC-F01 | **Cao** [SUY LUẬN] | REST core `GET /wp-json/wp/v2/mia-items` trả trường `meta._mia_content` (**đầy đủ đáp án, giải thích, transcript**) và `_mia_source` cho **mọi người dùng đã đăng nhập**, kể cả học viên, tối đa 100 đề/request. Vượt qua cơ chế "15 đề/10 phút" (chỉ đếm lượt mở trang). Với 60 request/phút → có thể tải hàng nghìn đề kèm đáp án trước khi bị khoá. | `class-content.php`: CPT `show_in_rest=true`, meta `_mia_content` `show_in_rest=true` (auth_callback chỉ áp cho ghi); WordPress xuất meta có `show_in_rest` trong ngữ cảnh đọc |
| SEC-F02 | **Cao** [SUY LUẬN] | File media trong `wp-content/uploads/` (audio Listening, ảnh đề, thư mục `mia-tts`) được web server phục vụ trực tiếp, **không qua tường đăng nhập**; URL đoán được theo năm/tháng. CDN Hostinger (`hcdn`) có thể cache công khai. | Media nạp qua `Ingest::media` vào thư viện Media; tường đăng nhập chỉ chạy trong PHP |
| SEC-F03 | Cao (theo yêu cầu mới) | Học viên truy cập mọi đề qua URL; API nộp bài/nháp không kiểm tra quyền theo đề | `Attempts::submit`, `save_draft`, `Practice::enqueue_exam` |
| SEC-F04 | Cao | Mia Data API: SQL **không giới hạn** + đọc/ghi mọi file `wp-content` bằng **một API key**. README ghi mặc định tắt; memory ghi quyết định "luôn bật". Lộ key = mất toàn bộ hệ thống. | `includes/data-api/*`, `intelligence/memory/03-requirements.md` |
| SEC-F05 | Trung bình | Endpoint `/export` (toàn bộ dữ liệu học viên) và `/backup` (**dump toàn bộ database**) chấp nhận export key qua **query string `?key=`** (dễ lộ trong log/lịch sử), chạy dưới quyền admin đầu tiên | `class-export.php::key_ok` |
| SEC-F06 | Trung bình | Giáo viên: cookie đăng nhập **1 năm**, miễn mọi cơ chế phát hiện vi phạm, mặc định xem **tất cả** học viên. Lộ tài khoản giáo viên = truy cập dữ liệu học viên dài hạn | `Access::cookie_length`, `Security::is_student` |
| SEC-F07 | Trung bình [CHƯA RÕ] | Khoá theo IP và rate limit dùng `REMOTE_ADDR`; sau CDN Hostinger có thể là IP CDN → khoá nhầm hoặc bỏ sót. Có filter `mia_client_ip` nhưng chưa thấy cấu hình | `Security::ip()` |
| SEC-F08 | Thấp | `xmlrpc.php` không bị tắt (vẫn nhận đăng nhập, bỏ qua tường `template_redirect`) | không có filter `xmlrpc_enabled` |
| SEC-F09 | Thấp | Không đặt header bảo mật (CSP, X-Frame-Options, Referrer-Policy, HSTS) | không tìm thấy trong code |
| SEC-F10 | Thấp | `/mia-core/v1/status` public lộ phiên bản plugin + commit; đăng ký client OAuth public (giới hạn redirect claude.ai) | `class-plugin.php`, `class-oauth.php` |
| SEC-F11 | Thông tin | Chống chụp màn hình chỉ là răn đe phía trình duyệt; không thể ngăn chụp bằng thiết bị khác | `guard.js` |

### 1.8. Rủi ro khi phát triển website 1

1. **Deploy thẳng production, không staging, không backup trước deploy** → thay đổi lớn (giao bài, chặn kho đề) ảnh hưởng ngay học viên đang học.
2. **Chuyển đổi hành vi**: học viên đang quen tự chọn đề; khi bật "chỉ thấy bài được giao", nếu giáo viên chưa giao gì thì học viên thấy trang trống.
3. **Đổi tiêu đề/slug để bỏ YouPass** ảnh hưởng ~4.800 đề, URL cũ, liên kết trong lịch sử; luồng đồng bộ YouPass (`sync.py`, `_mia_source`) dựa vào nguồn gốc → không được xoá meta nội bộ.
4. **Realtime trên Hostinger**: PHP không giữ kết nối WebSocket lâu; cần thiết kế polling ngắn/lưu theo sự kiện, tính tải với ≤30 học viên đồng thời.
5. **Bảng `mia_drafts` 1 nháp/(user, item)** → một học viên được giao lại cùng một đề nhiều lần cần khoá theo bài giao.
6. Nhiều quyết định cũ trong `intelligence/memory` mâu thuẫn với yêu cầu mới (YouPass-giống-100%, mọi giáo viên thấy mọi học viên, không thời hạn tài khoản, học viên thấy điểm AI ngay) → phải ghi quyết định mới thay thế.

### 1.9. Thành phần có thể tái sử dụng (cho chính website 1 và làm mẫu cho website 2)
- Tường đăng nhập + trang `/login/` riêng; khoá tài khoản + huỷ toàn bộ session; nhật ký `mia_data_log`.
- Console SPA (JS thuần, không build) + token `--mia-a-*`; bảng quyền theo vai trò + ghi đè từng người.
- Engine làm bài 4 kỹ năng, chấm tự động, lưu nháp server, phiên bản đề.
- Chấm AI Writing/Speaking (OpenAI), đo chi phí AI, ghi âm riêng tư, TTS.
- MCP server + OAuth cho Claude (website 1 đã kết nối claude.ai).
- Xuất Excel/CSV/JSON; workflow deploy GitHub Actions có kiểm tra `DEPLOY_PATH`.

---

## 2. WEBSITE 2 — miaenglish.online (repo `site`)

### 2.1. Hiện trạng [XÁC MINH]
- Repo `anaenglish161/site`: **1 commit "Initial commit", chỉ có `README.md`** ("# site / Main Site"). Không có theme, plugin, workflow deploy, cấu hình.
- Không tìm thấy tài liệu nào về miaenglish.online trong `intelligence` hoặc `design`.
- **[CHƯA RÕ]**: trên Hostinger đã cài WordPress cho miaenglish.online chưa; có database chưa; gói hosting (shared / Business / Cloud / VPS); đã có dữ liệu học viên ở nơi khác (Excel/Google Sheets) chưa; có kết nối Git của hPanel không.

### 2.2. Các báo cáo bắt buộc

| Mục | Kết quả |
|---|---|
| 1. Kiến trúc hiện tại | Chưa có (repo rỗng) |
| 2. Chức năng đã có | Không có |
| 3. Chức năng chưa có | Toàn bộ: hồ sơ học viên, lớp, điểm Starters/Movers/Flyers, nhập Excel, AI giáo viên, báo cáo AI, AI Speaking Voice, quản lý usage/chi phí |
| 4. Cần cải tiến | Không áp dụng |
| 5. Vấn đề kỹ thuật | Phải dựng từ đầu: WordPress, plugin lõi, workflow deploy, DB riêng |
| 6. Vấn đề bảo mật | Chưa có code; rủi ro chính nằm ở thiết kế: dữ liệu trẻ em dưới 15 tuổi, ghi âm giọng nói, khoá API AI |
| 7. Rủi ro | Xem mục 4 (khả thi phương án A) và mục 5 |
| 8. Tái sử dụng | **Sao chép có chọn lọc** từ website 1 (không dùng chung code/DB): khung plugin, tường đăng nhập, khoá tài khoản/huỷ session, console SPA + token, bảng quyền, nhật ký, xuất Excel, đo chi phí AI, ghi âm riêng tư, workflow deploy (đổi domain/đường dẫn) |

### 2.3. Hệ quả
Phiếu số 2 là **phát triển mới** (greenfield). Nguyên tắc "không xây lại khi đã có" áp dụng ở dạng: tái sử dụng thiết kế/khuôn mẫu đã kiểm chứng từ website 1 bằng cách **sao chép vào repo `site`**, đổi namespace/prefix để hai website độc lập hoàn toàn.

---

## 3. DESIGN SYSTEM & ADN MIA [XÁC MINH]

| Hạng mục | Hiện có | Thiếu |
|---|---|---|
| Brand | Logo Mia (JPG, PNG tách nền, icon 512), tên "Mia English Education" | File gốc SVG/AI |
| Màu | navy `#0B3C7F` (chính), sky `#52BCFD` (nhấn), red `#E82D28` (CTA), red-dark `#9C0F0F`, slate `#63758C`, trắng | — |
| Font | Open Sans (OFL, tự host trong theme) | — |
| Token | `design/tokens/base.tokens.json` (màu, font, weight, space 1rem, radius 12px); `admin.tokens.json` (neutral 0–900, semantic success/warning/danger, chart, màu kỹ năng, cỡ chữ 12–28px) — W3C DTCG | Đánh dấu "provisional"; chưa có token motion, shadow đầy đủ, breakpoint; chưa tự sinh CSS |
| Component library | Chỉ có trong code (console admin: bảng, ngăn chi tiết, toast, chip, skeleton, biểu đồ SVG) | Chưa có tài liệu component, chưa có mockup |
| Motion | Không có nguyên tắc | Cần định nghĩa (đặc biệt cho AI Speaking) |
| Mascot AI | **Không có** | Cần thiết kế mới (yêu cầu AI Speaking có mascot) |
| "Design Intelligence" | Không tìm thấy tài liệu mang tên này | [CHƯA RÕ] — có thể là repo/tài liệu khác |
| Phong cách đã chốt trước đây | "Tươi sáng, trẻ trung", bo góc lớn; giao diện làm bài từng chốt "giống YouPass" (nay yêu cầu mới: **không sao chép YouPass**) | — |

---

## 4. NGHIÊN CỨU KHẢ THI KỸ THUẬT

### 4.1. ChatGPT & Claude "giống ứng dụng chính chủ" dùng subscription chung (Phương án A)

**Thông tin đã xác minh (tài liệu chính thức hoặc báo chí trích tài liệu chính thức, 2026):**

1. **Anthropic**: OAuth của gói Free/Pro/Max chỉ dành cho Claude Code và Claude.ai. Dùng token này trong sản phẩm khác (kể cả Agent SDK) **vi phạm Consumer Terms**; bên thứ ba **không được** cung cấp đăng nhập Claude.ai hoặc chuyển tiếp request qua thông tin đăng nhập Free/Pro/Max. Anthropic đã chặn phía server từ đầu 2026. Con đường hợp lệ cho ứng dụng bên thứ ba: **API key** (Claude API, Bedrock, Vertex). Nguồn: [The Register](https://assets.theregister.com/2026/02/20/anthropic_clarifies_ban_third_party_claude_access/), [WinBuzzer](https://winbuzzer.com/2026/02/19/anthropic-bans-claude-subscription-oauth-in-third-party-apps-xcxwbn/).
2. **Anthropic**: tài khoản Claude.ai cá nhân **18+**; tổ chức được dùng **API** trong sản phẩm cho trẻ vị thành niên nếu triển khai biện pháp an toàn và công khai việc dùng AI. Nguồn: [Anthropic – Updating our usage policy](https://anthropic.com/news/updating-our-usage-policy).
3. **OpenAI**: gói ChatGPT cá nhân theo Terms of Use; điều khoản "Sign in with ChatGPT" **cấm gộp, chuyển, bán lại, chia sẻ** usage hoặc token của gói ChatGPT và cấm dùng gói của người này phục vụ request của người khác. API thuộc Business Terms, được tích hợp vào ứng dụng của khách hàng. Nguồn: [Sign in with ChatGPT terms](https://openai.com/policies/sign-in-with-chatgpt-terms/), [Business terms](https://openai.com/policies/business-terms), [Terms of use](https://openai.com/policies/row-terms-of-use/).
4. **Gói tổ chức** (ChatGPT Business, Claude Team): tính **theo ghế (seat) mỗi người**, khoảng 20–25 USD/ghế/tháng (ghế premium ~100–125 USD), tối thiểu 2 ghế, có admin console, lịch sử riêng từng thành viên. Dùng trong **ứng dụng chính chủ** (web/desktop/mobile), không nhúng vào website bên ngoài. Nguồn thứ cấp: [tech.co](https://tech.co/ai/what-is-claude-for-business), [krater.ai](https://krater.ai/for-business/chatgpt-business-vs-claude-team). Giá cần kiểm tra lại trên trang chính thức trước khi mua.
5. **OpenAI ChatKit**: thành phần chat nhúng chính thức của OpenAI (web component `<openai-chatkit>`), có theming, chạy trên **API** (hosted hoặc self-hosted server). Nguồn: [ChatKit guide](https://developers.openai.com/api/docs/guides/chatkit), [chatkit-js](https://github.com/openai/chatkit-js). Anthropic **không có** thành phần tương đương.

**Trả lời 8 câu hỏi bắt buộc:**

| # | Câu hỏi | Kết luận |
|---|---|---|
| 1 | Tích hợp trải nghiệm chính chủ vào WordPress? | **Không** theo nghĩa nhúng ChatGPT.com/Claude.ai. Có thể (a) mở ứng dụng chính chủ bằng ghế tổ chức, hoặc (b) dựng giao diện *mô phỏng bố cục* trong WordPress chạy bằng API (ChatKit cho phía OpenAI) |
| 2 | Dùng subscription quản lý tập trung? | **Không** cho subscription cá nhân dùng chung (vi phạm điều khoản, rủi ro khoá tài khoản). **Có** với gói tổ chức theo ghế — mỗi giáo viên một ghế, admin quản lý, nhưng dùng trong app chính chủ |
| 3 | Lịch sử riêng từng giáo viên? | Có ở cả hai hướng (ghế riêng; hoặc bảng hội thoại theo user trong WordPress) |
| 4 | Usage riêng? | Ghế tổ chức: admin console của nhà cung cấp (mức chi tiết tuỳ gói). API: đo chính xác từng request theo giáo viên (website 1 đã có mẫu `mia_ai_usage`) |
| 5 | Giữ tính năng nâng cao? | Ghế tổ chức: giữ gần như đầy đủ (projects, memory, deep research, canvas/artifacts, voice, connectors…). API: chỉ những gì API cung cấp (chat, file/ảnh, web search tool, code execution có giới hạn); **mất** memory, projects, deep research kiểu app, agent mode, tạo ảnh/âm thanh theo kiểu app trừ khi tự xây |
| 6 | File, hình ảnh, công cụ? | API cả hai hãng hỗ trợ ảnh và PDF; cần lưu file trên Hostinger hoặc Files API nhà cung cấp |
| 7 | Chi phí | Ghế: ~10 GV × 2 hãng × 20–25 USD ≈ 400–500 USD/tháng (ước tính, cần báo giá chính thức). API: theo token, phụ thuộc mức dùng — cần đo thử (PoC) |
| 8 | Giới hạn kỹ thuật & pháp lý | Không chia sẻ tài khoản; không dùng logo/thương hiệu OpenAI/Anthropic như thể sản phẩm chính chủ; dữ liệu học viên gửi lên AI cần chính sách và đồng ý; API cho trẻ vị thành niên phải có biện pháp an toàn |

**Các phương án thay thế gần nhất (để người yêu cầu quyết định, không tự chọn):**

| Mã | Mô tả | Giống chính chủ | Tích hợp dữ liệu học viên | Chi phí | Rủi ro điều khoản |
|---|---|---|---|---|---|
| A1 | **Ghế tổ chức** (ChatGPT Business + Claude Team) cho từng giáo viên; website 2 chỉ có nút mở app + kết nối dữ liệu qua **connector MCP** (Claude hỗ trợ custom connector; ChatGPT hỗ trợ connector/app ở một số gói — cần xác minh gói) | 100% (chính là app) | Qua MCP: AI đọc hồ sơ/điểm theo quyền giáo viên | Cố định theo ghế | Thấp |
| A2 | **Giao diện chat trong WordPress** mô phỏng bố cục ChatGPT/Claude (sidebar lịch sử, ô nhập, chọn model, đính kèm file), áp token MIA, chạy **API** OpenAI + Anthropic | Bố cục quen thuộc; thiếu tính năng nâng cao | Trực tiếp, kiểm soát quyền đầy đủ | Theo token | Thấp |
| A3 | Như A2 nhưng phía OpenAI dùng **ChatKit** (component chính thức), phía Claude tự dựng | Phía OpenAI gần chính chủ nhất | Trực tiếp | Theo token | Thấp |
| A4 | Kết hợp A1 + A2: app chính chủ cho làm việc tự do; WordPress dùng API cho các nghiệp vụ gắn dữ liệu (báo cáo, nhận xét, phân tích điểm) | Cao | Cao | Ghế + token | Thấp |
| ✗ | Một tài khoản Plus/Pro/Max dùng chung nhúng vào WordPress | — | — | — | **Vi phạm điều khoản — không đề xuất** |

### 4.2. AI Speaking Voice (giống Advanced Voice Mode)
- **Khả thi** với **OpenAI Realtime API** qua **WebRTC**: trình duyệt nối thẳng tới OpenAI bằng **khoá tạm thời (ephemeral key)** do server WordPress cấp → không cần WebSocket trên Hostinger, độ trễ thấp, có phát hiện ngắt lời (VAD), phản hồi bằng giọng nói. Nguồn: [Realtime WebRTC](https://developers.openai.com/api/docs/guides/realtime-webrtc), [Realtime costs](https://developers.openai.com/api/docs/guides/realtime-costs).
- Anthropic hiện không có API giọng nói hai chiều thời gian thực tương đương [SUY LUẬN từ tài liệu đã đọc; cần xác minh lại khi triển khai] → Voice dùng OpenAI.
- Chi phí: tính theo token âm thanh (vào ~1 token/100 ms, ra ~1 token/50 ms) và tính theo giây phiên; các model `gpt-realtime` và `gpt-realtime-mini` có mức giá khác nhau, nguồn đang không thống nhất → **phải đo bằng PoC** trước khi chốt giới hạn phút.
- Ghi âm để lưu/đánh giá: thu ở trình duyệt song song (MediaRecorder) rồi tải lên server, hoặc ghi cả hai luồng.
- Quy mô ≤30 phiên đồng thời: nằm trong giới hạn tài khoản API thông thường; cần kiểm tra rate limit theo tier tài khoản OpenAI của MIA.

### 4.3. Đánh giá Speaking dựa trên âm thanh
| Hướng | Mức chi tiết phát âm | Ghi chú |
|---|---|---|
| Model audio OpenAI nghe bản ghi (cách website 1 đang làm) + Whisper word timestamps | Cấp từ, mang tính nhận định của model | Không phải chấm âm vị chuẩn hoá; khó tách lỗi ASR với lỗi phát âm |
| Dịch vụ chấm phát âm chuyên dụng (vd Azure Speech Pronunciation Assessment, Speechace…) | Cấp âm vị/từ, điểm accuracy/fluency/completeness/prosody theo văn bản tham chiếu | Website 1 đã chốt "không dùng Azure" — website 2 độc lập nên cần hỏi lại; thêm nhà cung cấp và chi phí |
| Kết hợp: dịch vụ phát âm cho Pronunciation/Fluency + LLM cho Vocabulary/Grammar/Coherence/Interaction | Cao nhất | Phức tạp hơn |

Phân biệt lỗi nhận dạng với lỗi phát âm: so sánh nhiều nguồn (độ tin cậy từ của ASR, điểm âm vị, ngữ cảnh câu); từ có độ tin cậy ASR thấp nhưng điểm âm vị cao → gắn "có thể do nhận dạng", không tính lỗi.

### 4.4. Trẻ em dưới 15 tuổi & dữ liệu giọng nói
- Anthropic yêu cầu biện pháp an toàn + công khai AI khi dùng API cho trẻ vị thành niên (đã dẫn ở 4.1). **Chính sách OpenAI cho ứng dụng có người dùng dưới 13/18 tuổi chưa xác minh được trong đợt nghiên cứu này** → là điều kiện tiên quyết phải kiểm tra trước khi triển khai AI Speaking.
- Việt Nam có quy định bảo vệ dữ liệu cá nhân (dữ liệu trẻ em, dữ liệu sinh trắc/giọng nói có thể là dữ liệu nhạy cảm) — **cần tư vấn pháp lý**; tài liệu này không đưa kết luận pháp lý.

### 4.5. Realtime cho website 1 trên Hostinger
- Hostinger shared/Business/Cloud: không phù hợp giữ WebSocket lâu trong PHP. Đề xuất: **mỗi lần chọn đáp án gửi một request nhỏ (có gộp/debounce ~0,5–1 s)** lưu vào bảng sự kiện/nháp; màn giáo viên **poll 2–3 giây** chỉ lấy thay đổi mới. Với ≤30 học viên × vài thao tác/phút, tải nhỏ. Lưu tạm ở `localStorage` khi mất mạng, gửi lại khi có mạng (website 1 đã dùng `localStorage` cho một số trạng thái).
- Nếu sau này cần đẩy tức thì: dịch vụ pub/sub bên ngoài (Pusher/Ably) — tăng chi phí, chưa cần ở quy mô hiện tại.

### 4.6. Nhập Excel (website 2)
Khả thi trên WordPress/PHP: đọc `.xlsx` bằng thư viện PHP (vd PhpSpreadsheet qua Composer — cần quyết định có dùng Composer/vendor trong repo và deploy) hoặc yêu cầu CSV; luồng tải mẫu → tải lên → kiểm tra → xem trước → xác nhận → ghi trong transaction, có lô nhập (batch) để hoàn tác. Cấu trúc cột **phụ thuộc bảng điểm mẫu chưa nhận được**.

### 4.7. Deploy website 2
Có thể dùng lại mô hình website 1 (GitHub Actions → SSH → rsync chỉ thư mục theme/plugin riêng). Cần: secret SSH riêng, `DEPLOY_PATH` riêng `/domains/miaenglish.online/public_html`, kiểm tra không ghi đè `wp-config.php`/`uploads`. Hostinger cũng có Git deploy trong hPanel — **không khuyến nghị** vì ghi cả thư mục.

---

## 5. MÂU THUẪN GIỮA YÊU CẦU MỚI VÀ QUYẾT ĐỊNH/HIỆN TRẠNG CŨ

| ID | Yêu cầu mới | Quyết định / hiện trạng cũ | Nguồn cũ |
|---|---|---|---|
| C-01 | Không sao chép giao diện YouPass | "Bố cục, component, trạng thái, tương tác giống YouPass"; chấm AI "giống 100% YouPass" | memory/03 nhóm 6, 7 |
| C-02 | Có thời hạn tài khoản | "Không thời hạn tài khoản"; hiện có khung giờ học 1–4 giờ | memory/03 nhóm 5; `class-access.php` |
| C-03 | Giáo viên giao bài cho học viên trong phạm vi quản lý | Mọi giáo viên thấy **tất cả** học viên (`mia_view_all` mặc định) | memory/07 |
| C-04 | Học viên không mặc định xem lịch sử | Trang `/my/` + xem đáp án/giải thích ngay sau khi nộp; điểm AI hiện ngay | `class-practice.php`, memory/03 nhóm 7 |
| C-05 | Website chặn hoàn toàn khi chưa đăng nhập | Đã chặn trang + REST, nhưng media `uploads` công khai, vài endpoint mở, trang `/register/` công khai | `class-login-wall.php` |
| C-06 | Giáo viên áp cơ chế vi phạm như học viên | Giáo viên miễn hoàn toàn; cookie 1 năm; giáo viên duyệt kho đề sẽ dễ vượt ngưỡng "15 đề/10 phút" | `class-security.php`, `class-access.php` |
| C-07 | Bảo mật toàn website | Mia Data API toàn quyền "luôn bật" | memory/03 |
| C-08 | Học viên chỉ thấy bài được giao | Học viên tự đăng ký và tự chọn đề trong kho | `class-login-wall.php`, `class-practice.php` |
