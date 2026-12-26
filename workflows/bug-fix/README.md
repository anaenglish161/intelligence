# Workflow: xử lý bug report (bug-fix)

Bug report đến từ tab **"Báo lỗi"** trên mọi trang của derival.online (học viên, giáo viên, admin; kèm ảnh/video).
Admin xem tại Console → **Bug reports**. Mỗi report có trạng thái (chỉ admin thấy):

| Trạng thái | Nghĩa |
|---|---|
| `open` | Chưa xử lý (mặc định khi gửi) |
| `done` | Đã sửa **và đã deploy** — ghi phiên bản (`resolved_in`) và tóm tắt cách sửa (`resolution`) |
| `needinfo` | Mô tả không đủ để sửa — cần hỏi lại người báo |
| `wontfix` | Chủ dự án quyết định không sửa (ghi lý do) |

## Khi nào chạy
Khi chủ dự án yêu cầu trong một phiên Claude ("xử lý bug report", "rà soát bug"...). Không tự chạy định kỳ.

## Các bước
1. **Lấy danh sách**: `python workflows/bug-fix/bugs.py list` (mặc định các bug `open`).
   Xem ảnh: `python workflows/bug-fix/bugs.py files <id>` (lưu vào `bugfiles/<id>/` — không commit thư mục này).
2. **Hỏi chủ dự án mọi điểm chưa rõ trước khi sửa** (quy tắc dự án: không giả định, không bịa; chỉ làm khi rõ phạm vi).
   Bug mô tả mơ hồ → tra code và dữ liệu thật trước (chỉ đọc); còn thiếu điều chỉ người báo biết thì đề xuất `needinfo`; yêu cầu đụng tới chính sách (quyền học viên, chấm điểm...) → hỏi.
3. Theo bước 1–6 luồng **Vá lỗi** của `.claude/skills/work-loop/SKILL.md`: gom các report cùng gốc, sửa ở gốc, grep mọi chỗ cùng gốc.
   Sửa code ở repo liên quan, kiểm tra local (`_local`, launch `w1local`), `php -l`.
4. **Hỏi chủ dự án** (D-58), được đồng ý thì deploy (push `main` của `wordpress` = production) và kiểm tra `/wp-json/mia-core/v1/status` có đúng version/sha.
5. **Đánh dấu** — chỉ sau khi bước 4 xong:
   ```
   python workflows/bug-fix/bugs.py mark done 3,6,7 --version "0.19.0 abc1234" --note "Console hiển thị MIA Collect"
   python workflows/bug-fix/bugs.py mark needinfo 8 --note "Mô tả chỉ có 'tự động nộp bài'"
   python workflows/bug-fix/bugs.py mark wontfix 12 --note "Lý do…"
   ```
   `--version` bắt buộc với `done` (phiên bản mia-core + 7 ký tự commit).
6. Báo lại chủ dự án: bảng bug → trạng thái → cách sửa → **gốc** → **lọt ở bước nào** (work-loop bước 7, mục 3).

## API (mia-core, quyền `manage_options`; khóa Data API xác thực được)
- `GET  /wp-json/mia-core/v1/admin/bugs?status=open&page=1` → `rows[]` (có `status`, `resolved_in`, `resolution`), `count{}`
- `POST /wp-json/mia-core/v1/admin/bugs/status` `{ids:[..], status, version, note, by}`
- `GET  /wp-json/mia-core/v1/admin/bugs/{id}/file/{n}` → tệp đính kèm
- Mỗi lần đổi trạng thái ghi vào nhật ký (`wp_mia_data_log`, source `bugs`).
