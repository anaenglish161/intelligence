---
name: deep-loop
description: Vòng nghiên cứu → phản biện → làm → kiểm → chấm cho việc lớn, khó hoàn tác hoặc chưa rõ hướng của dự án Mia (kiến trúc, đổi cách chấm điểm, thiết kế lại màn hình, chiến lược, đánh giá phương án, sửa dữ liệu hàng loạt). Dùng khi chủ dự án nói "phản biện", "nghiên cứu kỹ", "đánh giá phương án", "vòng lặp", "làm tới khi đạt". Không dùng cho sửa bug, nạp đề, báo cáo đánh giá học viên, đối chiếu điểm YouPass (đã có workflow riêng).
---

# deep-loop — vòng tư duy cho việc lớn của Mia

Lý do có skill này và những gì đã bỏ khỏi bản gốc: `decisions/0016-deep-loop.md`.

## 0. Quy tắc dự án thắng skill này
- **Chưa được phép thì không code.** Yêu cầu "đánh giá", "phản biện" không phải là phép sửa code: khi đó sản phẩm của vòng là
  **bản đề xuất** (kèm phép thử nhỏ không chạm production), chấm bản đề xuất rồi dừng xin phép.
- **Đọc trước, hỏi sau**: chỉ hỏi câu làm đổi hướng, theo từng nhóm, kèm đề xuất. Tự tra được thì không hỏi.
- **Đã được phép thì tự chạy hết các vòng**, chỉ dừng khi sắp: đẩy lên `main` của `wordpress`/`site` (= production, không có staging)
  mà phép ban đầu chưa gồm deploy; ghi hoặc xoá dữ liệu production; đổi điểm học viên đã thấy; tốn tiền hoặc lượt YouPass;
  gửi ra ngoài; trái một quyết định D-xx.
- Các vòng làm trên nhánh, **deploy một lần ở cuối**.

## 1. Chọn mức (nói lý do trong một câu)
| Mức | Khi nào | Ví dụ | Cách làm |
|---|---|---|---|
| Vừa | Nhiều người dùng thấy, sửa lại được | tính năng mới, đổi luồng làm bài | tối đa 2 vòng, 1–2 người chấm mới mỗi vòng |
| Sâu | Khó hoàn tác hoặc chạm điểm, quyền, dữ liệu học viên | đổi cách chấm AI, đổi mô hình dữ liệu | tối đa 3 vòng, 2–3 người chấm; báo trước chi phí và chờ đồng ý |

Dễ hoàn tác và chỉ một chỗ thì không cần skill này: làm thẳng, tự soát theo mục 3. Số vòng do chủ dự án ghi thì theo số đó.

## 2. Một vòng
1. **Đọc cái đang chạy** (code, dữ liệu thật, log), không chỉ đọc memory. Viết lại bài toán: ai vướng gì, gốc hay triệu chứng.
2. Chốt 4–6 tiêu chí có dấu hiệu quan sát được **trước khi làm**.
3. Mở 2–3 hướng khác nhau thật, luôn có "không làm" và "cách đơn giản hơn"; mỗi hướng nêu lý do mạnh nhất để không chọn.
4. **Giả định nào sai thì sụp cả hướng? Thử nó trước**, bằng phép thử rẻ nhất có thể chứng minh mình sai. Mỗi lần thử chỉ đổi một biến.
5. Làm, kiểm (mục 3), chấm (mục 4), ghi (mục 5). Gặp lỗi thì tìm mọi chỗ cùng gốc.
6. Mở vòng sau chỉ khi còn lỗi nặng, còn lỗi vừa đáng sửa, hoặc có phát hiện làm đổi quyết định. Hai vòng liền không bớt lỗi
   (hoặc số đo không nhích) thì ngừng vá, xét lại bài toán.

Gắn nhãn điều quan trọng: **[XÁC MINH]** · **[SUY LUẬN]** · **[CHƯA RÕ]**.

## 3. Kiểm theo những lỗi đã từng lọt ở Mia
| Kiểm | Vì đã từng |
|---|---|
| Bằng **tài khoản học viên**, không chỉ admin | `guard.js` chỉ nạp cho học viên; admin thử không thấy lỗi bôi đen (memory/13) |
| Danh sách **trống**, dữ liệu ngắn, 390px | footer nằm giữa trang (memory/11) |
| **Cả hai site** và mọi trang, ngăn kéo của console | trang không có trong bản duyệt thì lỗi lọt lên production (memory/11) |
| **Log và nhánh dự phòng**, không chỉ kết quả | model phát âm 404 từ 06/12, điểm phát âm thành điểm đoán, có log nhưng tới đợt đo 19/12 mới biết (memory/16) |
| **Dữ liệu thật** trước khi sửa code lọc/hiển thị | bug lọc hoá ra là nhãn nguồn sai (memory/17) |
| Smoke test **trước và sau**, và biết nguyên nhân của FAIL có sẵn | từng coi FAIL sẵn có là do môi trường (memory/12); 35 trong 51 FAIL là lỗi 500 thật (ADR 0014) |

Phép kiểm mới viết thì cài thử một lỗi cố ý xem nó có bắt được không.
Luôn ghi đã kiểm gì và **chưa kiểm được gì**. Phiên cloud không có WordPress local (`_local`), micro, thanh cuộn thật:
dựng trang từ code thật như memory/11; việc mức Vừa/Sâu mà chưa thử được bằng tài khoản học viên thì **dừng trước deploy và báo**.

## 4. Chấm
- Người chấm là agent mới, không biết điểm cũ, danh sách sửa hay kết luận của bạn. Đưa sản phẩm, tiêu chí và một việc thật để làm.
- Mỗi nhận xét: ở đâu, thấy gì, ảnh hưởng gì, mức nặng/vừa/nhẹ. Xác minh từng lỗi trước khi sửa.
- **Điểm cảm nhận** (giao diện, văn bản): dừng theo lỗi, không theo điểm: hết lỗi nặng, lỗi vừa đã sửa hoặc ghi lại lý do.
  Điểm chỉ để xem xu hướng, vì dao động ±0,25 giữa các agent dù trang không đổi (memory/15).
- **Số đo khách quan** (độ lệch band, tốc độ, tỉ lệ lỗi): chốt ngưỡng đạt với chủ dự án trước, giữ riêng một phần dữ liệu để kiểm cuối.
- Góp ý của chủ dự án và giáo viên thắng điểm của agent.

## 5. Ghi và báo cáo
- Dùng sổ đã có, không lập sổ mới: D-xx, `decisions/` (cả hướng đã bỏ và vì sao), `memory/`. Giả định và điều chưa kiểm vào `memory/02-open-questions.md`.
- **Đổi quyết định thì sửa cả chỗ cũ**: grep tên công cụ, model, khái niệm bị thay trong `intelligence/`; sửa hoặc đánh dấu "đã thay bởi D-xx".
- Báo cáo mỗi vòng ≤ 15 dòng: kết quả so với trước · điều từng tin mà sai · lỗi còn lại và chưa kiểm · việc cần quyết, kèm đề xuất.
- Kết thúc: chọn bản tốt nhất trong **mọi** vòng, không mặc định bản cuối; nói độ chắc chắn và khi nào nên xét lại.
