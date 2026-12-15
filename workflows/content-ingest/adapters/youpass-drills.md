# Adapter: YouPass Dictation + Shadowing (drills)

**Giấy phép:** chủ dự án xác nhận bao gồm cả hai app (2026-12-15, D-50). Kiến trúc: ADR 0013.

| | Dictation | Shadowing |
|---|---|---|
| Nguồn | `dictation.youpass.vn` (API `/api/lesson?id=`, cần đăng nhập YouPass) | `shadowing.youpass.vn` (`window.Content` + `/audio/manifest.json`) |
| Khối lượng (2026-12-15) | 160 bài, Cambridge IELTS 16–20, Part 1–4, mỗi Part chia nửa a/b | 47 câu hỏi Part 1, ~156 câu mẫu, giọng `amy` (nữ) và `ben` (nam) |
| Thành bài | 1 bài = 1 `mia_item`, kỹ năng `dictation`, `source` = `ypdict:<id>` | 1 câu hỏi = 1 `mia_item`, kỹ năng `shadowing`, `source` = `ypshadow:<id>` |
| Audio | file mp3 của cả Part (~10 MB), link có chữ ký hết hạn sau vài giờ | file wav từng câu (~100 KB) |

## Chạy (một yêu cầu trên Claude có connector Mia + trình duyệt đã đăng nhập YouPass)
1. MCP `mia_raw_ticket` → vé (2 giờ, chỉ ghi được vào `youpass-drills/`). Không dán vé vào repo hay chat công khai.
2. **Giới hạn YouPass: 30 bài Dictation mỗi giờ cho mỗi tài khoản** (HTTP 429 `quota`, `retryAfterSec` 3600). Không vượt: gom từng đợt ≤ 30 bài,
   cách nhau 1 giờ (160 bài ≈ 6 đợt); `collect.js` tự dừng khi gặp 429 và trả danh sách `left`. Trong giờ đó tài khoản YouPass cũng không mở được bài Dictation mới.
   Mở `dictation.youpass.vn` trong trình duyệt đã đăng nhập, chạy nội dung `youpass-drills/collect.js`, rồi:
   `MiaCollect.setup('https://derival.online', '<vé>')` → `await MiaCollect.dictation()` (≈2 bài/giây; hoặc truyền danh sách id).
3. Mở `shadowing.youpass.vn`, chạy lại `collect.js`, `setup(...)`, rồi `await MiaCollect.shadowing()`.
4. Ngay sau đó (link audio Dictation hết hạn): MCP `mia_import_drills` với `limit` 10–20, gọi lại tới khi `remaining` = 0.
   Có `publish: true` **chỉ khi** chủ dự án nói xuất bản. Không có MCP: `python youpass-drills/drills.py import [--publish]`.
5. Kiểm tra: `/dictation/`, `/shadowing/` trên site; console → Đề thi → tab Dictation/Shadowing.

Chạy lại bất kỳ lúc nào: bài không đổi được bỏ qua, audio đã có không tải lại.

## Chuyển đổi (phía server, `Mia\Core\Drills_Import`)
- Dictation: mỗi `segment` → câu `{key: s<n>, text, from, to, speaker?, parts?, names?, accept?, hint?, decode?, vi, words}`;
  `extra` giữ `checkpoints` (khoá = chỉ số câu, hỏi sau câu đó), `deep`, `recall`, `real`, `skills`, `speakers`, sách/test/part/nửa.
  `menu_order` = part·10000 + sách·100 + test·10 + (a=1, b=2) → thứ tự lộ trình.
- Shadowing: mỗi câu `{key, text, vi, focus, band, rung, slot, audio: {amy|ben: {url, media, dur, words}}}`; `extra` giữ chủ đề và câu hỏi (EN/VI).
