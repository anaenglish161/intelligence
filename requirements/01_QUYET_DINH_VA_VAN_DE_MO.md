# DANH SÁCH QUYẾT ĐỊNH ĐÃ XÁC NHẬN & VẤN ĐỀ CÒN MỞ

Ngày lập: 2026-12-08 · Áp dụng cho REQ-01 (Website 1 — derival.online) và REQ-02 (Website 2 — miaenglish.online).
Nguyên tắc: quyết định ở đây **không được thay đổi** khi triển khai nếu không có xác nhận mới của người yêu cầu. Mọi vấn đề chưa xác nhận nằm ở Phần C và không được tự quyết.

---

## A. Quyết định có sẵn trong yêu cầu gốc (mục IX)

| ID | Chủ đề | Quyết định |
|---|---|---|
| D-01 | Thương hiệu | MIA (không dùng "Derival") |
| D-02 | Domain | W1: derival.online (tạm thời) · W2: miaenglish.online |
| D-03 | Repository | W1: `anaenglish161/wordpress` · W2: `anaenglish161/site` |
| D-04 | Độc lập | Hai website độc lập hoàn toàn: tài khoản, đăng nhập, DB, deploy riêng; không SSO; không đồng bộ. Chỉ dùng chung design token, nguyên tắc bảo mật, mẫu giải pháp |
| D-05 | Giao bài W1 | Giao theo từng học viên |
| D-06 | Nhiều giáo viên | Nhiều giáo viên cùng giao bài trong một lớp |
| D-07 | Thu hồi | Ẩn với học viên, giữ toàn bộ dữ liệu |
| D-08 | Hạn | Hạn tài khoản và hạn bài tập độc lập |
| D-09 | Quá hạn | Vẫn làm được, đánh dấu trễ |
| D-10 | Lịch sử học viên | Ẩn mặc định; giáo viên cấp quyền xem |
| D-11 | Lịch sử giáo viên | Giáo viên xem đầy đủ |
| D-12 | Realtime | Đáp án hiển thị cho giáo viên ngay khi học viên chọn |
| D-13 | Khoá site | Chưa đăng nhập → chặn toàn bộ |
| D-14 | CAPTCHA | Không dùng |
| D-15 | Vi phạm | Theo ngưỡng hiện tại của Student |
| D-16 | Khoá tài khoản | Khoá đăng nhập + đăng xuất mọi thiết bị; admin mở khoá |
| D-17 | AI giáo viên W2 | ChatGPT + Claude, trải nghiệm như app chính chủ, token MIA, lịch sử & usage riêng từng giáo viên (cách triển khai: xem D-W2-01) |
| D-18 | AI Speaking | Như Advanced Voice Mode; hội thoại tự do định hướng tiếng Anh; 6 tiêu chí đánh giá |
| D-19 | Hồ sơ học viên W2 | Theo từng tài khoản |
| D-20 | Nhập điểm | Thủ công + Excel |
| D-21 | Báo cáo AI | Có |
| D-22 | Phụ huynh | Không có tài khoản phụ huynh |
| D-23 | Giới hạn Speaking | Giáo viên đặt |
| D-24 | Quy mô | < 10 giáo viên, < 30 học viên đồng thời |
| D-25 | Âm thanh | Lưu có thời hạn, tự xoá |
| D-26 | Giao bài W2 | Giai đoạn sau |
| D-27 | Hosting/deploy | Hostinger; deploy tự động từ GitHub |
| D-28 | Giao diện (§16) | **Thay bo góc 12 px và bóng ≤ 2 mức** bằng claymorphism v2 (2026-12-09, chủ dự án duyệt): thẻ 28, modal 36, nút 18, ô nhập 16, bóng clay nhiều lớp; bỏ Lora; ô nhập kiểu gối trắng nổi. ADR 0012 |
| D-29 | Đăng ký (W1) | **Bỏ mục "Dữ liệu cá nhân"** (2 ô đồng ý học viên ≥16 / phụ huynh) ở trang đăng ký derival.online, kể cả bước bắt buộc phía máy chủ (2026-12-09, chủ dự án yêu cầu qua góp ý artifact). Hệ quả: tài khoản mới không ghi `_mia_consent_at`; trang không còn câu thông báo giáo viên và Claude xử lý dữ liệu. Có thể thêm lại dạng một dòng thông báo không cần tích nếu cần. Chưa deploy. |
| D-30 | Giao diện (§16), cả hai site | **Clay v3.3** (2026-12-09, theo góp ý của chủ dự án; deploy production 2026-12-09, xem D-37). (1) Đầu trang derival chỉ còn các mục chung: Luyện đề, Bài được giao, Kết quả, Từ vựng, kèm một nút tài khoản mở menu. Kỹ năng chỉ nằm ở thanh kỹ năng của trang luyện đề; cột trái chỉ còn Bộ lọc. Không lặp thông tin điều hướng. (2) Logo rút gọn là icon mũ (`mia-hat.png`, tách từ logo) ở cột điều hướng, header học sinh, trang đăng nhập miaenglish và chân trang derival. (3) Header học sinh miaenglish và chân trang derival thành thanh clay nổi. (4) Trên máy tính, `<select>` mở danh sách clay; trên điện thoại giữ bộ chọn gốc. (5) Nút xoá trong hộp xác nhận phải nhấn giữ 1,2 s. (6) Thanh cuộn 4→6 px, chỉ hiện khi rê chuột hoặc đang cuộn, chừa góc bo. (7) Token chuyển động lấy từ webberui, react-bits, smoothui (`easing.out`, `press-scale` 0.97, `hide-delay` 900 ms), token v3.3.0. Mã dùng chung: `clay.js`. |
| D-31 | Tài khoản học viên (W2) | **Bỏ tự đăng ký trên miaenglish.online** (2026-12-09, chủ dự án yêu cầu qua góp ý artifact; thay D-W2-06). Bỏ trang `/register/` và form đăng ký; trang đăng nhập ghi "Chưa có tài khoản? Hãy hỏi giáo viên của bạn." Tài khoản học sinh do giáo viên tạo trong console (Học sinh → Học sinh mới) hoặc nhập Excel. Giữ trang chờ duyệt cho tài khoản còn trạng thái chờ. Chưa deploy. |
| D-32 | Giao diện, cả hai site | **Clay v3.4** (2026-12-09, góp ý artifact): logo gọn = **mũ + chữ M** (`brand/logo/mia-mark-transparent.png`, file `mia-mark.png` thay `mia-hat.png`; trong rail console đặt trên ô kem). Footer derival.online thành **khối clay** bo góc 3xl, cách nội dung 64px, khác hẳn header dạng viên thuốc: thương hiệu + một câu giới thiệu, "Cách học" 3 bước, "Cần hỗ trợ?", hàng cuối © + nút "Lên đầu trang"; không lặp link header. Thanh kỹ năng kho đề căn giữa theo menu header. Mép mờ của thanh cuộn ngang chỉ còn mờ tới 35% (trước là trong suốt, làm nút bên phải khó thấy) và chỉ áp cho thanh thật sự cuộn ngang. Đầu trang console xuống dòng gọn trên điện thoại; bỏ viền focus của vùng nội dung chính. Chưa deploy. |
| D-33 | Header derival.online | **Header v3.4** (2026-12-09, góp ý artifact): thanh viên thuốc cao 64px (điện thoại 56px), luôn cách mép màn hình một khoảng gutter (16–32px), lề trong 24/12px, logo 48px (điện thoại 40px), mục menu và nút tài khoản cao 44px. Menu xổ trên điện thoại thẳng hàng với thanh. Thanh kỹ năng kho đề dính ngay dưới header mới. Chưa deploy. |
| D-34 | Điều hướng, cả hai site | **Mục đang chọn lún xuống nền kem** (2026-12-09, góp ý artifact; token 3.4.0): `nav.item-bg-active` = `color.surface-sunken`, `item-shadow-active` = `shadow.clay-press` (lõm), `item-border-active` = `color.edge-clay` (bỏ viền xanh). Áp cho menu header, thanh kỹ năng, nút ngôn ngữ. Header derival.online bỏ dải nền mờ bao quanh thanh viên thuốc; chỉ thanh có nền mờ nhẹ. Chưa deploy. |
| D-35 | Kho đề derival.online | **Kỹ năng thành tab dọc bên trái** (2026-12-09, góp ý artifact; thay phần căn giữa của D-32): Reading/Listening/Writing/Speaking là thẻ clay ở đầu cột trái, phía trên Bộ lọc; cả cột dính khi cuộn. Trên điện thoại vẫn là dải cuộn ngang phía trên danh sách. Chưa deploy. |
| D-36 | Trang làm bài derival.online | **Thanh điều hướng câu hỏi dạng dock clay** (2026-12-09, góp ý artifact), chỉ ở chế độ luyện tập (chế độ thi thật giữ giao diện chính thức): dãy số câu nằm trong khay lõm kem; câu chưa làm là nút trắng nổi, câu đã làm là nút xanh đậm, câu đang xem có vòng sáng; thêm ô tiến độ "x/y đã làm" kèm thanh tiến độ. Writing: thanh điều hướng hiện số từ so với yêu cầu (vd 120/250 từ) thay vì để trống. Nút Hoàn thành/Nộp bài khi chưa bấm được vẫn đọc rõ (nền kem lõm, chữ đậm). Chưa deploy. |
| D-37 | Giao diện, cả hai site | **Chốt và deploy clay v3.3–3.4 lên production** (2026-12-09, chủ dự án duyệt artifact "Mia · tất cả trang"): D-30 đến D-36 là bản đã duyệt. Token design 3.4.0 (601 token, 91 cặp tương phản AA). Merge vào `main` ở `design`, `wordpress` (derival.online) và `site` (miaenglish.online). Quy tắc: artifact được dựng từ chính CSS/JS/PHP của repo, nên khi deploy phải chứng minh tài sản trong artifact giống từng byte với repo. Quá trình và bài học: `memory/11-clay-v3-artifact-review.md`. |
| D-38 | Giao diện, cả hai site | **Sửa theo góp ý trên production** (2026-12-09, chủ dự án xem site thật): (1) derival.online: footer luôn nằm ở đáy (body là cột flex cao tối thiểu 100dvh, `.site-main` giãn ra; trang làm bài không áp dụng). (2) miaenglish.online: header học viên dùng đúng kiểu viên thuốc của derival (v3.4, D-33): lề ngoài viên thuốc, cao 64px, logo mũ + M 48px, mục 44px, mục đang chọn lún nền kem (D-34), bỏ giếng lõm quanh tab và dải mờ quanh header. (3) Console quản lý, trang Báo cáo: các khối cách nhau bằng gap (bộ lọc, lưới thẻ, thẻ), nút Tải CSV về cuối hàng, ẩn thanh tab khi chỉ có một tab, dạng câu yếu hiện tên đã dịch (`Content::type_label`, trường `label` mới trong `weak_types`) dạng thanh tỉ lệ. Quy tắc chung: `[data-pane]` và `[data-body]` trong console xếp bằng gap. |
| D-39 | Giao diện, cả hai site | **Đợt 2 góp ý production + rà soát token hai site** (2026-12-09). (1) Ngăn chi tiết học viên (console cả hai site): bỏ margin âm của thanh tab (gây đè hàng nút); nội dung ngăn xếp bằng gap. (2) Cài đặt miaenglish.online: markup về `.mia-settings` + `nav.mia-vtabs`; tab dọc clay chung hai console (thẻ nổi chứa tab, mục chọn lún kem). (3) derival.online: console phía front không in `clay.js` nên select hiện danh sách mặc định của trình duyệt; đã in `mia-clay`. Token 3.5.0: `nav.item-bg-hover` = `color.surface-sunken` (hover kem, không tô xanh). Deploy derival.online thêm `wp cache flush` + `wp litespeed-purge all` như W2. (4) Chế độ giao bài: ẩn tab "Luyện đề" với học viên (kho đề tự chuyển về Bài được giao). (5) Hộp Báo lỗi trên trang làm bài: overlay gắn vào `<body>` nên thiếu biến `--mx-*`; biến nay áp cho `.mia-x-modal/-toast/-pop/-notes/-selbar`; focus đầu tiên vào lựa chọn, không vào nút đóng. Rà soát: không còn biến `--mia-*` nào được dùng mà không có trong token; console.css hai site chỉ khác phần riêng (nhập Excel, ảnh AI). |
| D-40 | derival.online: đăng nhập, mật khẩu, console | (2026-12-09, góp ý production) (1) Hộp đăng nhập/đăng ký về giữa màn hình: quy tắc footer ở đáy (D-38) đè `display: grid` của trang đăng nhập, nay chỉ áp cho trang có footer (`body:has(> .site-footer)`). (2) **Cấp mật khẩu như miaenglish.online**: tạo tài khoản giáo viên/nhân viên hoặc bấm "Mật khẩu mới" sẽ sinh mật khẩu hiện một lần và gắn cờ `_mia_must_change`; lần đăng nhập đầu console bật hộp đổi mật khẩu không đóng được; đổi xong xoá cờ, mật khẩu mới phải khác mật khẩu cũ. Học viên giữ như cũ (giống W2). (3) Console có mục **Luyện đề** mở kho đề như học viên thấy (tab mới); trang luyện đề có sẵn link quay lại trang giáo viên. |
| D-41 | Console derival.online: tab Đề thi | (2026-12-09, chủ dự án yêu cầu) **Kho đề cho giáo viên giống trang Luyện đề của học viên**: tab kỹ năng dọc bên trái (clay vtabs), lưới thẻ đề cùng kiểu thẻ học viên (ô ảnh lõm, số lượt làm, Part/Task, dạng câu, số câu · phút · band trung bình, nhãn Nháp/Riêng tư và số báo lỗi). Mỗi thẻ có nút **Giao bài** (mở hộp giao đề đã chọn sẵn đề), Xem trước, Sửa; đề chưa xuất bản ghi "Xuất bản để giao bài". Nút chuyển **Thẻ / Danh sách** (nhớ lựa chọn); dạng danh sách giữ thao tác hàng loạt (giao nhiều đề, xuất bản, ẩn, thùng rác) và có thêm nút Giao bài từng dòng. API `admin/tests` trả thêm `card` (từ `Practice::summary`). |
| D-42 | Không gian AI miaenglish.online | (2026-12-09, chủ dự án báo lỗi) **Tạo ảnh xoá ô nhập ngay khi bấm** (trả lại nội dung nếu lỗi), giống luồng gửi tin. **Khung chat cao hết màn hình**: quy tắc D-38 `.mia-main [data-body]` (grid, align-content:start) làm `.mia-aiws` co về min-height 30rem; `.mia-aiws[data-body]` đặt lại `display:block`. Trên điện thoại, khi thanh bên đóng, lưới chỉ còn một hàng `minmax(0,1fr)`. Bài học: quy tắc bố cục chung theo thuộc tính (`[data-body]`) phải loại trừ các vùng toàn màn hình. | Chốt |
| D-43 | Codex tự kết nối, khung chat chỉ cuộn dọc (miaenglish.online) | (2026-12-09, chủ dự án báo lỗi) Giáo viên phải nhờ quản trị vào Cài đặt → AI → Kiểm tra Codex thì Codex mới trả lời. Nút đó chỉ chạy `codex login status` (nạp và làm mới phiên đăng nhập ChatGPT). Nay site tự làm: **cron mỗi giờ** (`Codex::keepalive`), **trước câu trả lời** nếu 30 phút chưa làm (`mias_codex_warm`), và **thử lại một lần** sau khi làm mới nếu `codex exec` lỗi nhanh (<60 giây, không phải lỗi model/giới hạn gói/giáo viên dừng). Lỗi ghi vào PHP error log. Khung tin nhắn `overflow-x: hidden`, chữ dài tự xuống dòng, `pre` gói dòng, ảnh tối đa 100%, bảng rộng cuộn trong bảng. | Chốt |
| D-44 | Trang làm bài derival.online | (2026-12-15, góp ý giáo viên khi học viên dùng Listening/Reading) (1) **Kéo thả: đáp án luôn còn trong danh sách** sau khi kéo, mọi dạng (matching features/endings/headings, summary): đáp án đã dùng chỉ có dấu "đã dùng" (chủ dự án chọn "luôn cho dùng lại"). Lỗi cũ: `objective.js` tự ép các dạng matching thành dùng một lần, bỏ qua dữ liệu đề (đề 18–23 ghi "NB You may use any person more than once"). Kéo bằng pointer events: chuột kéo ngay, tay giữ ~0,2 giây rồi kéo, vuốt thường vẫn cuộn; kéo được từ ô này sang ô khác. (2) **Thanh số câu một hàng cuộn ngang** có nút ‹ ›, lăn chuột/vuốt, tự cuộn tới phần/câu đang làm; mọi kỹ năng, cả Luyện tập và Thi thật. Chiều cao thanh dưới và thanh audio được đo thật (`--mx-bottom-h`, `--mx-audio-h`) nên thanh audio không bị che. (3) **Cuộn cột câu hỏi trên máy tính bảng**: Listening chỉ còn một vùng cuộn (bỏ cuộn lồng), `overscroll-behavior: contain`; điện thoại: cột câu hỏi chừa chỗ cho hai thanh cố định. | Chốt |
| D-45 | Bài được giao (W1) | (2026-12-15) **Học viên tự chọn giao diện** khi bắt đầu bài được giao: bấm Bắt đầu hiện hộp chọn Luyện tập / Thi thật như kho đề (`list.js`). Bài đang làm dở tiếp tục đúng chế độ đã chọn (nháp giữ `mode`). Dictation/Shadowing không có hộp chọn. | Chốt |
| D-46 | Dictation + Shadowing (W1) | (2026-12-15, thay phần "Hoãn: Dictation, Shadowing" của nhóm 6) **Làm cùng đợt với D-44/45, deploy một lần.** Mỗi bài Dictation và mỗi câu hỏi Shadowing là một `mia_item`, kỹ năng `dictation` / `shadowing` (interaction `dictation` / `shadow`), nên giao bài, lịch sử, console dùng chung. Trang `/dictation/` (lộ trình Part 1–4 theo sách Cambridge + kế hoạch học) và `/shadowing/` (chủ đề); bài mở ở permalink của item. Lối vào: kho đề (Listening → Dictation, Speaking → Shadowing) và đầu trang của học viên ở chế độ giao bài. Chi tiết: ADR 0013. | Chốt |
| D-47 | Chấm Dictation/Shadowing, báo cáo | (2026-12-15) Lượt làm vào `mia_attempts`, `scale` = `dictation`/`shadowing`, `raw/max` = số từ đúng / số từ (Dictation) hoặc tổng điểm câu / 100 × số câu (Shadowing), `scaled_score` NULL (không làm lệch band). So từ: LCS theo từ, không phân biệt hoa thường/dấu câu, gạch nối và `/` tách từ, chấp nhận cách viết khác của nguồn (`accept`). Giáo viên xem: ngăn chi tiết học viên (tổng + lượt gần đây + từ hay sai), trang Giao bài (cột điểm %), Báo cáo (cột Dictation/Shadowing % + số bài, có trong CSV), Kho đề console (tab Dictation/Shadowing, nút Giao bài từng thẻ). Chỉ có nút Báo lỗi, **không có bình luận/👍👎**. | Chốt |
| D-48 | Quyền dùng Dictation/Shadowing | (2026-12-15) **Tự luyện tự do + giao bài**: học viên luôn mở được mọi bài Dictation/Shadowing, kể cả khi bật chế độ giao bài; giáo viên giao thêm như giao đề. Bài giao chỉ tính **đã nộp khi xong toàn bộ** (Dictation: không cho chọn 10/20 câu; Shadowing: đọc qua mọi câu). | Chốt |
| D-49 | Shadowing: chấm và ghi âm | (2026-12-15) **Chấm bằng OpenAI, mức sâu**: mỗi lần đọc gửi Whisper (`whisper-1`, mốc thời gian từng từ) + model nghe audio (`mia_pron_model`, mặc định `gpt-audio-mini` từ D-55) song song; điểm = 60% độ khớp từ + 40% điểm phát âm (chỉ độ khớp từ khi model phát âm không trả lời); **đạt ≥ 80% mới qua câu**, sau 3 lần chưa đạt vẫn cho qua. Kết quả do server ghi (user meta), trình duyệt không gửi điểm. **Ghi âm giữ 7 ngày** (cron xoá `uploads/mia-private/shadow/`). Không có khoá OpenAI: vẫn nghe mẫu, không ghi âm. Chi phí vào bảng chi phí AI (loại `shadowing`). | Chốt |
| D-50 | Nội dung Dictation/Shadowing từ YouPass | (2026-12-15) Chủ dự án xác nhận **giấy phép YouPass bao gồm cả app Dictation (160 bài, audio + lời Cambridge IELTS 16–20) và Shadowing (câu mẫu + audio giọng nữ/nam)**. Nạp bằng adapter `content-ingest/adapters/youpass-drills` (**chạy lại được**): tab YouPass đã đăng nhập chạy `collect.js` gửi JSON vào raw sink bằng **vé nạp 2 giờ** chỉ cho `youpass-drills/` (MCP `mia_raw_ticket`), rồi `mia_import_drills` chuyển đổi, tải audio về Thư viện Media một lần mỗi file, upsert theo `source` (`ypdict:<id>`, `ypshadow:<id>`). Mặc định Nháp; xuất bản chỉ khi chủ dự án nói (ADR 0009). | Chốt |
| D-51 | Nút Báo lỗi trang web, cả hai site | (2026-12-15, chủ dự án yêu cầu) **Mọi trang tương tác có một tab nhỏ "Báo lỗi" ở mép phải** (34 px, hiện chữ khi rê chuột; điện thoại 30 px, gần đáy) cho **người đã đăng nhập** (học viên, giáo viên, quản trị; khách không gửi được, không CAPTCHA). Form: mô tả + tối đa **3 file**: tải ảnh/video lên, dán ảnh (Ctrl+V), kéo thả, **Chụp trang này** (html2canvas-pro 2.6.6, MIT, chỉ tải khi bấm; lỗi thì chụp qua chia sẻ màn hình), **Quay màn hình** ngay trên web (getDisplayMedia + MediaRecorder, tối đa 60 giây, tuỳ chọn kèm micro; trình duyệt không hỗ trợ, ví dụ iPhone, thì ẩn nút). Giới hạn **ảnh 5 MB, video 20 MB** (ảnh lớn tự nén JPEG; không vượt giới hạn upload của PHP); 15 báo lỗi/giờ/người. Tự gửi kèm: URL, tiêu đề trang, trình duyệt, cửa sổ/màn hình, 15 lỗi JS và 15 request lỗi gần nhất (chỉ đường dẫn, không gửi nội dung), phiên bản plugin/commit. Lưu bảng `{prefix}mia_bugs` (derival) / `{prefix}mias_bugs` (miaenglish), file ở `uploads/mia-bugs/YYYY-MM/` sau `.htaccess` chặn truy cập trực tiếp, chỉ phát qua REST cho quản trị (hỗ trợ Range để tua video). **Console → "Báo lỗi trang web"** (chỉ quản trị: `manage_options` / `mias_settings`): danh sách, lọc theo chữ và ngày, ngăn chi tiết (ảnh, video, lỗi JS, request lỗi, JSON đầy đủ), **xoá**, **Xuất ZIP** (`bugs.csv` có BOM cho Excel, `bugs.json` để vá lỗi bằng AI, `files/<id>/`). **Không có trạng thái** (chỉ danh sách + export), **không gửi email/Zalo**. Trang làm bài/drill derival.online: **ẩn tab nổi**; hộp Báo lỗi đề giữ nguyên, chọn "Lỗi tính năng" (Something does not work) thì mở form báo lỗi trang web (kèm mã đề, câu). Báo lỗi nội dung đề vẫn vào `mia_issue` (tab Đề). Code: `mia-core/includes/class-bugs.php`, `mia-site/includes/class-bugs.php`, `assets/bugs/` (giống hệt nhau ở hai plugin), `assets/admin/js/pages/bugs.js` / `assets/console/pages/bugs.js`. | Chốt |
| D-52 | Trang làm bài derival.online (góp ý 2026-12-14) | (2026-12-15, chủ dự án chốt sau khi xem phân tích video, `memory/13-feedback-2026-12-14-exam-ui.md`) (1) **Cho bôi đen chữ trong đề** (bài đọc, câu hỏi, transcript, giải thích) với học viên; copy/cut, chuột phải, in, chụp màn hình vẫn bị chặn và ghi vi phạm như cũ (`guard.js`). (2) **Thi thật có Tô sáng + Ghi chú** (thanh công cụ, phím H/N, thanh nổi sau khi bôi đen), **không có tra từ**; tra từ có lại khi xem giải thích. (3) Nút ◀ ▶ Thi thật đi đúng từng câu, kể cả trong khối nhiều câu. (4) Chip đáp án đã bấm chọn có viền xanh ở Thi thật. (5) **Nộp bài thì dừng audio**, trang kết quả không có thanh audio; xem lại thì thanh audio mở khoá (dừng, tua, tốc độ). (6) **Tốc độ audio** (Luyện tập): menu chọn 0.75, 0.9, 1, 1.1, 1.2, 1.25, 1.5x, nhớ lựa chọn. (7) **Đồng hồ cả hai chế độ đếm ngược** theo thời lượng đề; đỏ khi còn 10 phút, nhấp nháy 5 giây cuối; Thi thật tự nộp khi hết giờ, **Luyện tập báo hết giờ một lần, cho làm tiếp, hiện thời gian vượt (+02:15)**; trang kết quả hiện thời gian làm bài. (8) Trang kết quả: ô trái có **logo mũ Mia**; vòng tròn ba màu đúng/sai/bỏ qua. (9) Giải thích đóng khi **bấm ra ngoài** hoặc Esc. (10) **Thẻ hướng dẫn kéo thả** lần đầu (ảnh động, 3 bước, "Đã hiểu"), nút (?) xem lại. (11) **Tra từ**: gọi song song từ điển Anh + **OpenAI cho nghĩa tiếng Việt theo ngữ cảnh câu** (model `mia_lookup_model`, mặc định `gpt-5.6-luna` từ D-55, cache 30 ngày, ghi chi phí AI), MyMemory khi không có key hoặc OpenAI lỗi; nút "Nghe" có chữ, dùng giọng trình duyệt khi thiếu/lỗi file đọc. Ngôn ngữ giao diện Thi thật **theo VI/EN học viên chọn** (không ép tiếng Anh). Listening chỉ tra từ khi xem lại. mia-core 0.15.0. | Chốt |
| D-53 | Console derival.online: gộp Đề thi + Giao bài, Nhật ký, link phụ huynh | (2026-12-15, chủ dự án yêu cầu sau họp góp ý 3 người, `memory/14-assignments-parent-links.md`) (1) **Một mục menu "Assignments / Giao bài"** thay cho Tests + Assignments; tab: **Đề thi** (giữ nguyên giao diện kho đề D-41, nút Giao bài từng thẻ, chế độ Danh sách giao nhiều đề) · **Theo dõi** · **Live** · **Nhật ký** · **Báo lỗi đề**. Bỏ tab chọn đề dạng bảng cũ. Link cũ `#/tests` tự chuyển. (2) **Nhật ký giao bài** (bảng `mia_assign_log`): giao, giao lại, đổi hạn, nhắc, mở/ẩn kết quả, thu hồi, khôi phục, học viên bắt đầu/nộp, AI chấm, giáo viên duyệt, mọi sự kiện link phụ huynh; lọc loại/lớp/ngày/chữ; **giữ 90 ngày**. (3) **Link kết quả cho phụ huynh** `/p/<mã>/`, không cần đăng nhập: giáo viên (học viên của mình) và admin tạo, quyền mới `mia_parent_link` (bật sẵn cho giáo viên). Tạo từ tab Theo dõi (chọn bài của một học viên), ngăn chi tiết học viên, trang chấm bài. Một link gồm nhiều bài (tối đa 30), bật/tắt: điểm/band, đáp án từng câu **kèm đề đầy đủ như giáo viên thấy**, nhận xét Writing/Speaking (**nháp AI hiện kèm nhãn chưa duyệt**), ghi âm Speaking. Chưa mở thì hết hạn sau **7 ngày**; lần mở đầu **khoá IP**, IP khác bị chặn (ghi nhật ký); **đóng sau 30 phút** kể từ lần mở đầu. **Đặt lại** (Reset): bỏ khoá IP, link cũ dùng lại được (7 ngày / 30 phút), cả link đã thu hồi; **Thu hồi** bất kỳ lúc nào. Chỉ lưu SHA-256 của mã; link và IP xoá sau 90 ngày. Trang đứng riêng (không header/menu/link sang site), chỉ hiện bài và phần đã chọn, **chỉ mở ở 1 tab** (khoá phía trình duyệt), VI mặc định + nút EN, cho in, không chặn copy/chụp (chủ dự án chọn). Sao chép link + **mã QR** (qrcode-generator 1.4.4, MIT). Trang chi tiết dùng lại màn hình xem lại bài (chế độ chỉ đọc: không làm lại, không tra từ, không báo lỗi); Dictation/Shadowing chỉ có điểm. mia-core 0.16.0. | Chốt |
| D-54 | Nâng cấp giao diện + lớp motion/feel (derival.online) | (2026-12-16, chủ dự án yêu cầu vòng lặp tối đa 5 vòng có agent chấm mù, `decisions/0014-motion-feel-and-ui-polish.md`, `_0_Feedback/2026-12-16-vong-lap-giao-dien.md` ngoài repo) Token **v3.6.0 chỉ thêm** (easing lò xo `linear()`, thời lượng enter/stagger/spring/shake/count/celebrate, `answer.skipped-strong`, `celebrate.1–6`). Lớp `feel.css`/`feel.js` (nảy khi thả, vào trang so le, chọn đáp án bật nhẹ ở Luyện tập, đếm số + pháo giấy theo điểm, âm thanh WebAudio + rung **bật mặc định, tắt được**; console không âm/rung; Thi thật không chuyển động; reduced-motion tắt hết). **CTA chính màu navy** (đỏ chỉ cho sai/nguy hiểm). Sửa 55 lỗi rà soát + lỗi các vòng chấm (ngôn ngữ API theo console `mia_lang`, một kiểu ngày dd/mm/yyyy · HH:mm, bảng console thành thẻ trên điện thoại, menu console có nhãn, trang làm bài responsive, trang phụ huynh lời cho phụ huynh) và lỗi 500 lưu nháp khi không có bài giao mở. Điểm chấm mù 6,59 → 7,59 → 7,69 → 7,92 → **7,97** (chưa đạt 8,5; console 7,44 thấp nhất). Chủ dự án chọn bản vòng 5, **deploy 2026-12-16** (mia-core 0.17.0, mia-theme 0.5.0, wordpress `3d6e360`); bài học: `memory/15-ui-polish-loop-lessons.md`. | Chốt |
| D-55 | Chấm AI Writing/Speaking theo cách mới + đối chiếu định kỳ với YouPass | (2026-12-19, chủ dự án yêu cầu sau báo cáo so sánh Mia–YouPass, `decisions/0015-grading-calibration.md`, `memory/16-grading-youpass-2026-12-19.md`) Model chấm **gpt-5.6-luna** (0.18.1, thay gpt-4.1-mini sắp ngừng), phát âm **gpt-audio-mini**, chép lời **gpt-4o-mini-transcribe**. Writing: tìm lỗi trước (cụm ngắn), hội đồng 3 lượt **tách TR+CC và LR+GR**, đặc điểm band trong prompt, **lớp luật** (thiếu chữ TR −1, Task 2 < 175 từ trừ thêm 1, overview thiếu/sai TR ≤ 5, ≥ 2 số liệu sai TR ≤ 6, LR/GR ≤ 8), nhận xét 3 phần cố định; nâng cấp **sửa đúng ý** (từng chỗ sửa + giải thích). Speaking: số liệu trôi chảy từ timestamp, **< 10 từ không chấm** (mời nói lại), < 25 từ FC/LR ≤ 5, hội đồng 3 lượt, lỗi bước phát âm báo trong Settings. Bảng bù `mia_grade_calibration` (mặc định 0, **ghi khi chủ dự án duyệt từng lần**). Workflow `workflows/grading-calibration` (chỉ chạy ở Claude desktop khi được yêu cầu): nộp bài Mia lên YouPass PRO (≤ 15 lượt/đề/chu kỳ), so lệch, ghi đè kết quả YouPass (điểm + giải thích + lỗi) qua `external-review`, học viên thấy **"Giáo viên đã rà soát"**, bản Mia giữ để khôi phục. Sửa feedback 19/12: nút Làm lại (ẩn khi học viên không được làm lại), Báo lỗi có **nút chụp trang + dán ảnh**, bảng đề import bị đè chữ, danh sách đáp án kéo-thả luôn trong tầm nhìn. Chấm lại bài AI cũ sau deploy. mia-core 0.18.0. | Chốt |
| D-56 | Bỏ Lớp học, bỏ giáo viên chấm, tab Giao bài giống /tests/, trạng thái bug report | (2026-12-19, chủ dự án duyệt sau rà soát 16 bug report, mia-core **0.19.0** `dbb8d07`, `memory/17-bugfix-2026-12-19.md`) **Bỏ hẳn khái niệm lớp**: không còn trang Lớp học, bộ lọc lớp, giao bài theo lớp, mở giờ học theo lớp; ai có quyền xem học viên thì thấy **tất cả** học viên (dữ liệu lớp cũ giữ trong DB). **Bỏ giáo viên chấm điểm**: trang Chấm bài chỉ hiện Band AI + cột **YouPass** (từ workflow đối chiếu); bài AI lỗi có nút Chấm lại bằng AI, bài quá ngắn ghi 'Quá ngắn – không chấm'. **Writing dưới số từ tối thiểu không được tự bấm nộp** (hết giờ vẫn tự nộp và chấm bình thường); đếm từ tính cả số. **Học viên được làm lại (luyện tập) đề đã giao và đã nộp** dù bật chế độ chỉ làm bài được giao; lần làm lại không tính vào bài giao, học viên xem được kết quả. Tab Giao bài > Đề thi **giống trang /tests/** (cùng bộ lọc); bỏ 'Gói Luyện đề PRO' khỏi bộ lọc Nguồn. Link sang youpass trong nội dung đề hiển thị thành chữ. **Bug report có trạng thái** open/done/wontfix/needinfo (chỉ admin thấy); phiên Claude sửa xong + deploy thì đánh dấu done kèm phiên bản qua `workflows/bug-fix`. | Chốt |
| D-57 | Múi giờ derival.online | (2026-12-26) Đặt múi giờ site **Asia/Ho_Chi_Minh** (trước đây UTC, hạn nộp lệch 7 tiếng); lùi 7 tiếng hạn của các bài đã giao; 5 bài thật ra nộp trễ **giữ là đúng hạn**. Đã viết trên nhánh `wordpress` (chạy một lần khi deploy), chưa deploy; xem phiếu P1 ở `memory/19-phieu-loi-site-2026-12-26.md`. | Chốt |
| D-58 | Phép deploy | (2026-12-26, thay D-DEP và quy ước 2026-12-03 "AI được push thẳng `main`") **Luôn hỏi chủ dự án trước mỗi lần deploy.** Được bảo "sửa"/"làm" thì code và thử trên nhánh, rồi xin phép đẩy `main` của `wordpress`/`site`. Không cần sao lưu toàn bộ database trước mỗi lần deploy. | Chốt |
| D-59 | Workflow Claude chấm nháp | (2026-12-26, hệ quả D-56) `workflows/grading` **ngừng dùng**; giữ rubric để tham khảo. | Chốt |
| D-60 | Màu focus | (2026-12-26, thay REQUIREMENT_01 §16) Viền focus **giữ navy**; xanh da trời không đạt tương phản 3:1. | Chốt |
| D-61 | Quy trình làm việc của Claude | (2026-12-26) Áp dụng skill **`work-loop`** cho vá lỗi, phát triển, nâng cấp (ADR 0016). **Tự áp dụng, chủ dự án không phải nhắc**: môi trường cloud "MIA WEBSITE" cài lời nhắc vào mỗi yêu cầu (`.claude/hooks/`). | Chốt |
| D-62 | Học viên xem lại bài đã nộp | (2026-12-26, **thay D-W1-03**, sửa D-W1-13) Học viên xem lại **mọi bài mình đã nộp** bất cứ khi nào có giờ học; giáo viên đóng được từng bài hoặc chỉ mở điểm. Code trên nhánh `wordpress`, chưa deploy. | Chốt |
| D-63 | Dashboard quản trị | (2026-12-26) **Giữ dashboard hiện có** cho admin và giáo viên; chỉ thêm và nâng cấp, không làm mới, không bỏ chức năng nào. | Chốt |
| D-64 | Từ vựng và động lực | (2026-12-26) Từ vựng: viết câu IELTS theo cụm 10 từ thay flashcard, so câu mẫu trước, AI khi cần. Động lực: tiến bộ theo lỗi và chúc mừng; **không** chuỗi ngày, **không** xếp hạng. | Chốt |
| D-65 | Chất liệu đất sét | (2026-12-26, chủ dự án chọn bằng ảnh so sánh ba mức) **Mức C: khối dày, thẻ mang màu kỹ năng.** Bóng dày, môi sáng, bụng tối; thẻ bài và ô số dùng nền nhạt của kỹ năng (`gradient.skill-*`); đoạn đọc và bảng dài giữ nền trắng. Thứ bậc bằng độ sâu. Gu: tinh gọn kiểu Apple và vui kiểu Duolingo, vẫn không chuỗi ngày, không xếp hạng (D-64). Code trên nhánh, chưa deploy. | Chốt |
| D-66 | Trang đầu học viên | (2026-12-26) Giá trị số một: **mở ra biết hôm nay làm gì**. Trang /assigned/ xếp việc theo thứ tự (trễ hoặc sắp hạn → bài sửa mới → từ cần ôn → bài gần hạn nhất), có vạch tiến độ trong ngày. Điện thoại và máy tính bảng dùng **thanh 4 mục ở đáy** (Bài tập, Kết quả, Từ vựng, Thêm). Khu học viên được đổi bố cục mạnh; dashboard giữ khung và mọi chức năng (D-63). | Chốt |
| D-67 | Tên đề và quyền CSV | (2026-12-26) Khi hiển thị bỏ cụm "MIA Collect –" đầu tên đề (dữ liệu giữ nguyên). Nút Tải CSV ở Báo cáo chỉ hiện với quyền Xuất dữ liệu. **Giữ nguyên** band ước lượng của bài dưới 26 câu ở phía giáo viên và giờ làm của đề lẻ (chủ dự án không chọn đổi). Lên site thật khi xong cả loạt vòng 1.x, vẫn hỏi trước (D-58). | Chốt |
| D-68 | Lên site bản 1.6 | (2026-12-27, bổ sung D-57) Múi giờ: **bài còn hạn và chưa làm giữ hạn học viên đang nhìn thấy** (lúc hỏi là 18 bài của 5 em, 29/12 khoảng 19:32); mọi hạn khác lùi 7 giờ như D-57. 6 lượt làm đề 3984 (#55, 58, 59, 92, 94, 99) **giữ nguyên điểm**. Đề Writing ghi tối thiểu 151 từ **sửa thành 150**. Đưa lên ngay sau khi chủ dự án duyệt artifact 1.6, khi không có em nào đang làm bài, sao lưu trước. **Đã deploy 2026-12-27 (mia-core 0.20.0, `d5684ce`).** | Chốt |
| D-69 | Loạt 2.x: hết vẻ "AI làm" | (2026-12-27, từ video "17 Design Polish Tips") Hướng **bớt và thống nhất**: ít kiểu chữ, ít kiểu bóng, bỏ phần thừa, nổi dấu ấn riêng của Mia. Không đổi diện mạo mạnh. 3 vòng (2.1–2.3). | Chốt |
| D-70 | Khối nổi chỉ ở chỗ bấm được | (2026-12-27, làm rõ D-65) Nút, thẻ bài, tab giữ khối dày mức C, có thể rõ hơn; khung chỉ chứa nội dung thì bóng nhẹ. Không làm phẳng. Duyệt bằng ảnh cạnh nhau. | Chốt |
| D-71 | Tên hiện ra ngoài | (2026-12-27) Tab trình duyệt và thẻ xem trước link: **Mia English**, có ảnh và câu giới thiệu. | Chốt |
| D-72 | Xưng hô | (2026-12-27) Gọi học viên là **"em" ở mọi nơi** (giao diện, thông báo, nhận xét AI). Với giáo viên và quản trị thì tránh xưng hô. | Chốt |
| D-73 | Bài làm qua loa | (2026-12-28) Bài Reading/Listening **làm qua loa** (dưới 1/5 thời gian thật và đúng dưới 40%) không tính vào band trung bình, xu hướng và dạng câu yếu; vẫn hiện trong danh sách với nhãn. Duyệt cùng lệnh deploy bản 2.3 (câu hỏi duyệt nêu rõ cách tính này). Lúc deploy: 7/136 bài của học viên bị loại, cả 7 đúng 0 câu. | Chốt |

## B. Quyết định mới chốt qua phỏng vấn (2026-12-08)

### Website 1

| ID | Câu hỏi | Quyết định của người yêu cầu | Ảnh hưởng trong REQ-01 |
|---|---|---|---|
| D-W1-02 | "Hạn tài khoản" là gì? | **Chính là khung giờ học** (`_mia_pw_until`) | ACC-04, BL |
| D-W1-03 | Học viên xem kết quả sau khi nộp? | **Thấy đầy đủ ngay, sau đó ẩn** | HIS-01 (vé xem 1 lần) |
| D-W1-04 | Phạm vi giáo viên | **Tất cả học viên** (giữ `mia_view_all`) | SEC-04 |
| D-W1-05 | Bảo mật giáo viên | **IP kép/đăng nhập 2 nơi + request dồn dập/cào dữ liệu + chụp màn hình/DevTools (3 lần)**; **không** giới hạn thời lượng đăng nhập (cookie 1 năm giữ nguyên) | SEC-05, SEC-06, SEC-07 |
| D-W1-06 | Xử lý dấu vết YouPass | **Chỉ lọc khi hiển thị** (không sửa dữ liệu gốc, slug giữ nguyên) | BRD-01, BRD-02 |
| D-W1-07 | Đăng ký | **Giữ tự đăng ký + duyệt** | ACC |
| D-W1-08 | Data API / backup | **Giữ nguyên** (rủi ro được chấp nhận) | SEC-11 |
| D-W1-09 | Quá hạn chưa bắt đầu | **Vẫn làm được, đánh dấu trễ** | BL |
| D-W1-10 | Số lần làm mỗi bài giao | **1 lần, giáo viên giao lại nếu cần** | ASG-08 (reassign) |

### Website 2

| ID | Câu hỏi | Quyết định | Ảnh hưởng trong REQ-02 |
|---|---|---|---|
| D-W2-01 | Cách triển khai AI giáo viên (sau khi xác định nhúng subscription dùng chung vi phạm điều khoản) | **A3 — ChatKit (OpenAI) + giao diện Claude tự dựng**, chạy bằng API key tổ chức | AIW-01..07 |
| D-W2-03 | Chấm phát âm | **Chỉ OpenAI như Website 1** | SPK-08 |
| D-W2-04 | Thời hạn lưu âm thanh | **7 ngày** | SPK-06, BL-08 |
| D-W2-05 | Hiện trạng W2 | **Đã cài WordPress mới, trống** | Mục 6, 22 |
| D-W2-06 | Tài khoản học viên | ~~Tự đăng ký + duyệt~~ → **giáo viên tạo tài khoản** (thay bởi D-31) | PLT-02 |
| D-W2-07 | Tái sử dụng code | **Plugin mới, chép module chọn lọc** từ W1 | Mục 6, 22 |
| D-W2-08 | Nguồn cấu trúc điểm | **Lấy từ Google Drive** của người yêu cầu (file "Mia - Student Performance Tracking") — mô hình suy ra **chờ xác nhận** (OQ-W2-03) | SCO-01..05 |


### Bổ sung — chốt câu hỏi mở (phỏng vấn vòng 5–10, 2026-12-08)

> Các quyết định dưới đây **thay thế** đề xuất tương ứng trong mục 28 của REQ-01/REQ-02. Toàn bộ OQ-W1 và OQ-W2 đã được chốt.

| ID | Thay cho | Quyết định |
|---|---|---|
| D-W1-11 | OQ-W1-08 | Nhãn hiển thị: "MIA Collect", "MIA Simulation", "MIA Collect – Đề thi"; tên đề "YouPass" → "MIA" |
| D-W1-12 | OQ-W1-03, -04 | Ngưỡng giáo viên: 120 request/phút, 60 đề/10 phút; bộ đếm 3 vi phạm màn hình reset sau 24 giờ |
| D-W1-13 | OQ-W1-01 | Phiếu xem kết quả hiệu lực **đến khi hết khung giờ học** hiện tại |
| D-W1-14 | OQ-W1-02 | Writing/Speaking chấm xong sau khi học viên rời trang: giữ quyền xem tới khi chấm xong + 30 phút, báo qua thông báo |
| D-W1-15 | OQ-W1-05 | Giáo viên làm thử Writing/Speaking: **tự động chấm AI** như học viên |
| D-W1-16 | OQ-W1-06 | **Không** có "Tóm tắt bằng AI" trên dashboard |
| D-W1-17 | OQ-W1-07 | Guard màn hình cho giáo viên chỉ ở trang đề + kho đề |
| D-W1-18 | OQ-W1-09 | Thu hồi **không** lưu bản chụp thêm (bản nháp hiện có vẫn giữ theo D-07) |
| D-W1-19 | OQ-W1-10 | Sự kiện realtime giữ **30 ngày** |
| D-W1-20 | OQ-W1-11 | Chỉ admin được xoá hẳn học viên đã có lịch sử, có bước xác nhận |
| D-W1-21 | OQ-W1-13 | `deploy.json` và `/status` **giữ công khai** (SEC-F10 thành rủi ro chấp nhận) |
| D-W1-22 | OQ-W1-14 | Học viên vẫn dùng Sổ từ vựng/tra từ ngoài bài giao |
| D-W1-23 | OQ-W1-12, OQ-W2-10 | Hosting cả hai site: Hostinger **Business/Cloud** |
| D-DEP | — | ~~Cả hai repo: push thẳng `main`, tự deploy~~ → thay bởi **D-58**: hỏi trước mỗi lần deploy |
| D-W2-09 | OQ-W2-03 | Excel: định dạng dọc chuẩn **+** đọc định dạng ngang như Google Sheets hiện tại |
| D-W2-10 | OQ-W2-03 | Có khiên Cambridge 1–5 cho bài loại Exam (L, R&W, S); điểm kỹ năng thang 5 = % đạt × 5 |
| D-W2-11 | OQ-W2-01 | Giáo viên W2 xem **tất cả học viên** |
| D-W2-12 | OQ-W2-14, -18 | **Không giới hạn AI mặc định**: chỉ theo dõi chi phí; admin/giáo viên tự đặt hạn mức khi cần |
| D-W2-13 | OQ-W2-04 | Đăng ký: **chỉ ô đồng ý của phụ huynh**, không thu tên/SĐT người giám hộ |
| D-W2-14 | OQ-W2-06 | Ẩn danh khi gửi AI: mã học viên + tên gọi, chèn lại tên sau |
| D-W2-15 | OQ-W2-12 | AI Speaking **bật ngay** cho học viên; người yêu cầu tự chịu trách nhiệm phần xác minh pháp lý/chính sách |
| D-W2-16 | OQ-W2-02 | 6 cấp độ: Pre-Starters, Starters, Pre-Movers, Movers, Pre-Flyers, Flyers (danh mục sửa được) |
| D-W2-17 | OQ-W2-05 | Học viên xem điểm + biểu đồ của mình (không xem ghi chú giáo viên, báo cáo nháp) |
| D-W2-18 | OQ-W2-07 | Admin chỉ xem hội thoại AI của giáo viên khi điều tra (nhập lý do, ghi log); hội thoại xoá 90 ngày sau khi khoá giáo viên |
| D-W2-19 | OQ-W2-08 | Bảo mật W2 **đầy đủ như W1**: IP kép, rate limit, số trang mở dồn dập, guard màn hình 3 lần → khoá |
| D-W2-20 | OQ-W2-09 | Không làm module điểm danh; "vắng/vô trễ" là trạng thái ô điểm |
| D-W2-21 | OQ-W2-11 | Ngôn ngữ báo cáo & phản hồi Speaking: **giáo viên chọn mỗi lần** (Việt / Anh / song ngữ) |
| D-W2-22 | OQ-W2-13 | Chép lời & đánh giá Speaking giữ tới khi học viên nghỉ + 12 tháng |
| D-W2-23 | OQ-W2-15 | Thang 6 tiêu chí: 1–5 khiên |
| D-W2-24 | OQ-W2-16 | Backup DB W2 lên Google Drive như W1 |
| D-W2-25 | OQ-W2-17 | Không staging; kiểm thử local trước khi push |
| D-W2-26 | — (2026-12-08) | **Bổ sung D-W2-01:** AI workspace có thêm model **Codex** (Codex CLI `codex exec`, đăng nhập gói ChatGPT của chủ site, không API key) cho **cả giáo viên**. Người yêu cầu biết việc dùng chung gói ChatGPT có thể trái điều khoản OpenAI và tự chịu rủi ro. Chạy `--sandbox read-only`; dữ liệu học viên gửi ẩn danh như Claude (mã + tên gọi, ghi `ai_sends`); tự ẩn khi server không chạy được Codex; tối đa 2 tiến trình cùng lúc |
| D-W2-27 | — (2026-12-08) | **Thay D-W2-01, sửa D-W2-26:** AI của website chỉ dùng OpenAI. **Codex là mặc định** cho chat, báo cáo, bản nháp; **OpenAI API** (khóa của site) chỉ dùng khi giáo viên chọn model API hoặc khi Codex không chạy được/bận/lỗi. Model API mạnh nhất: chat `gpt-6.2-astra`, `gpt-6.2-sol`; báo cáo `gpt-6.2-astra`. Bỏ hẳn Claude (khóa Anthropic, model Claude) và ChatKit. **Xóa toàn bộ** cuộc trò chuyện Claude cũ (một lần, khi tải bản mới). Chấm Speaking đổi `gpt-5-mini` → `gpt-6.1-terra` vì gpt-5 tắt ngày 2026-12-11 |

## C. Vấn đề còn mở (tổng hợp)

> **Cập nhật:** mọi OQ dưới đây đã được chốt — xem bảng "Bổ sung" ở trên. Chỉ còn mở các PoC ở C3 (sẽ kiểm chứng khi triển khai).


Mức chặn: **Cao** = chặn giai đoạn tương ứng; TB = cần trước khi nghiệm thu.

### C1. Website 1 (chi tiết ở REQ-01 mục 28)

| ID | Vấn đề | Đề xuất | Mức |
|---|---|---|---|
| OQ-W1-01 | Thời hạn phiếu xem kết quả sau khi nộp (nếu tải lại trang) | 30 phút, mất khi rời trang | TB |
| OQ-W1-02 | Writing/Speaking: học viên rời trang trước khi AI chấm xong có được xem điểm khi chấm xong? | Có: giữ phiếu tới khi chấm xong + 30 phút, báo qua NTF | TB |
| OQ-W1-03 | Ngưỡng rate limit giáo viên (request/phút) và số đề mở/10 phút | 120/phút; 60 đề/10 phút | Cao (SEC-05) |
| OQ-W1-04 | Bộ đếm 3 vi phạm màn hình của giáo viên reset theo chu kỳ nào | 24 giờ | TB |
| OQ-W1-05 | Giáo viên làm thử Writing/Speaking có tự chấm AI không | Không, có nút chấm thử | TB |
| OQ-W1-06 | Dùng AI cho "Tóm tắt bằng AI" trên dashboard | Có, tuỳ chọn, không tự lưu | Thấp |
| OQ-W1-07 | guard.js với giáo viên áp ở đâu | Chỉ trang đề + kho đề | TB |
| OQ-W1-08 | Nhãn thay thế "YouPass Collect", "YouPass Simulation", "YouPass Collect đề thi" | "Collect", "Simulation", "Đề thi sưu tầm" | Cao (BRD-01) |
| OQ-W1-09 | Thu hồi lúc đang làm có lưu bản chụp cuối từ trình duyệt | Có (chỉ giáo viên xem) | TB |
| OQ-W1-10 | Giữ sự kiện realtime bao lâu | 180 ngày | Thấp |
| OQ-W1-11 | Có cho xoá học viên đã có lịch sử | Không, chỉ khoá | Thấp |
| OQ-W1-12 | Gói Hostinger hiện tại của derival.online | Kiểm tra hPanel | Cao (RT, hiệu năng) |
| OQ-W1-13 | `deploy.json` và `/status` đang công khai — có khoá lại | Chỉ trả commit khi có header khoá riêng | TB |
| OQ-W1-14 | Học viên vẫn dùng Sổ từ vựng/tra từ ngoài bài giao | Có (dữ liệu của chính học viên) | Thấp |

### C2. Website 2 (chi tiết ở REQ-02 mục 28)

| ID | Vấn đề | Đề xuất | Mức |
|---|---|---|---|
| OQ-W2-01 | Phạm vi giáo viên W2 | Chỉ lớp mình | Cao (P2) |
| OQ-W2-02 | Có quản lý Pre-Starters/Pre-Movers/Pre-Flyers | Có, cấp phụ | TB |
| OQ-W2-03 | Xác nhận mô hình điểm, khiên 1–5, công thức thang 5, nhập định dạng ngang | Dọc + chuyển đổi ngang | **Cao (P2, P3)** |
| OQ-W2-04 | Thu thông tin người giám hộ khi đăng ký | Có | Cao (P1) |
| OQ-W2-05 | Học viên có xem điểm của mình | Có, không xem ghi chú | TB |
| OQ-W2-06 | Ẩn danh hoá dữ liệu gửi AI | Có | Cao (P4) |
| OQ-W2-07 | Admin xem hội thoại AI giáo viên; giữ hội thoại khi giáo viên nghỉ | Chỉ khi điều tra; 90 ngày | TB |
| OQ-W2-08 | Áp bảo mật kiểu W1 cho W2 | Throttle + rate limit API | TB |
| OQ-W2-09 | Có module điểm danh | Không, chỉ trạng thái kết quả | Thấp |
| OQ-W2-10 | Thông tin hosting miaenglish.online | Kiểm tra hPanel | Cao (P1) |
| OQ-W2-11 | Ngôn ngữ báo cáo & phản hồi Speaking | Việt / song ngữ | TB |
| OQ-W2-12 | Chính sách OpenAI cho trẻ vị thành niên + pháp lý dữ liệu trẻ em VN | Bắt buộc xác minh | **Cao (P6)** |
| OQ-W2-13 | Thời hạn giữ văn bản chép lời/đánh giá | Tới khi nghỉ + 12 tháng | TB |
| OQ-W2-14 | Hạn mức Speaking khởi tạo | 10 phút/phiên, 20 phút/ngày | TB |
| OQ-W2-15 | Thang & rubric 6 tiêu chí | 1–5 khiên | TB |
| OQ-W2-16 | Phương án sao lưu DB | Hostinger + Drive | TB |
| OQ-W2-17 | Staging cho W2 | Có | TB |
| OQ-W2-18 | Ngân sách AI hằng tháng | Người yêu cầu cung cấp | Cao (P4, P6) |

### C3. Việc kiểm chứng kỹ thuật (PoC) bắt buộc trước khi chốt giải pháp

| ID | PoC | Mục đích | Kết quả thất bại thì |
|---|---|---|---|
| PoC-1 | ChatKit hosted | Tách lịch sử/usage theo giáo viên, đính kèm, theme, tool dữ liệu | Báo cáo, người yêu cầu quyết định (không tự chuyển) |
| PoC-2 | Streaming SSE qua PHP trên Hostinger | Chữ đầu ≤ 3 s | Đề xuất polling, chờ duyệt |
| PoC-3 | OpenAI Realtime + chi phí/phút + chất lượng chấm phát âm | Độ trễ ≤ 1,5 s, chi phí trong ngân sách | Báo cáo phương án (mini model / giới hạn phút) |
| PoC-4 | Poll realtime 3 s W1 trên gói Hostinger hiện tại | Không vượt entry process | Đề xuất tăng chu kỳ poll, chờ duyệt |

### C4. Xung đột đã ghi nhận (không tự xử lý)

Chi tiết ở báo cáo 00, mục C-01..C-08. Tóm tắt: (1) memory nội bộ cũ ghi các quyết định khác (vd hiển thị điểm AI cho học viên ngay) — yêu cầu mới thắng theo D-W1-03; (2) giáo viên được miễn kiểm tra bảo mật trong code hiện tại — thay đổi theo D-W1-05; (3) REST `mia-items` lộ đáp án — lỗi bảo mật cần sửa (SEC-02); (4) "Design Intelligence" nêu trong yêu cầu không tìm thấy trong các repo đã đọc — dùng repo `design` làm nguồn, ghi nhận thiếu motion token và mascot.
