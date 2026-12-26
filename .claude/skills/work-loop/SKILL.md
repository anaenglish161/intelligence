---
name: work-loop
description: Luồng tư duy và các bước làm việc của dự án Mia cho ba loại việc - vá lỗi, phát triển tính năng, nâng cấp hệ thống/thiết kế/cách chấm - gồm hiểu, nghi, chọn, làm, kiểm, soát, học. Dùng khi sửa bug, làm hoặc đổi tính năng, tái cấu trúc, đánh giá phương án, "phản biện", "nghiên cứu kỹ", "làm tới khi đạt", hoặc "nhìn lại" các đợt đã qua. Không dùng cho nạp đề, chấm bài, báo cáo học viên (có workflow riêng).
---

# work-loop — hiểu, nghi, chọn, làm, kiểm, soát, học

Mặc định kết luận đầu tiên có thể sai: tìm chỗ sai trước khi học viên gặp nó. Vì sao có skill này: `decisions/0016-work-loop.md`.

## 0. Quy tắc dự án đứng trên vòng lặp
- **Chưa được phép thì không code.** "Đánh giá", "phản biện" không phải phép sửa code: làm tới bước Chọn, giao bản đề xuất, xin phép.
- **Đọc trước, hỏi sau**: chỉ hỏi câu làm đổi hướng, kèm đề xuất. Tự tra được thì không hỏi. Điểm còn mơ hồ về **ý muốn** của người dùng thì vẫn hỏi, không tự đoán.
- **Được phép rồi thì tự chạy hết các bước**, chỉ dừng khi sắp: **deploy** (đẩy `main` của `wordpress`/`site`, luôn hỏi, D-58);
  ghi/xoá dữ liệu production; đổi điểm học viên đã thấy; tốn tiền hoặc lượt YouPass; gửi ra ngoài; trái một quyết định D-xx.
  Được đồng ý deploy một đợt bug thì `bugs.py mark done` cho đợt đó không cần xin lại; `wontfix` do chủ dự án quyết.
- Phiên cloud không có sẵn WordPress local (`_local`): tự dựng (WordPress + plugin SQLite, PHP có sẵn), có thể thiếu repo `site`. Khi xin deploy,
  nói rõ phần nào **chưa thử bằng tài khoản học viên**.
- **Trước khi bắt đầu, xem các nhánh `claude/*` chưa gộp và phiên khác đang chạy**, để không làm trùng hoặc ghi đè nhau.

## 1. Bảy bước, ba luồng
| Bước | Vá lỗi | Phát triển tính năng | Nâng cấp hệ thống |
|---|---|---|---|
| **1. Hiểu** | Tái hiện, đúng loại tài khoản người báo. Chưa tái hiện được vẫn làm bước 2 và tra dữ liệu thật (chỉ đọc); `needinfo` chỉ khi thiếu điều người báo mới biết | Ai vướng gì? Yêu cầu là gốc hay triệu chứng? Đã có D-xx nào chưa? | Đo hiện trạng làm mốc trước khi đổi |
| **2. Nghi** | Ít nhất hai nguyên nhân khả dĩ: code, **dữ liệu**, cấu hình, bản cũ/cache. Thử để loại trừ | Giả định nào sai thì sụp cả tính năng? Thử nó trước, bằng cách rẻ nhất | Lý do mạnh nhất để không nâng cấp? Cải thiện do đâu: mỗi lần thử đổi một biến |
| **3. Chọn** | Sửa ở gốc, không ở chỗ hiện ra | 2–3 hướng thật, có "không làm" và "đơn giản hơn"; viết trước dấu hiệu đạt | Như bên trái, thêm đường lui và cách chuyển dữ liệu cũ |
| **4. Làm** | **Grep mọi chỗ cùng gốc**, cả hai site, sửa cùng đợt; thiếu repo thì ghi phiếu và báo | Phần rủi ro nhất trước, bản nhỏ nhất dùng được | Trên nhánh, từng bước chạy được, deploy một lần ở cuối |
| **5. Kiểm** | Cách tái hiện ở bước 1 nay phải qua; thêm dòng liên quan ở mục 2 | Từng dấu hiệu đạt ở bước 3; thêm dòng liên quan ở mục 2 | So với mốc ở bước 1; thêm dòng liên quan ở mục 2 |
| **6. Soát** | Tự đọc lại diff như người lạ. Đổi cách **tính điểm, cấp quyền, ghi dữ liệu** → một agent mới | Một agent mới, dùng thử theo vai học viên hoặc giáo viên | Hai agent mới, một chuyên tìm lý do ngược lại |
| **7. Học** | Mục 3, bắt buộc | Mục 3 | Mục 3, và ADR |

Công sức theo rủi ro: lỗi nhỏ thì mỗi bước một câu, làm liền. Dễ hoàn tác thì đi nhanh; khó hoàn tác, hoặc đổi cách tính điểm, cấp quyền, ghi dữ liệu học viên thì đi đủ.

**Lặp lại** từ bước có vấn đề, không phải từ đầu, khi còn lỗi nặng hoặc có phát hiện đổi quyết định. **Dừng** khi hết lỗi nặng và lỗi vừa đã
sửa hoặc ghi lại. Hai lượt không khá hơn thì ngừng vá, nghi lại bước 1; giữ bản tốt nhất, không mặc định bản cuối. Việc có số đo thì chốt ngưỡng với chủ dự án trước.

**Người soát** không tham gia làm, không biết kết luận của bạn; nhận sản phẩm và một việc thật để làm. Mỗi nhận xét: ở đâu, thấy gì, ảnh hưởng gì.
Xác minh trước khi sửa. Góp ý của chủ dự án và giáo viên thắng nhận xét của agent.

## 2. Bảng kiểm sống (lỗi đã từng lọt)
| # | Kiểm | Vì đã từng | Tự động? |
|---|---|---|---|
| 1 | Bằng **tài khoản học viên**, không chỉ admin | `guard.js` chỉ nạp cho học viên (memory/13) | chưa |
| 2 | Giao diện: danh sách **trống** và 390px | footer nằm giữa trang; dải tab tràn ngang (memory/11) | chưa |
| 3 | Giao diện dùng chung: **cả hai site**, mọi trang và ngăn kéo console | sửa một site sót site kia; trang console thiếu trong bản duyệt lọt lên production (memory/11) | chưa |
| 4 | **Log và nhánh dự phòng**, không chỉ kết quả | model phát âm 404 từ 06/12, sửa ở đợt đo 19/12 (memory/16) | chưa |
| 5 | **Dữ liệu thật** trước khi sửa code lọc/hiển thị | bug #5, #9 do dữ liệu nhập sai, #12 do hiểu sai gói nguồn (memory/17) | chưa |
| 6 | Smoke test **trước và sau**, biết nguyên nhân FAIL có sẵn | 35 trong 51 FAIL là lỗi 500 thật (ADR 0014) | một phần |
| 7 | **Mọi chỗ cùng gốc** đã sửa | bug #3, #6, #7, #16 cùng là chữ/link YouPass còn sót (memory/17) | chưa: BRD-01 đòi quét trang, chưa có script |
| 8 | **Cấu hình site** khi việc dính ngày giờ, hạn nộp, model | site chạy UTC, hạn nộp lệch 7 tiếng từ 08/12 không ai thấy (memory/19) | chưa |

Báo cáo ghi rõ đã kiểm gì và **chưa kiểm được gì**.

## 3. Học: để hệ thống tốt dần theo thời gian
**Cuối mỗi việc** (với bug: sau khi deploy), trả lời ba câu trong file `memory/NN-*.md` của đợt; câu nào không có gì đáng ghi thì bỏ:
1. Điều gì tôi từng tin mà sai?
2. Lỗi lọt ở bước nào (1–6)? Phép kiểm nào đáng lẽ bắt được?
3. Quyết định này thay điều gì cũ? Grep trong `intelligence/` rồi sửa hoặc đánh dấu "đã thay bởi D-xx".

Bảng bug của đợt **luôn** có hai cột **Gốc** và **Lọt ở bước**; không có chúng thì lần nhìn lại sau không đếm được lỗi lặp.

**Bậc thang cho một loại lỗi:** lần đầu ghi vào memory → lặp lại hoặc gây hại rõ thì thêm dòng vào bảng mục 2 → vẫn lặp thì viết thành kiểm tự động trong `wordpress/tools/`
và ghi tên script vào cột "Tự động?". Lỗi làm **sai điểm, lộ quyền, mất dữ liệu** thì viết script ngay.

**Nhìn lại** khi chủ dự án yêu cầu, hoặc đề xuất sau mỗi đợt bug report. Đọc các đợt từ lần trước và báo ≤ 15 dòng:
- loại lỗi nào lặp lại, bước nào để lọt nhiều nhất;
- dòng nào trong bảng cần lên script, dòng nào không còn bắt được gì thì bỏ;
- một việc nâng cấp đáng làm nhất, kèm bằng chứng.
Thước đo là **số bug cùng gốc lặp lại giữa hai đợt**, không phải điểm agent chấm.
