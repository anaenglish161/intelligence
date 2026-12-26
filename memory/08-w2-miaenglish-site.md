# Website 2: miaenglish.online (repo `site`) — ghi 2026-12-08

Nguồn yêu cầu đầy đủ: `requirements/REQUIREMENT_02_MIA_STUDENT_MANAGEMENT_AI.md` (trong repo này)
và bảng quyết định `01_QUYET_DINH_VA_VAN_DE_MO.md` (mã **D-W2-xx**, bảng "Bổ sung" ưu tiên hơn mọi giá trị khác).
Tóm tắt dưới đây để AI làm việc với repo `site` không cần đọc lại toàn bộ.

## Sản phẩm
- Quản lý học viên Cambridge YLE (6 cấp Pre-Starters → Flyers), lớp, điểm (nhập tay + Excel dọc/ngang), biểu đồ, báo cáo AI;
  **AI workspace** cho giáo viên; **Luyện nói AI** cho học viên (Realtime OpenAI, chấm phát âm OpenAI).
- **Độc lập hoàn toàn** với derival.online: không SSO, không đồng bộ, database riêng.
- Repo `anaenglish161/site` chỉ chứa `wp-content/themes/mia-site-theme` + `wp-content/plugins/mia-site`.
  Push `main` = GitHub Actions deploy (SSH + rsync). Kiểm tra bản đang chạy: `/wp-content/plugins/mia-site/deploy.json`.
- Không staging: `php -l` + kiểm thử local (`D:\2_MIA\w2local`, http://localhost:8082) rồi **hỏi chủ dự án** trước khi push `main` (D-W2-25, D-58).
- Giao diện tiếng Việt; chuỗi viết tiếng Anh + bản dịch `tools/vi.json`, chạy `python tools/i18n.py`.

## Quyết định chính (D-W2)
| Mã | Chốt |
|---|---|
| 06, 13 | ~~Học viên tự đăng ký + giáo viên duyệt~~ → giáo viên tạo tài khoản (D-31, 2026-12-09) |
| 11, 17 | Giáo viên xem tất cả học viên; học viên chỉ xem điểm + biểu đồ của mình |
| 12 | Không giới hạn AI mặc định, chỉ theo dõi chi phí; hạn mức tháng đặt được |
| 14 | Gửi AI chỉ **mã học viên + tên gọi** (ghi bảng `ai_sends`), chèn lại tên sau; AI không được bịa điểm |
| 15, 04, 22 | Luyện nói bật ngay; âm thanh giữ 7 ngày; chép lời/đánh giá giữ tới khi nghỉ + 12 tháng |
| 18 | Admin chỉ xem chat AI của giáo viên khi điều tra (nhập lý do, ghi log) |
| 19 | Bảo mật như W1: IP kép, rate limit, guard màn hình 3 lần → khoá |
| 21 | Ngôn ngữ báo cáo/phản hồi: giáo viên chọn mỗi lần (Việt / Anh / song ngữ) |
| 24 | Backup DB lên Google Drive như W1 |
| **26, 27** | **AI chỉ dùng OpenAI, Codex mặc định** — xem ADR `decisions/0010-w2-ai-codex-openai.md` |

## AI hiện tại (sau D-W2-27, commit `site@807f626`)
| Việc | Chạy bằng |
|---|---|
| Chat AI workspace | **Codex** (`codex:gpt-6-luna`, `codex:gpt-5.6-luna`) mặc định; model **OpenAI API** `gpt-6.2-astra`, `gpt-6.2-sol` (Responses API, tính phí) chỉ khi giáo viên tự chọn |
| Báo cáo, bản nháp nhanh | Codex trước; Codex không có/bận/lỗi → OpenAI API `gpt-6.2-astra` (`mias_report_model`) |
| Tạo / sửa ảnh | OpenAI Images API `gpt-image-2.6-sunburst` (Codex không vẽ được) |
| Luyện nói | OpenAI Realtime; chấm `gpt-6.1-terra` (thay `gpt-5-mini`); chấm phát âm `gpt-4o-audio-preview` (**chưa rõ còn hỗ trợ**) |
- **Không còn Claude và ChatKit** trên W2. Chat Claude cũ đã bị xoá một lần (option `mias_claude_dropped`).
- Codex trên server: Codex CLI 0.174 cài dưới user PHP của Hostinger, `CODEX_HOME` ngoài `public_html` (700),
  cấu hình bằng hằng `MIAS_CODEX_BIN/HOME/PATH/TIMEOUT` trong `wp-config.php` (không commit). Cài đặt → AI → **Kiểm tra Codex** phải đủ 6 ✅.
  Hướng dẫn cài: `site/README.md` (chi tiết SSH chỉ trên máy chủ dự án, không đưa vào repo).
- Phiên đăng nhập Codex được site tự làm mới (`codex login status` theo cron mỗi giờ, trước câu trả lời và khi lỗi rồi thử lại một lần, D-43). Nếu vẫn lỗi: xem PHP error log dòng `mia-site Codex`.
- Model Codex phải là loại gói ChatGPT dùng được (`gpt-6-astra`, `gpt-6.2-astra` **không** chạy trên gói ChatGPT).
- Gói ChatGPT không dùng được cho: Luyện nói realtime, tạo ảnh qua `codex exec`. Hai việc này luôn tốn API.

## Việc còn mở
- Chưa thử với khóa OpenAI thật: chat OpenAI API, tạo/sửa ảnh (định dạng multipart của edit chưa kiểm chứng).
- Sau lần chat Codex đầu tiên trên production, cả site bị **403 từ CDN Hostinger**; purge CDN là hết. Chưa rõ nguyên nhân, cần thử lại.
- `gpt-4o-audio-preview`: kiểm tra còn được OpenAI hỗ trợ không.
