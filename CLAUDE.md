# CLAUDE.md — intelligence (bộ não dự án derival.online)

Repo này là nguồn sự thật cho AI khi làm việc với các repo của `anaenglish161`.
Đọc theo thứ tự trước khi làm bất kỳ việc gì:

1. `memory/00-project-context.md`: vai trò các repo, quy tắc làm việc
2. `memory/03-requirements.md`: yêu cầu đã chốt
3. `memory/04-roadmap.md`: lộ trình, việc tiếp theo
4. `conventions/`: quy ước code, git, đặt tên
5. `decisions/`: các quyết định kiến trúc (ADR)
6. `memory/02-open-questions.md`: những gì chưa chốt, đừng tự đoán
7. `requirements/`: phiếu yêu cầu đầy đủ W1 (`REQUIREMENT_01`) và W2 (`REQUIREMENT_02`), bảng quyết định D-xx / D-W2-xx (`01_QUYET_DINH_VA_VAN_DE_MO.md`, ưu tiên hơn phiếu), truy vết (`03_RTM`). Chốt quyết định mới cho W1/W2 thì ghi vào bảng này.

## Quy tắc bắt buộc
- Giao tiếp với chủ dự án bằng **tiếng Việt**.
- Hỏi lần lượt từng nhóm câu hỏi để làm rõ phạm vi; **không code khi chưa được cho phép**.
- Mỗi khi chốt một điều mới: cập nhật `memory/` (và thêm ADR nếu là quyết định kiến trúc).
- Không đưa secrets (SSH key, mật khẩu, token) vào repo, **trừ** khoá Mia Data API ở `secrets/mia.env` (chủ dự án chốt 2026-12-19: khoá mặc định cho mọi việc đọc dữ liệu derival.online).
- Giao diện (cả hai site): chỉ dùng design token `--mia-*` từ repo `design` (ADR 0011, chất liệu claymorphism v2: ADR 0012). Sửa token ở `design/tokens/`, chạy `node tools/build.mjs --sync` và `node tools/lint-consumers.mjs`; không viết màu/khoảng cách cứng.

## Bản đồ repo
| Repo | Nội dung |
|---|---|
| `intelligence` | memory, quy ước, ADR, skills |
| `design` | system design, kiến trúc, design tokens |
| `wordpress` | `wp-content/themes/mia-theme`, `wp-content/plugins/mia-core`, workflow deploy |
| `site` | Website 2 **miaenglish.online** (quản lý học viên + AI giáo viên + Luyện nói): `mia-site-theme`, plugin `mia-site`. Độc lập với derival.online. Xem `memory/08-w2-miaenglish-site.md` |

## Workflows (`workflows/`)
| Thư mục | Dùng khi |
|---|---|
| `content-ingest/` | Nhập đề vào WordPress (tài liệu, Excel/Sheets, dữ liệu cào local) |
| `grading/` | Claude chấm nháp Writing/Speaking qua MCP |
| `reports/` | Viết báo cáo đánh giá học viên |
| `mcp/` | Kết nối Claude Code / cloud / claude.ai với site |
| `cloud-ops/` | Vận hành bằng một yêu cầu trên claude.ai (môi trường cloud, YouPass, xuất bản) |
| `google-sync/` | Đồng bộ Google Sheets + sao lưu Drive (Apps Script) |
| `grading-calibration/` | Đối chiếu điểm chấm Mia với YouPass, ghi đè, bảng bù lệch (**chỉ Claude desktop, khi được yêu cầu**) |
| `bug-fix/` | Xử lý bug report của tab "Báo lỗi": lấy danh sách, hỏi rõ, sửa, deploy rồi **đánh dấu done kèm phiên bản** (`bugs.py`) |

## Skills
- `.claude/skills/content-sync/`: **một yêu cầu → đề lên site** (YouPass, tài liệu, Sheets). Đọc khi được bảo nạp/đồng bộ/xuất bản đề.
- `skills/wordpress-data/`: đọc/sửa dữ liệu trên derival.online (SQL, file, media, options) qua Mia Data API.
  Khi được giao việc với dữ liệu trên site đang chạy, đọc `SKILL.md` trước.
