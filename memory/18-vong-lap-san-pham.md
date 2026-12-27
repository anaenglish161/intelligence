# 18 — Vòng lặp nâng sản phẩm: sổ theo dõi (mở 2026-12-26)

Trạng thái: vòng 1 đã có artifact và điểm (cả hành trình 6,5); vòng 2 đang chấm. **Từ vòng 3: nâng cấp trên code hiện tại, giữ console** (chủ dự án, 2026-12-26).
Nguồn: mia-core 0.19.0 chạy thử trên WordPress local (8 đề, 27 bài làm thật đã bỏ tên) và số liệu production chỉ đọc.

## Bài toán (giả thuyết)
Học viên làm bài được giao, rồi cần **hiểu mình sai gì để lần sau hơn**; giáo viên cần xem và tin bài sửa đó nhanh.
Phần nộp bài đang chạy (109/149 bài giao đã nộp). Chỗ vướng là **sau khi nộp**.

## 1. Đã chốt (chưa có lời duyệt mới trong vòng lặp này)
- Còn hiệu lực: bảng D-xx / D-W1-xx, ADR 0011–0014. Đáng chú ý: D-W1-03 (kết quả thấy ngay rồi ẩn), D-W1-13 (vé xem tới hết khung giờ).

- 2026-12-26, chủ dự án: phạm vi gồm trang bài sửa, cả hành trình học viên và phía giáo viên; học viên **xem lại bài trong giờ học**, giáo viên tắt được từng bài (thay D-W1-03); giữ nguyên phong cách đất sét, bố cục tự do; gu: thoáng, tập trung + vui, nhiều động lực; hiện đáp án ngay, có chế độ Tự sửa; từ vựng so mẫu trước, AI khi cần; động lực = tiến bộ theo lỗi + chúc mừng, **không** chuỗi ngày, **không** xếp hạng; artifact dùng bài thật đã bỏ tên; code trên nhánh, chưa deploy; tối đa 5 vòng.
- 2026-12-26, chủ dự án (nguyên văn): "Tôi muốn giữ dashboard quản trị và nâng cấp của phiên bản hiện tại, thay vì làm mới hoàn toàn".

## 2. Bộ luật
- Không thay console `/teacher/`: chỉ thêm vào trang sẵn có, không bỏ chức năng nào.
- Số lỗi ghi trên nút lọc = số chỗ tô trong bài = số thẻ sửa.
- Bài viết và phần sửa nhìn thấy cùng lúc trên laptop và máy tính bảng ngang.
- Màu, khoảng cách chỉ lấy từ token `--mia-*`. Không để lộ dấu vết YouPass.

## 3. Giả định
| Điều đang tin | Kiểm chưa | Sai thì hỏng gì |
|---|---|---|
| Sản phẩm cần nâng là derival.online, không phải miaenglish.online | Chưa, đầu vào để trống | Cả hướng đi |
| Trang bài sửa là chỗ đáng làm nhất | Suy luận: 9/14 báo lỗi đang mở nằm ở đó | Thứ tự ưu tiên |
| Học viên muốn xem lại bài sửa sau buổi học | Suy luận (góp ý #1 ngày 19/12 xin nút "Xem kết quả") | Việc số 1 |
| Vẻ ngoài là điểm yếu chính | **Bác bỏ**: báo lỗi nói về bài sửa và thao tác, không về vẻ ngoài | — |

## 4. Quyết định
| Chọn | Bỏ | Vì sao | Xét lại khi |
|---|---|---|---|
| Đo trên bản local | Thử trên production | Không đụng dữ liệu học viên | Cần thử micro / AI thật |
| Chấm mốc tạm bởi 1 người | 4 người chấm ngay | Chưa chắc đúng sản phẩm | Chủ dự án xác nhận → chấm lại đủ 4 vai |

## 5. Tồn đọng
| Mức | Việc | Bằng chứng |
|---|---|---|
| Nặng | Học viên không xem lại được bài đã nộp sau khi vé hết hạn (theo D-W1-03) | 108/109 bài giao đã nộp hiện không xem được; không bài nào đang được giáo viên mở quyền |
| Nặng | Ô giải thích lỗi Speaking nền trong suốt, chữ đè chữ (#29) | `--mx-surface` rỗng vì ô gắn vào `body`, ngoài khung bài thi |
| Vừa | Lỗi được đếm nhưng không tô trong bài (#19, #22, #25) | Writing 21/389 lỗi, dính 14/27 bài; Speaking 25/87, 5/9 bài. Do hai lỗi trùng đoạn thì `placeMarks` bỏ cái sau |
| Vừa | Phần sửa Writing nằm dưới bài viết (#17, #23) | Một cột ở 1440, 1180, 820, 390; chỉ hai cột ở 1920 (`@container 680px`) |
| Vừa | Speaking xếp dọc, chưa song song (#17, #18, #28) | Ảnh báo lỗi + bản local |
| Vừa | Link kết quả hết hạn ra 404 trang trắng, không giải thích | Bản local |
| Vừa | Chấm bài chỉ có Writing/Speaking, thiếu Listening/Reading (#24) | Bản local |
| Vừa | Kho đề console: chưa có hình, chưa có danh sách ai đã làm (#20, #21) | Báo lỗi, chưa tái hiện |
| Vừa | Speaking Part 1 chưa gom theo chủ đề (#27) | Báo lỗi, chưa tái hiện |
| Ý tưởng | Từ vựng: viết câu IELTS theo cụm 10 từ thay flashcard (#26); nâng cấp có gợi ý phát triển ý (#30) | Báo lỗi |
| Nhẹ | Ảnh đề Writing Task 1 còn chữ chìm YouPass | Ảnh đề 4446 |
| Hỏi lại | "tự động nộp bài" (#8) | Đang needinfo |

## Điểm mốc TẠM (một người chấm, đã biết lỗi: kém độc lập)
| Khu vực | Điểm | Lý do chính |
|---|---|---|
| Đăng nhập | 8,0 | Rõ, gọn |
| Bài của tôi | 7,5 | Rõ việc cần làm; bài đã xong không có đường xem lại |
| Làm bài | 7,5 | Mới xem màn hình đầu, chưa làm trọn đề |
| Bài sửa Writing | 6,0 | Mất tô lỗi, không song song |
| Bài sửa Speaking | 5,0 | Ô giải thích không đọc được |
| Chấm bài (giáo viên) | 6,5 | Thiếu hai kỹ năng |
| **Cả hành trình** | **6,0** | Đứt ở đoạn học từ lỗi sai |

## Chưa kiểm
Kéo thanh giữa (#23); làm trọn một đề tới lúc nộp; ghi âm và chấm AI thật; bàn phím và trình đọc màn hình; xoay máy giữa chừng; link phụ huynh; miaenglish.online sau đăng nhập.

## Chờ chủ dự án quyết
1. Sản phẩm và trọng tâm. Đề xuất: derival.online, vòng 1 chỉ làm trang bài sửa và xem lại kết quả.
2. Có đổi D-W1-03 không. Đề xuất: học viên xem lại bài của mình trong khung giờ học, giáo viên tắt được từng bài.
3. "Giống YouPass" đến đâu. Đề xuất: theo cách sắp xếp của YouPass, giữ giao diện Mia.
4. Khi nào đưa lên site. Đề xuất: làm trên nhánh, gửi artifact, chủ dự án duyệt rồi mới lên `main`.

## Phát hiện trên site thật (2026-12-26)
- **54 đề (410 câu) không có ô trả lời**: mã chỗ trống khác mã câu hỏi (`q6–q10` / `q26–q30`). Quét đủ 1.436 đề Reading/Listening. 6 lượt làm đề 3984 (#55, 58, 59, 92, 94, 99) mất 5 câu. Đã sửa ở nhánh `wordpress` (objective.js), chưa deploy; điểm 6 lượt chưa chấm lại.
- Phát âm: 50 lỗi AI báo, đối chiếu từ điển CMU còn 7. Cần lọc ở `class-ai-grader.php`.
- Bài học: quét Data API song song 5 luồng bị tường lửa Hostinger chặn (403) 2 lượt → chạy tuần tự, nghỉ 3 giây.

## Vòng 3 và 4 (2026-12-26)
Artifact (riêng tư): vòng 3 `PshKYwFCm4BknBdXvJDPTY`, vòng 4 `SWAgm1CgFEnJPtFnebcYYs`. Từ vòng 3 artifact chạy **code thật** của site (dashboard giữ nguyên, D-63).

**Điểm vòng 3** (thấp nhất trong 4 người chấm mới): Bài của tôi 6,5 · Làm bài 7,0 · Writing 7,0 · Speaking 7,5 · Từ vựng 6,8 · Tổng quan 5,5 · Chấm bài 6,0 · Giao bài 7,0 · Báo cáo 6,5 · Quản trị 6,5 · Hành trình 6,5. 

**Điểm vòng 4** (cùng cách, chấm TRƯỚC đợt sửa thêm): Bài của tôi 8,0 · Làm bài 7,2 · Writing 7,4 · Speaking 7,7 · Từ vựng 6,8 · Tổng quan 7,4 · Chấm bài 7,4 · Giao bài 7,4 · Báo cáo 7,6 · Quản trị 6,9 · Hành trình 7,5. Máy chấm lúc đầu thiếu tệp `.mo` (không nằm trong git, deploy tự biên dịch) nên một phiếu ghi lỗi chữ tiếng Anh: lỗi của máy thử, không phải của sản phẩm.

**Vòng 4: chỉ giao diện** (chủ dự án chọn): đất sét có chọn lọc, chuyển động ít mà có ý, Nunito tiết chế, thanh bên navy tinh chỉnh, cảnh báo gom theo học viên, thanh bôi chữ nhỏ và sáng (D-65). Câu "làm kèm" không được trả lời → viết câu từ vựng, gợi ý phát triển ý, gom Speaking theo chủ đề để vòng 5.

| Bug | Gốc | Lọt ở bước | Trạng thái |
|---|---|---|---|
| Writing/Speaking trống ở báo cáo và hồ sơ | `Reports::SCORED` chỉ nhận bài "đã duyệt", trong khi D-56 bỏ duyệt | 4 (không grep chỗ cùng gốc khi bỏ duyệt) | sửa trên nhánh |
| #31 xoá bài giao nhầm | thiếu chức năng | – | sửa trên nhánh, bài đã nộp không xoá được |
| #32 "Làm lại" báo không được giao | trang làm lại vẫn gửi sự kiện trực tiếp như bài giao | 5 (không thử nút Làm lại quá vài giây) | sửa trên nhánh |
| #33 thanh đen khi bôi chữ | thiết kế | 6 | sửa trên nhánh |
| #34 không tô đoạn trong lời thoại | đề nghe không có mốc giây, đáp án chỉ là chữ cái; trang vẫn hứa "đoạn được tô" | 5 | nói thật trên nhánh; chưa tô được, cần dữ liệu mốc |
| "Đã lưu" rồi mất đáp án | nhãn lấy từ sự kiện trực tiếp, không phải bản nháp | 3 | sửa trên nhánh |
| P1 múi giờ, P2 lọc ngày, P3 đếm từ (memory/19) | cấu hình UTC | 5 | sửa trên nhánh; đổi múi giờ + lùi hạn chạy một lần lúc deploy |

**Từng tin mà sai:** (1) "so bằng số phần tử thì dashboard không mất gì" là đủ: bốn người chấm vẫn thấy số liệu sai có từ trước; so phần tử không thay cho đối chiếu số giữa các trang. (2) Hạn lệch 7 giờ giữa thẻ và thông báo ở vòng 3: một phần do trình duyệt của người chấm chạy giờ UTC; đề chấm nay đặt giờ Việt Nam.

**Kiểm vòng 4:** 19/19 hành vi (chạy trên bản cũ thì hỏng, tức là phép kiểm bắt được lỗi); so 25 màn mỗi vai với bản cũ, không mất chức năng; ai-smoke 48/48, review-smoke 16/16; security và admin smoke hỏng đúng các mục đã hỏng từ trước do môi trường; lint token sạch; không tràn ngang ở 1440/820/390 trên các màn đã chụp. **Chưa kiểm:** điện thoại thật, Safari, trình đọc màn hình, ghi âm thật, đổi múi giờ trên dữ liệu production.

**Tồn đọng thêm:** nhật ký hoạt động còn mã kỹ thuật; ảnh biểu đồ của một số đề còn chữ chìm của nguồn; phiếu tạo học viên báo thành công khi tên quá dài; Cài đặt còn câu "giáo viên có thể sửa điểm"; tiêu đề CSV tiếng Anh.

### Vòng 4, đợt sửa thêm sau khi chấm
- Sửa trên nhánh: nút Bài đọc/Câu hỏi khuất sau thanh đầu; sang phần mới giữ vị trí cuộn cũ; bài sửa vỡ cột ở 200% và khi xoay ngang; cỡ chữ L cắt chữ; tìm kiếm phải gõ đúng dấu; Ctrl K lộ tên nguồn đề (BRD-01); thứ tự tên; cảnh báo AL-06 không vơi; bộ lọc Chờ chấm gồm cả bài đã chấm; tab Trực tiếp giữ bài đã nộp; nhật ký bằng mã.
- **Từng tin mà sai:** hai phép kiểm "không bị cắt" và "nút có chữ" đạt giả vì đo khung ngoài và `isVisible` (chữ bị cắt còn 1px vẫn tính là thấy). Nay đo mép chữ và bề rộng thật; luôn mở ảnh ra xem sau khi số đo báo đạt.
- Kiểm: 38/38 hành vi, ai-smoke 48/48, review-smoke 16/16, 25 màn mỗi vai không mất chức năng, lint token sạch.
- **Chờ chủ dự án quyết:** (1) band cho bài Reading/Listening ngắn dưới 26 câu: học viên thấy "—", giáo viên lại thấy band và số này vào trung bình lớp; (2) quyền "Xuất dữ liệu" đang tắt với giáo viên nhưng nút Tải CSV ở Báo cáo vẫn chạy.
- Một đề Writing ghi tối thiểu 151 từ (252 chỗ khác ghi 150): sửa dữ liệu lúc deploy, cần xin phép.

## Vòng 5 (2026-12-26)
Artifact `4Ck3oZDmgSZ6JuqiJtx6ZU`. Điểm (thấp nhất của 4 người, chấm TRƯỚC đợt sửa cuối):
Bài của tôi 8,3; Làm bài 7,6; Writing 8,3; Speaking 7,8; Từ vựng 7,9; Tổng quan 7,9; Chấm bài 8,0; Giao bài 7,3; Báo cáo 7,8; Quản trị 7,2; hành trình 8,0. Không phiếu nào có lỗi nặng. **Chưa đạt mốc 9.**
- **Góp ý chủ dự án về vòng 4: "mất chất claymorphism rất nhiều".** Đúng: 53 chỗ bị đổi sang bóng phẳng, cùng viền sáng, góc bo 30 và ô biểu tượng nổi. Đã trả lại hết (D-65 sửa). **Tin mà sai:** "đất sét có chọn lọc" nghĩa là làm phẳng phần còn lại; thật ra là phân bậc độ sâu. Bài học: đổi chất liệu nền thì đặt ảnh trước/sau cạnh nhau cho chủ dự án xem sớm; người chấm cho 8,0+ về "chất liệu" ở vòng 4 mà vẫn không bắt được việc này, vì họ không biết bản cũ.
- Từ vựng (D-64): `class-vocab-practice.php`, bảng `mia_vocab` thêm cột `practice` (DB_VERSION 5). Từ lấy từ `new_vocabs` trong bài sửa của chính học viên. AI: một lượt gọi tạo câu cho cả nhóm từ còn thiếu câu, và chỉ gọi khi câu khác mẫu; tối đa 60 lượt mỗi giờ mỗi em. **Chưa chạy với AI thật.**
- #27 gom Speaking theo `extra.topic` (dữ liệu có sẵn). #30 gợi ý phát triển ý: thêm trường `ideas` vào lượt gọi nâng cấp Writing, không thêm lượt gọi.
- Chấm bài nhúng trang bài sửa (`?embed=1`).
- Kiểm: 38 hành vi cũ, 13 từ vựng, 10 chấm bài và chủ đề đều đạt; ai-smoke 48/48; review-smoke 16/16.
- Vẫn chờ chủ dự án: band bài dưới 26 câu (nay ghi ≈), nút Tải CSV khi quyền xuất dữ liệu tắt.
- **Đợt sửa sau phiếu chấm vòng 5 (chưa chấm lại):** đổi Bài đọc / Câu hỏi nhớ chỗ; chạm ô trống mở danh sách đáp án; bằng chứng nằm trên khung giải thích, có nút câu kế; phóng to hình đề; hỏi lại trước khi rút ngắn giờ học; hộp giao đề ghi ai đã làm, ai đang có bài; dấu "chưa mở xem" và phím J/K ở Chấm bài; Báo cáo gọi là band trung bình, ghi n/4 kỹ năng; AL-05 tính theo số phần của đề (10 phút mỗi section, 20 phút mỗi passage); ô tích đất sét; cài đặt hỏi khi chưa lưu; câu chép sau khi xem mẫu không tính là tự viết đúng.
- Kiểm: r4act 19, r4b 19, voc 14, r5 10, r5f 13 đều đạt; ai-smoke, review-smoke đạt; so 25 màn dashboard với bản cũ cho cả admin và giáo viên.
- **Tin mà sai:** cảnh báo "làm qua loa" bắt oan vì đề lẻ mang giờ của cả đề (3600 giây cho 711 đề Listening một section, 7200 giây cho 194 đề Reading một passage trên production).
- Còn lại: giờ làm của đề lẻ trên production; tên dạng câu lấy theo nguồn YouPass có thể sai (điền tóm tắt ghi là điền ghi chú); chữ kỹ thuật trong Cài đặt; chưa thử điện thoại thật, Safari, AI thật cho từ vựng.

# Loạt 1.x (2026-12-26 trở đi)
**Mốc 1.0** (bản cuối vòng 5, 4 người chấm mới): Bài của tôi 8,3; Làm bài 8,0; Writing 8,5; Speaking 8,2; Từ vựng 7,5; Tổng quan 8,0; Chấm bài 7,6; Giao bài 7,9; Báo cáo 7,9; Quản trị 7,8; hành trình 8,0. Không lỗi nặng.

## Vòng 1.1
- Chủ dự án chọn: đất sét mức C, thanh đáy, học viên đổi mạnh / dashboard vừa, "biết hôm nay làm gì", gu Apple + Duolingo, lên site khi xong cả loạt (D-65, D-66, D-67).
- Cách hỏi có ích: dựng ba mức chất liệu trên trang thật rồi gửi ảnh cạnh nhau. Vòng 4 hỏi bằng chữ và bị hiểu lệch.
- Lỗi gốc đáng nhớ: PHP trả `{}` thành `[]`; JS gắn khoá tên lên mảng thì `JSON.stringify` làm rơi, nên tô sáng mất khi tải lại. Gặp `x || {}` với dữ liệu từ PHP thì kiểm `Array.isArray`.
- Công cụ: `base/all.sh` (chuỗi, lint, commit, gộp, mọi bài kiểm song song), `snap/make.sh` (chụp, đóng gói, kiểm artifact), bài kiểm `base/r11.js`.
- Kế hoạch: 1.2 phía giáo viên (lời nhắn, câu hỏi của học viên, trình chiếu, Theo dõi, Vào học trên điện thoại, cỡ chữ); 1.3 Listening và bài sửa; 1.4 quản trị, xuất Excel (giờ lệch 7 tiếng, mã HTML trong tên đề, cột band trống); 1.5 gọt.
- Artifact 1.1: `JSodPt2fKPKRkjnytKixKf`. Điểm thấp nhất: Bài của tôi 8,1; Làm bài 7,8; Writing 8,1; Speaking 8,0; Từ vựng 7,4; Tổng quan 7,6; Chấm bài 8,0; Giao bài 7,8; Báo cáo 7,8; Quản trị 7,5; hành trình 7,9. **Không tăng so với mốc 1.0.**
- **Tin mà sai:** trang "Hôm nay" chọn bài gần hạn nhất mỗi lần mở, nên xong một bài thì bài khác lên thay và số việc không bao giờ giảm. Bài kiểm của tôi chỉ đếm số khối khớp số việc, không thử "làm xong một việc rồi quay lại". Mục tiêu trong ngày phải cố định, chỉ được ngắn đi.

## Vòng 1.2 (2026-12-27)
Artifact `BzfVq3fCDsuGEu5j8CjGrp`. Lời nhắn hai chiều (`teacher_note`, thông báo + thẻ đầu trang), trình chiếu tự vừa màn, cỡ chữ toàn site (`mia-text`, chữ gốc theo rem), một hàng tab bài sửa trên điện thoại, giải thích Listening có chữ và câu trong bài nghe, xuất Excel theo giờ Việt Nam + band của Mia AI, nút chọn nhiều theo trạng thái, Back đóng ngăn kéo, ngày sinh sai bị từ chối.
- Công cụ: `base/all2.sh` chạy 9 bộ kiểm trên 4 máy riêng (8115–8117, 8095) từ bản đang sửa, không đụng máy người chấm.
- Đề chấm từ 1.2 (`DE7.md`) thêm vào mục "đã biết": giờ đề lẻ, band ước lượng, số từ tối thiểu, vì chủ dự án đã chốt giữ (D-67). Khi so điểm nhớ điều này.
- Điểm 1.2 (thấp nhất của 4 người): Bài của tôi 8,4; Làm bài 7,7; Writing 8,2; Speaking 8,0; Từ vựng 7,9; Tổng quan 7,9; Chấm bài 8,0; Giao bài 7,9; Báo cáo 8,2; Quản trị 7,7; hành trình 8,0.

## Vòng 1.3 (2026-12-27)
- **Phép thử lừa người:** `locator.click()` / `tap()` của Playwright tự cuộn trang trước khi bấm nút dính (sticky), nên trông như trang trôi 390px mỗi lần đổi tab. Người chấm báo là lỗi; chạm theo toạ độ thì vị trí giữ nguyên. Đo chuyện cuộn phải dùng `touchscreen.tap(x, y)`. Ghi vào đề chấm `DE8.md`.
- **Lỗi do mình gây ra:** lớp `has-tabbar` gắn bằng PHP lên mọi trang làm trang bài sửa thừa 92px trắng ở đáy. Khoảng chừa cho một thành phần phải gắn với chính thành phần đó (`body:has(> .tabbar)`).
- Phiên âm từ mới trong bản nâng cấp lấy từ `data/cmudict.txt`, cùng nguồn với phần bắt lỗi phát âm.
- Xuất tệp: Excel và CSV đổi sang tiêu đề tiếng Việt (`Export::for_people`); JSON và đồng bộ Google Sheets giữ tên cột cũ.
- Bài kiểm mới `base/r15.js` (18 mục), đã thử làm hỏng một chỗ và nó bắt được.

- Điểm 1.3 (thấp nhất của 4 người): Bài của tôi 8,3; Làm bài 7,9; Writing 8,2; Speaking 7,8; Từ vựng 7,8; Tổng quan 7,8; Chấm bài 7,9; Giao bài 7,3; Báo cáo 8,2; Quản trị 7,7; hành trình 8,1. Không lỗi nặng.

## Vòng 1.4 (2026-12-27)
- **Nói quá ở 1.3:** đã ghi "mỗi từ một phiên âm" nhưng mới đúng cho từ đơn; cụm từ ("quite an introverted person") vẫn lệch. Kiểm một ví dụ dễ không đủ để nói "mọi từ". Đã sửa, có phép thử trên đúng bài đó.
- **Hai sửa chữa của 1.3 tự gây lỗi:** thông báo trên điện thoại bị đẩy ra ngoài mép trái (đổi `left` mà quên `transform`); chỉ hiện một thông báo một lúc làm mất danh sách dòng thêm học viên bị lỗi. Danh sách lỗi phải nằm trong hộp thoại, không nằm trong thông báo tự tắt.
- Thao tác nguy hiểm luôn nêu tên người và tên đề. Nhật ký phải đọc tên **trước** khi xoá.
- Thanh chọn nhiều nổi cố định, không chèn vào bảng: chèn vào làm cú bấm thứ hai trượt.
- Mục tiêu trong ngày lưu ở `mia-goal` (localStorage), chỉ tính một lần mỗi ngày.
- Bài kiểm mới: `base/r16.js` (18), `base/r17.js` (14). Các bộ dùng chung một học viên phải chạy trên máy thử riêng.
- Điểm 1.4 (thấp nhất của 4 người): Bài của tôi 7,9; Làm bài 7,8; Writing 8,2; Speaking 8,0; Từ vựng 8,4; Tổng quan 7,9; Chấm bài 7,7; Giao bài 7,9; Báo cáo 8,1; Quản trị 7,9; hành trình 8,1. Không lỗi nặng.

## Vòng 1.5 (2026-12-27)
- **Phép tính sai của 1.4:** mục tiêu ngày cố định nhưng chỉ nhích khi nộp đúng bài được chọn; nộp bài khác thì đứng yên. Giờ bài nào được giao cũng tính. Phép thử cũ không bắt được vì chỉ nhìn trạng thái đầu, chưa nộp bài thật.
- Vào đề có hộp "Bạn sẵn sàng chưa?"; mọi bài kiểm mở đề phải bấm `.mia-x-modal .mia-x-btn--cta`.
- `table_selection` là bảng chọn A–G, không phải "Hoàn thành bảng"; đổi nhãn thành "Chọn đáp án trong bảng".
- Thẻ "Dạng câu còn yếu" trống trên máy thử là do bài nạp mẫu thiếu `attempt_answers`; production có 151/153 bài đủ (đã truy vấn).
- Giữ xưng "em" trong nhận xét của AI theo `06-plan-ai-grading-security.md`, dù người chấm nêu lệch với "bạn" trên giao diện.
- Bài kiểm mới: `base/r18.js` (14), `base/r19.js` (10).
- Điểm 1.5 (thấp nhất của 4 người): Bài của tôi 8,4; Làm bài 7,9; Writing 8,3; Speaking 8,2; Từ vựng 7,9; Tổng quan 7,5; Chấm bài 8,2; Giao bài 8,0; Báo cáo 8,1; Quản trị 7,8; hành trình 8,1. Không lỗi nặng.

## Kết loạt 1.x (2026-12-27)
| Vòng | TB điểm thấp nhất | TB cả 4 phiếu | Lỗi vừa |
|---|---|---|---|
| 1.1 | 7,82 | 8,03 | 29 |
| 1.2 | 7,99 | 8,19 | 22 |
| 1.3 | 7,91 | 8,11 | 24 |
| 1.4 | 7,99 | 8,25 | 17 |
| 1.5 | 8,04 | 8,21 | 14 |

- **Chọn 1.5 kèm bản vá.** Trung bình thấp nhất cao nhất loạt, ít lỗi vừa nhất, và giữ mọi sửa chữa của các vòng trước. Riêng TB cả 4 phiếu thì 1.4 nhỉnh hơn 0,04, nằm trong mức dao động giữa các nhóm người chấm.
- Bản vá sau khi chấm **chưa được chấm lại** (chỉ qua bài kiểm tự động). Điểm thấp nhất 7,5 của 1.5 do câu chú thích "L Nghe, R Đọc…" dài ra làm trang Học viên trôi ngang trên điện thoại: đổi chữ cũng phải đo lại bề rộng.
- Không phần nào đạt 9. Điểm đi ngang từ 1.2: mỗi vòng sửa hết lỗi cũ thì người chấm mới tìm ra lỗi nhỏ khác. Muốn lên tiếp nên thử với học viên thật thay vì thêm vòng chấm bằng AI.
- Chờ duyệt deploy: nhánh `claude/practical-fermi-7vvsjy` của `wordpress` (và `design`).

## Vòng 1.6 (2026-12-27, bản cuối trước khi lên site)
- **Góp ý chủ dự án: khung chọn kỹ năng nhảy khi đổi tab.** Hai nguyên nhân: thanh cuộn của trang hiện/ẩn (lệch 5–10px) và thanh cuộn riêng của cột trái (hẹp 10px). 24 người chấm trước không ai nêu, vì trình duyệt thử giấu thanh cuộn (`--hide-scrollbars` là mặc định của Playwright). Từ nay đo bằng `ignoreDefaultArgs: ['--hide-scrollbars']`; bài kiểm `base/rail.js`, `base/still.js`.
- Quy tắc: `html { scrollbar-gutter: stable }`; hộp thoại có tab neo mép trên; trên điện thoại bộ lọc nằm dưới ô tìm, không đẩy ô tìm.
- Hạn nộp gõ dạng `dd/mm/yyyy hh:mm` kể cả trình duyệt tiếng Anh; hạn vô nghĩa (32/13) bị từ chối thay vì tự lăn sang tháng khác.
- Đếm request để khoá tài khoản bỏ qua `me/`, `notifications`, `vocab` (dữ liệu của chính em, không có đề).
- Điểm 1.6 (thấp nhất của 4 người, chấm TRƯỚC khi vá lần cuối): Bài của tôi 8,2; Làm bài 7,9; Writing 8,4; Speaking 8,2; Từ vựng 8,1; Tổng quan 7,9; Chấm bài 7,6; Giao bài 7,9; Báo cáo 8,2; Quản trị 8,0; hành trình 8,1. Không lỗi nặng; cả 4 người xác nhận khung chính đứng yên.
- **Giờ Việt Nam ở mọi máy:** trước đó hạn hiện theo múi giờ của máy nhưng lưu theo giờ Việt Nam, nên máy để giờ Mỹ chỉ mở "Đổi hạn" rồi xác nhận là lệch hạn thật. JS dùng `M.vn()` / `M.fromVn()` (UTC+7 cố định). Bài kiểm `base/r24.js` chạy với `America/Los_Angeles`.
- Bảng có cột cố định: `M.table( { still: true } )` + `width`. Khung chỉ giữ chiều cao khi đang cuộn, không để khoảng trống.
- mia-core lên 0.20.0.

## Lên site thật (2026-12-27, 11:08 giờ Việt Nam)
- Chủ dự án duyệt 1.6. Deploy `wordpress` main `d5684ce`, mia-core 0.20.0, Actions 52054737273 thành công.
- Sao lưu trước khi lên: backup `20261227-040719-eb6057` (đủ 40 bảng, giữ 7 ngày trên site).
- Múi giờ: so từng dòng trước/sau 175 bài giao: 157 lùi 7 giờ, 18 giữ nguyên, 0 sai; `is_late` không đổi.
- Đề 4441: tối thiểu 151 → 150 từ (2 chỗ). Điểm 6 lượt đề 3984 giữ nguyên.
- Kiểm sau deploy: trang đăng nhập (máy tính, điện thoại) không lỗi; API dashboard trả đủ; 5 tệp JS/CSS khớp repo. **Chưa kiểm** bằng tài khoản học viên thật trên site.
- Báo lỗi #17–#19, #21–#34 đánh dấu xong; #20 để mở.
- Quay về bản cũ: `git revert` về `dbb8d07`; KHÔNG đổi lại múi giờ nếu chỉ lùi code (hạn đã đúng giờ Việt Nam).

## Loạt 2.x (từ 2026-12-27): hết vẻ "AI làm"

**Nguồn:** video "17 Design Polish Tips to Give Claude" (đã xem hình, chép lời), các danh sách dấu hiệu AI slop (supercharge.design, yage.ai, Kosta Canatselis).
**Bài toán viết lại:** điểm 1.x đi ngang quanh 8 vì vá từng lỗi. Đo 72 màn cho thấy Mia đạt phần lớn 17 mẹo; vẻ lắp ghép đến từ **quá nhiều kiểu cùng lúc** (37 kiểu chữ, khung chứa nổi hơn cả nút) và chữ thừa.
**Bằng chứng ngược:** danh sách cấm chỉ đẩy sang mặc định kế tiếp và chỉ sửa triệu chứng; khuôn quen (vị trí menu, bảng, form) có lợi cho người dùng. Nên: giữ khuôn quen, chỉ bỏ thứ không có lý do, dồn sức cho dấu ấn thật (gạch đỏ → tô xanh trong bài sửa).
**Đã chốt:** D-69 đến D-72.

**Bộ luật thêm:**
- Chữ: 14 16 18 20 28 40 56 px, đậm 400/600/700. Không dưới 14 ngoài chỗ rất chật trên điện thoại.
- Bóng: bấm được thì nổi (`--mia-shadow-clay*`), chỉ chứa nội dung thì `--mia-card-shadow` (clay-panel).
- Không câu mô tả nhắc lại tab hay tiêu đề ngay cạnh. Chỗ trống dùng một dòng chữ, không biểu tượng ngôi sao, không emoji.
- Chữ trong bảng thẳng mép với tiêu đề khung; dải nền tràn ra hai bên.
- Ảnh hay câu dùng ở nơi công khai: tự đặt, không trích bài học viên.

### Vòng 2.1 (artifact https://claude.ai/artifact/6ERX4F66XekoDCAvR792yr)
Điểm thấp nhất của 4 người. Mốc 2.0 (bản 1.6): 8,3 8,4 8,2 8,2 8,3 8,1 7,6 8,0 8,2 8,0, hành trình 8,2. Vòng 2.1: 8,2 7,6 8,2 8,2 7,8 7,8 7,9 7,7 8,3 7,2, hành trình 8,1. **Không lên.**
- Được: khuôn danh sách chung, xưng "em", bài sửa trên máy tính bảng, nhắc câu hỏi chờ trả lời.
- Tự gây: nút Báo lỗi có chữ đè ô câu 21; chữ "tài khoản này" dài hơn "bạn" làm vỡ cột email; gộp cỡ chữ làm mất luật `data-size="l"`.
- **Bài học:** (1) thêm chữ vào nút đặt `position: fixed` thì phải đo phần tử nằm trên cùng ở mọi kỹ năng, không chỉ kỹ năng đang xem; (2) đổi một chuỗi dịch thì tìm mọi chỗ dùng và mở ảnh 390; (3) gỡ một thuộc tính trạng thái thì grep CSS dựa vào nó.
- Lỗi có sẵn trên site thật: lọc ngày 31/13 làm máy chủ trả 500 (`DateTimeImmutable` ném lỗi). Sửa bằng `Practice::is_day()`.
- Máy thử: đổi symlink mã xong phải khởi động lại `php -S` (opcache giữ đường dẫn cũ, tệp tĩnh thành 302, làm khoá tài khoản vì vượt hạn mức).

### Vòng 2.2: việc đã quyết khi làm
- Bài Reading/Listening làm dưới 1/5 thời gian thật và đúng dưới 40% thì **không tính vào trung bình**, vẫn hiện trong danh sách với nhãn "Làm qua loa" (`Reports::rushed()`). Đã chốt: D-73.
- Giáo viên mở Reading/Listening ngay trong dashboard (khung nhúng, giữ thanh số câu).
- Che trang khi rời cửa sổ chỉ áp ở trang có đề.

### Vòng 2.2 (artifact https://claude.ai/artifact/HcFeKb4qC1sh5U1Pui4oqS)
Điểm thấp nhất của 4 người: 8,0 7,8 8,3 8,0 7,6 8,1 8,0 7,9 8,2 7,7, hành trình 8,0. Không lỗi nặng, chưa vượt 1.6.

### Vòng 2.3
Điểm thấp nhất của 4 người, chấm TRƯỚC khi sửa lỗi: 8,2 8,2 8,2 8,2 8,2 7,9 8,2 **6,3** 8,3 8,0, hành trình 7,4.
- Lỗi nặng tự gây: `tests.js` dùng `fq` ngoài phạm vi, nên kết quả lọc rỗng làm thẻ đề cũ nằm nguyên và vẫn giao được; tải lại thì hỏng trang. 3/4 người chấm gặp. Đã sửa.
- Vòng sửa tự gây thêm một lỗi (`const esc` che hàm `esc`), bộ kiểm bắt được trước khi ra ngoài.
- Được: một cách đếm việc trong ngày; Theo dõi "Theo đề"; ô điền khi xem lại chảy như câu văn; phím Tab ở trong hộp thoại; nút Aa trên dashboard; ngày sinh sai bị từ chối; ghi chú nháp không mất.
- **Bài học:** (1) `node --check` không bắt tên biến sai: luôn chạy eslint `no-undef` trước khi giao chấm; (2) mỗi bộ lọc phải có phép kiểm cho **kết quả rỗng** và cho tải lại ngay ở trạng thái đó; (3) phép kiểm in ra giá trị rỗng thì chưa tính là đạt; (4) điểm tuyệt đối trôi theo từng lượt người chấm, muốn chọn bản thì cho **so mù hai bản cạnh nhau**.

### So mù 1.6 với 2.3 đã sửa (chọn bản cuối loạt 2.x)
Hai người chấm mới, không biết bản nào mới, thứ tự đảo nhau: học viên (điện thoại, máy tính bảng) và giáo viên (máy tính). **Cả hai chọn 2.3 ở cả 10/10 khu vực.** Hơn rõ: làm bài và kết quả, Tổng quan, Chấm bài, Giao bài; các phần khác hơn ít. Chủ dự án duyệt deploy 2.3.
- Người so mù còn tìm ra: ô lọc ngày đòi dấu "/" mà bàn phím số không có; ô tìm đè bộ lọc ở 1180; "Bài kế" từ Listening/Reading văng khỏi dashboard. Đã sửa, có phép kiểm (r31, r32).
- **Bài học:** cùng một bản, điểm tuyệt đối nói "không hơn", so cạnh nhau nói "hơn rõ". Từ nay mỗi vòng có thêm một lượt so mù với bản đang chạy.
- Artifact 2.3: https://claude.ai/artifact/FJmUgzQL5brevbqGt1G9AA

### Deploy 2.3 (2026-12-28, 0 giờ 20 giờ Việt Nam)
- `wordpress` main `447c59b`, mia-core 0.21.0, Actions 52143683743 thành công. Không đổi cơ sở dữ liệu.
- Trước deploy: chạy các truy vấn mới (chỉ đọc) trên MySQL thật, vì máy thử dùng SQLite.
- Sau deploy: 14 tệp JS/CSS khớp repo; trang đăng nhập máy tính/điện thoại không lỗi; 7 API dashboard trả đủ (179 bài, 197 bài giao, 556 đề Reading, 30 Dictation); 0 tài khoản bị khoá. **Chưa kiểm** bằng tài khoản học viên thật.
- Quay về 1.6: `git revert` các commit sau `d5684ce`.
- **Còn lại:** Listening chưa có lời giải tiếng Việt; soạn đề vẫn là WordPress; bài bỏ trống quá nửa thì trang kết quả không hiện band nhưng danh sách vẫn hiện; báo lỗi #20.
