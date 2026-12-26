# ADR 0016 — Vòng tư duy cho việc lớn: skill `deep-loop`

- Trạng thái: **Đề xuất**, chờ chủ dự án duyệt (2026-12-26)
- Liên quan: ADR 0014 (vòng chấm mù), ADR 0015, `memory/15-ui-polish-loop-lessons.md`

## Bối cảnh
Chủ dự án có prompt "Vòng lặp tư duy: nghiên cứu, phản biện, làm, kiểm, chấm" dùng cho mọi lĩnh vực, và muốn đưa vào `intelligence`.
Đối chiếu prompt với lịch sử dự án:
- **Đã có vòng lặp thật để so (D-54):** 6,59 → 7,59 → 7,69 → 7,92 → 7,97. Vòng đầu tăng 1,00; mỗi vòng sau tăng 0,05–0,23, nằm trong
  dao động ±0,25 giữa các agent. Khu vực cao nhất từng đạt 8,31. Điều kiện dừng "mọi tiêu chí từ 9, lấy người chấm thấp nhất, tới 10 vòng"
  của prompt gốc vì thế gần như không bao giờ đạt.
- **Lỗi lọt lên production** chủ yếu do kiểm sai chỗ (sai loại tài khoản, thiếu trạng thái trống, bỏ qua log), không do thiếu ý tưởng.
- **Sổ cũ không được sửa khi quyết định đổi:** `workflows/reports/README.md` vẫn gọi `mia_list_classes`, công cụ đã bị gỡ (D-56); lộ trình
  vẫn để mở việc thay `gpt-4.1` dù D-55 đã làm. Thêm sổ mới như prompt gốc sẽ làm nặng thêm vấn đề này.

## Phương án
| Phương án | Kết luận |
|---|---|
| Không làm | Bỏ: quy trình D-54 nằm rải trong nhiều file memory, phiên mới khó tìm |
| Chép nguyên prompt vào `CLAUDE.md` | Bỏ: mọi phiên đều phải đọc, kể cả sửa một nút; mâu thuẫn "không code khi chưa được phép" |
| Chép nguyên prompt thành skill | Bỏ: giữ các mâu thuẫn (tự sang vòng kế, sổ riêng, dừng ở 9/10) và không có gì riêng của Mia |
| **Chắt lọc: vài câu trong `CLAUDE.md` + skill `deep-loop`** | **Chọn** |
| Chỉ viết script kiểm tự động | Chưa làm, không loại trừ: chặn lỗi chắc hơn văn bản, nên là bước tiếp theo |

## Quyết định
1. `CLAUDE.md` thêm mục "Cách nghĩ" cho mọi việc; skill `deep-loop` chỉ mở cho việc lớn.
2. **Giữ từ bản gốc:** tìm bằng chứng mình sai, ba loại phát biểu, nhiều hướng kể cả "không làm", thử giả định sụp đổ trước, người chấm mới
   và không biết kết luận, kiểm cả phép kiểm, chọn bản tốt nhất của mọi vòng.
3. **Đổi:** trần 2–3 vòng thay cho 10; điểm cảm nhận chỉ để xem xu hướng, dừng theo lỗi; quy tắc xin phép và deploy của dự án đứng trên vòng lặp;
   ghi vào sổ đã có thay cho sổ mới.
4. **Thêm:** bảng kiểm từ những lỗi đã từng lọt ở Mia.
5. **Bỏ:** mức Nhẹ, "tối đa 5 nhánh song song", phần cho lĩnh vực ngoài dự án. Việc ngoài Mia thì dùng thẳng prompt gốc.

## Thử nghiệm (2026-12-26)
- **Vòng 1:** một agent xử lý 6 yêu cầu thật, chọn đúng workflow hoặc skill cho cả 6; một agent phản biện chấm thấp nhất 6,5 (mâu thuẫn) và tìm ra lỗi nặng:
  câu "memory lệch code thì tin code" có thể khiến AI sửa quyết định đã chốt cho khớp bug. Đã sửa.
- **Vòng 2, có đối chứng:** 6 tình huống, một agent dùng tài liệu cũ, một agent dùng tài liệu mới. **Agent dùng tài liệu cũ cũng xử lý đúng gần hết.**
  Khác biệt thấy được của bản mới: báo chi phí và chờ đồng ý trước việc mức Sâu; kiểm log của bước phát âm; grep và sửa tài liệu cũ khi đổi model.
  Vì thế đã cắt tiếp phần chung chung, giữ phần riêng của Mia.
- **Giới hạn:** mỗi bên một lần chạy, chỉ hỏi "sẽ làm gì" chứ chưa làm thật; hai agent có thể thấy chung một phần ngữ cảnh phiên.
  Bản cắt cuối chưa có agent mới xem lại.

## Hệ quả
- Phiên thường chỉ đọc thêm vài dòng; phiên lớn đọc thêm một file.
- Skill là văn bản nên không cưỡng chế được. Lỗi nào lọt lần nữa dù đã có trong bảng kiểm thì viết thành script.
- **Xét lại** sau 3 lần dùng, hoặc khi vòng lặp chạy mà không đổi quyết định nào: rút gọn hoặc bỏ.
