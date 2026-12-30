# Yêu cầu đã chốt (2026-12-03)

## Sản phẩm
- Website **derival.online**: **nền tảng luyện thi IELTS** của riêng chủ dự án (chốt 2026-12-03).
  - Tham khảo youpass.vn (tính năng và dữ liệu mẫu để thử nghiệm luồng vận hành, thiết kế UI/UX). Giao diện thiết kế mới trong repo `design`.
  - MVP gồm cả 4 kỹ năng: **Reading** (làm trước), **Listening**, **Speaking**, **Writing**.
  - Đề thi và bài đọc: nhập qua wp-admin hoặc nhập hàng loạt (kể cả dữ liệu cào để thử nghiệm).
  - Mô hình: **miễn phí, cần đăng nhập** để lưu tiến độ, lịch sử, sổ từ vựng.
  - Tính năng tham khảo: danh sách đề lọc theo loại và trạng thái; giao diện làm bài kiểu thi trên máy (bài đọc | câu hỏi, đồng hồ); dạng câu TFNG, Gap Filling, Matching Heading…; chấm tự động, quy ra band, giải thích từng câu; tra từ trong bài, sổ từ vựng.
- Ngôn ngữ: **song ngữ Việt + Anh** (code dùng chuỗi tiếng Anh + bản dịch `vi`).
- Plugin `mia-core` sẽ quản lý: đề thi và câu hỏi, học viên, lượt làm bài và tiến độ, sổ từ vựng.
  Thanh toán **tạm hoãn** vì MVP miễn phí. (Bản hiện tại chỉ để test deploy.)

## Kỹ thuật
- Theme: **mia-theme**, kiểu **classic** (PHP template).
- Plugin: **mia-core**. Namespace PHP `Mia\Core`, tiền tố hàm global `mia_`, text domain = slug.
- PHP **8.3** (hosting đang chạy 8.3).
- Repo `wordpress` **chỉ chứa `wp-content`** (theme và plugin riêng), không chứa core.

## Deploy
- Chỉ dùng **GitHub Actions qua SSH + rsync**, không dùng tính năng Git của Hostinger.
- Push vào **`main`** = tự deploy production. Vẫn giữ nút chạy tay (có dry run).
- ~~AI được phép push thẳng vào `main`~~ → thay bởi D-58: hỏi trước mỗi lần deploy.
- Secrets SSH và variable `DEPLOY_PATH` **đã được thêm** vào repo `wordpress`.

## Hiện trạng server (2026-12-03)
- 2026-12-03: chủ dự án đã cài WordPress vào `public_html`, deploy chạy thành công.

## Chốt thêm (2026-12-03, nhóm 2)
- _(Đã thay: D-56)_ Chấm Speaking/Writing: **AI chấm trước + giáo viên duyệt/chỉnh** trong wp-admin. Speaking cần chuyển giọng nói thành chữ trước khi AI chấm.
- File audio (đề Listening, bài ghi âm Speaking): **lưu trên Hostinger** (thư viện media / uploads). Cần theo dõi dung lượng.
- Đăng nhập: **email + mật khẩu** (trang riêng, không dùng wp-login) và **Google**.
- Ngôn ngữ giao diện: **song ngữ Việt / Anh ngay từ đầu**, có nút chuyển. Đề thi bằng tiếng Anh.

## Chốt thêm (2026-12-03, nhóm 3: làm bài và soạn đề)
- Dạng đề: **luyện từng phần (quiz)**, **đề full (mock test)**, **luyện theo dạng câu hỏi**.
- Công cụ khi làm bài: **đồng hồ đếm ngược, tự nộp khi hết giờ**; **highlight và ghi chú**; **tra từ và sổ từ vựng**; **đánh dấu câu để xem lại**.
- Kết quả: **điểm và band**; **giải thích từng câu** (song ngữ, tô sáng đoạn chứa thông tin); **thống kê tiến bộ**; **cho làm lại, lưu lịch sử**.
- Soạn đề: **form trực quan trong wp-admin** và **nhập hàng loạt từ file** (mẫu Excel/Sheets).

## Chốt thêm (2026-12-03, nhóm 4: thương hiệu)
- Tên hiển thị: **Mia**.
- Logo và màu thương hiệu: **lấy từ Google Drive** (quét 2026-12-03), lưu tại `design/brand/`.
  - Thương hiệu: **Mia English Education**. Logo: chữ "Mia" serif + mũ tốt nghiệp đỏ.
  - Màu: navy `#0B3C7F` (chính), đỏ `#E82D28` (CTA), xanh trời `#52BCFD` (nhấn tươi), xám xanh `#63758C`, đỏ đậm `#9C0F0F`, trắng.
  - Font: **Open Sans**.
  - Còn thiếu: logo SVG/PNG nền trong suốt, bản ngang, bản icon (favicon).
- Phong cách: **tươi sáng, trẻ trung** (màu nổi, bo góc, minh hoạ).
- Thiết bị: **máy tính và điện thoại ngang nhau**; giao diện làm bài phải thoải mái trên cả hai.

## Chốt thêm (2026-12-03, Mia Data API)
- Plugin có **REST API toàn quyền** đọc/sửa/xóa dữ liệu: SQL **không giới hạn**, mọi file trong **toàn bộ `wp-content`**, options, meta.
- Xác thực: **API key riêng của plugin** (header `X-Mia-Api-Key`), tạo/thu hồi trong wp-admin → Công cụ → Mia Data API.
- An toàn: **nhật ký**, **tự sao lưu trước khi sửa/xóa** (giữ **7 ngày**), **công tắc bật/tắt** (mặc định tắt).
- Nằm trong **`mia-core`** (không tách plugin riêng). Skill và tài liệu ở `intelligence/skills/wordpress-data/`.
- Chi tiết: ADR `decisions/0006-data-api.md`.

## Chốt thêm (2026-12-03, dữ liệu mẫu)
- Được đưa **dữ liệu cào từ youpass.vn** (mẫu nhỏ, khoảng 5 đề mỗi kỹ năng) lên derival.online để thử luồng WordPress ↔ GitHub và thiết kế UI/UX.
- Đề mẫu là post `mia_test` (slug `yp-<id>`, meta `_mia_source = youpass:<id>`), trạng thái **private**. Công cụ: `youpass/to_mia.py` (trên máy chủ dự án, không nằm trong repo).
- Audio/ảnh của đề mẫu vẫn trỏ về `cms.youpass.vn`, chưa tải lên Hostinger.

## Chốt thêm (2026-12-03, nhóm 5: nhân rộng — học viên, nhập liệu, MCP)
Nguồn và phạm vi
- Nguồn YouPass: **đã có giấy phép** (2026-12-03). Lấy trực tiếp từ API YouPass hoặc trình duyệt đã đăng nhập; dữ liệu cào trên ổ D chỉ để thử, không thuộc luồng vận hành.
- Nguồn Edmicro: **giấy phép gồm đăng lại** (chủ dự án chốt, 2026-12-30, D-62). Chủ dự án yêu cầu nạp và xuất bản toàn bộ, gồm cả đề Cambridge.
- Đợt đầu chỉ làm giao diện **IELTS**. Database thiết kế chung cho mọi chương trình (Starters/Movers/Flyers, KET/PET, tiếng Trung HSK/YCT…).
- Loại nội dung: chỉ đề luyện thi như YouPass; bài học, video, flashcard, bài tập giao về làm sau.
- Đổi CPT `mia_test` → **`mia_item`**, thêm phân loại Chương trình / Cấp độ / Ngôn ngữ đích (URL `/tests/`, `/test/...` giữ nguyên).

Học viên và tổ chức
- Tài khoản: **admin cấp** (lẻ + hàng loạt) **và tự đăng ký**; tự đăng ký **không cần email**, **chờ admin duyệt**. Quên mật khẩu (không email) → admin đặt lại.
- _(Lớp học: đã bỏ, D-56)_ Vai trò: admin, **giáo viên**, học viên; có **Lớp học**, giáo viên chỉ xem/chấm học viên lớp mình. Không phụ huynh, không thời hạn tài khoản.
- Hồ sơ học viên: họ tên, ngày sinh, giới tính (+ tên đăng nhập, lớp).
- Quy mô: **dưới 200 học viên** trong 12 tháng → Hostinger đủ.

Bài làm và báo cáo
- Lưu **mọi lượt làm**. ~~Không làm tiếp bài dở~~ → thay bằng lưu nháp trên server (nhóm 6, 2026-12-04).
- Không cần đo "thời gian học" riêng (chỉ thời gian của từng lượt làm).
- _(Đã thay: nhóm 7, D-56, D-59)_ Writing/Speaking: **Claude chấm qua MCP → giáo viên duyệt** → học viên mới thấy điểm.
- Báo cáo wp-admin: hồ sơ từng học viên, tổng quan lớp, điểm yếu theo dạng câu, cảnh báo bỏ học.
- Xuất dữ liệu: Excel, CSV, JSON, đồng bộ Google Sheets tự động.

MCP / Claude
- Dùng từ Claude Code/desktop, claude.ai (custom connector, cần OAuth) và phiên Claude trên cloud.
- Claude **thấy đầy đủ** hồ sơ học viên (họ tên, ngày sinh, giới tính).
- _(Chấm nháp: ngừng dùng, D-59)_ Claude được **ghi**: điểm chấm nháp + nhận xét, báo cáo đánh giá, nhập đề mới (dạng Nháp), **quản lý tài khoản**. Mọi lần ghi phải có nhật ký.
- Mia Data API: **luôn bật** (quyết định của chủ dự án).

Nhập nội dung
- Luồng nhập chung, mỗi nguồn một adapter. Đợt đầu: Claude đọc tài liệu (PDF/Word/ảnh), Excel/Google Sheets mẫu, dữ liệu đã cào trên máy (chỉ làm mẫu).
- Đề mới mặc định **Nháp**; chỉ xuất bản khi câu yêu cầu của chủ dự án nói "xuất bản" (ADR 0009). Sửa đề đã có người làm → **tạo phiên bản mới, giữ kết quả cũ**.
- Workflow nhập liệu viết rõ trong `intelligence` (chạy được trên phiên Claude cloud).
- Vận hành bằng **một yêu cầu trên claude.ai** (claude.ai/code hoặc chat + Claude in Chrome), không cần máy desktop; Claude dùng **một khoá Mia Data API** cho mọi việc (ADR 0009, `workflows/cloud-ops/`).

Hạ tầng
- Media lưu trên **Hostinger** (thiết kế sẵn để chuyển sang kho riêng sau).
- Không staging: thử local hoặc **artifact xem trước → duyệt → push `main`** (hỏi trước mỗi lần deploy, D-58).
- Sao lưu database **hằng ngày sang Google Drive**, giữ 30 ngày.

## Chốt thêm (2026-12-04, nhóm 6: hoàn thiện 4 kỹ năng theo YouPass)
Phiếu yêu cầu "Hoàn thiện toàn bộ website Mia": tái hiện phân hệ luyện 4 kỹ năng của youpass.vn (khảo sát bằng tài khoản PRO).
- **Phạm vi:** Reading, Listening, Writing, Speaking — bài lẻ + full đề, **cả 2 giao diện làm bài** (Luyện tập / Thi thật),
  công cụ trong bài (highlight, ghi chú, tra từ, **Sổ từ vựng**, cỡ chữ, chế độ bảo vệ mắt, đánh dấu câu), kết quả, giải thích, lịch sử.
  **Hoãn:** ~~Dictation, Shadowing~~ (làm ở nhóm 8, 2026-12-15), Practice Plan, Khóa học, chatbot AI "Anh giáo Đậu", YouPass Collect.
- **Nền code:** chỉ `mia-core`. Gỡ plugin local `youpass-practice` sau khi dữ liệu đã nạp qua luồng ingest.
- **Giao diện:** bố cục, component, trạng thái, tương tác giống YouPass; **màu, logo, font lấy từ tokens Mia**
  (không dùng logo, màu cam, mascot của YouPass). Đổi thương hiệu sau chỉ sửa tokens/theme.
- **Giấy phép YouPass:** được **tải audio/ảnh về Hostinger** và **nạp toàn bộ** (~8.900 đề). Nội dung PRO (giải thích,
  transcript, bài mẫu) lấy qua browser đã đăng nhập, gọi đúng API trang tự gọi, ~1 đề/giây, không vượt kiểm soát truy cập.
- **Xuất bản:** đề qua kiểm tra dữ liệu (đủ câu, đáp án, media tải được) → **publish**; đề lỗi để Nháp kèm danh sách lỗi
  (lệnh "xuất bản" cho đợt nạp này theo ADR 0009).
- **Bài dở:** **lưu nháp trên server** (lượt làm `in_progress`, câu trả lời + thời gian), làm tiếp được, kể cả đổi máy.
  Thay thế quyết định cũ "không làm tiếp bài dở".
- _(Đã thay: nhóm 7, D-56, D-59)_ **Chấm Writing/Speaking:** **giữ luồng MCP** (Claude chấm nháp → giáo viên duyệt → học viên thấy điểm).
- **Speaking:** chuyển giọng nói thành chữ bằng **OpenAI (Whisper / gpt-4o-transcribe)**; khoá API do chủ dự án nhập trong wp-admin.
- ~~**Deploy:** push `main` liên tục~~ → thay bởi D-58.
- **Reverse engineering:** đặc tả, Feature Coverage Matrix, screenshot ở `intelligence/reverse-engineering/youpass/`;
  công cụ REA (`morluto/rea`, MCP `rea`) cài trên máy chủ dự án. Scraper gộp vào `workflows/content-ingest/adapters/youpass/`.
- **Kiểm thử:** Claude tạo học viên test `mia-qa` (lớp QA riêng, loại khỏi báo cáo) qua MCP.

## Chốt thêm (2026-12-06, nhóm 7: chấm AI tức thì + bảo mật học viên)
Chấm Writing/Speaking (thay luồng "Claude MCP nháp → GV duyệt" của nhóm 6)
- _(Phần giáo viên sửa điểm: đã bỏ, D-56)_ Mục tiêu: **giống 100% YouPass**. **AI chấm ngay khi nộp, học viên thấy điểm ngay**; giáo viên xem và sửa sau, điểm GV sửa thay điểm AI.
- Nhà cung cấp: **OpenAI cho cả chép lời và chấm**. Phát âm Speaking: **cũng bằng OpenAI** (model nghe audio), **không dùng Azure** (chốt 2026-12-06).
- **Không giới hạn** số lần chấm AI.
- Ngôn ngữ nhận xét, bố cục màn hình kết quả: **theo đúng YouPass** — xác định bằng cách chủ dự án đăng nhập YouPass PRO trong browser pane, Claude nộp thử 1 bài Writing + 1 bài Speaking và ghi lại màn hình/API.

Bảo mật (chỉ áp dụng cho **học viên**; giáo viên, admin, MCP/Data API miễn)
- Tài khoản: giáo viên mật khẩu cố định. Học viên: **admin cấp mật khẩu từng em, hiệu lực 2 tiếng từ lúc tạo**.
  **Bỏ tự đăng ký và đăng nhập Google.** Hết 2 tiếng: **cho làm nốt bài đang mở**, không mở đề mới.
- Khoá khi **2 phiên cùng lúc ở 2 IP khác nhau** (đổi mạng, phiên cũ tắt thì không khoá).
- Chống cào: request dồn dập / mở nhiều đề trong thời gian ngắn → khoá; ngưỡng Claude đặt, admin chỉnh trong wp-admin.
- Chống chụp: chặn copy/chuột phải/in/phím tắt DevTools; làm mờ khi mất tiêu điểm hoặc bấm PrintScreen; đóng dấu tên tài khoản + giờ;
  ghi log vi phạm, **3 lần/buổi** (lần 1–2 cảnh báo) → khoá.
- Nhiều tab: **1 tab, tab mới đá tab cũ**.
- Bị khoá: học viên thấy thông báo nhờ admin mở; admin được báo **trong wp-admin (danh sách + nút Mở khoá) và qua email**.

## Chốt thêm (2026-12-15, nhóm 8: góp ý giáo viên + Dictation/Shadowing)
Chi tiết: D-44 đến D-50, ADR 0013, `memory/12-feedback-2026-12-15-drills.md`.
- Kéo thả: **đáp án luôn dùng lại được** (mọi dạng). Thanh số câu **một hàng cuộn ngang** (‹ ›), thanh audio luôn hiện; cuộn mượt trên máy tính bảng.
  Thiết bị dùng: máy tính bảng, laptop và điện thoại.
- Bài được giao: **học viên tự chọn** Luyện tập / Thi thật khi bắt đầu.
- **Dictation + Shadowing**: nạp nội dung YouPass (giấy phép bao gồm, kể cả audio Cambridge), lõi nghe – chép, chọn 10/20/cả bài, lộ trình + kế hoạch học như YouPass;
  Shadowing chấm OpenAI mức sâu (Whisper + model nghe audio), đạt ≥ 80% qua câu, ghi âm giữ 7 ngày.
- Tự luyện tự do + giáo viên giao bài; bài giao tính nộp khi **xong toàn bộ**. Chỉ có Báo lỗi, không bình luận.
- Giáo viên xem ở: ngăn chi tiết học viên, trang Giao bài, Báo cáo, Kho đề console.
- Nạp bằng **script chạy lại được** (adapter `youpass-drills`). Làm hết rồi deploy một lần.
