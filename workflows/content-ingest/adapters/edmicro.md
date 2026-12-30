# Adapter: Edmicro (nguồn đề thứ hai)

**Giấy phép:** chủ dự án chốt "giấy phép gồm đăng lại" (2026-12, D-62). Chủ dự án yêu cầu nạp và xuất bản toàn bộ, gồm cả đề Cambridge (2026-12-30).
**Quy tắc hiển thị:** học viên chỉ thấy đề `edmicro:` khi được giao (D-62). Plugin chặn sẵn từ mia-core 0.22.0; `push.py` từ chối site cũ hơn.

Dữ liệu nằm trong thư mục `_edmicro/` cạnh các repo, **không bao giờ commit**. Kế hoạch: `_edmicro/PLAN-LEN-WEB.md`.

## Chạy
```
python adapters/edmicro/convert.py  <_edmicro> --wave 1          # tạo envelope trong _edmicro/export/wave-1
python adapters/edmicro/selfcheck.py <_edmicro>                  # so đáp án với đề trùng đã có trên Mia
python adapters/edmicro/push.py <_edmicro>/export/wave-1 --from <_edmicro>          # chỉ kiểm, không gửi
python adapters/edmicro/push.py <_edmicro>/export/wave-1 --from <_edmicro> --send   # gửi file rồi gửi đề, luôn là Nháp
python adapters/edmicro/push.py <thư mục> --from <_edmicro> --part 2/4 --send            # luồng 2 trong 4 luồng chạy song song
```
- `_report.csv`: phần bị từ chối và lý do. `_check.csv`: đáp án khác với chính lời giải của nguồn; người xem quyết định, máy không tự sửa. Đáp án đã xem và thấy nguồn sai: ghi vào `edmicro/answers.json`, `convert.py` tự áp dụng.
- `push.py` chạy lại được: URL file đã nhận lưu ở `_edmicro/export/_media-<host>.json`, server nhận ra file trùng bằng SHA-1. Đề đã gửi ghi ở `_done-<host>.txt` và được bỏ qua; muốn gửi lại đề nào thì xoá dòng của đề đó.
- Site tự lấy file từ địa chỉ gốc của Edmicro. Tải từ máy lên qua CDN Hostinger chỉ khoảng 50 KB/s, nên chỉ ảnh nhúng (35 MB) mới gửi từ máy, theo từng mẩu.
- CDN nén lại hoặc thu nhỏ ảnh khi trả về: chỉ so dung lượng với audio, không so với ảnh.

## Cách đọc câu hỏi
Dựa vào **cấu trúc HTML**, không dựa vào số `template` (template 0 dùng cho nhiều dạng). Bảng ánh xạ ở đầu `convert.py`.
Ô đánh dấu và câu có lựa chọn nằm ngoài HTML: đáp án lấy từ `options[].isAnswer`, vì `answerSystem` rỗng hoặc sai ở các dạng đó.

## Số liệu (2026-12-30)
| | |
|---|---|
| Đợt 1, Cambridge 21 | 29/29 phần, đủ 40 câu Listening và 40 câu Reading mỗi test, 17 file, 187 MB |
| Toàn bộ | 3.950 phần → 5.387 đề, 48 phần bị từ chối |
| Đáp án nghi ngờ | Đã xem 41 câu: 1 câu nguồn sai, đã sửa (`answers.json`); 1 câu bài đọc đỡ được cả hai cách, giữ theo nguồn (`66e92fe57b0926c15e58c24b-r2` câu 22: đáp án TRUE, lời giải NOT GIVEN); còn lại đáp án đúng |
| Trên production | 5.387 đề đã xuất bản, 1.235 file, 3,39 GB |
| Tự đối chiếu với Mia | 30.801/31.067 = 99,14%. Riêng TRUE/FALSE/NOT GIVEN 97,81%, dưới mốc 98% |

Đề Speaking tách mỗi câu hỏi một đề và bỏ câu Mia đã có. Kỹ năng gốc `language` → `grammar`; `other` → `writing`.
