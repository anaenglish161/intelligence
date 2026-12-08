# MA TRẬN TRUY VẾT YÊU CẦU (RTM) & KẾT QUẢ KIỂM TRA GIAI ĐOẠN 6

Ngày lập: 2026-12-08. Truy vết từ yêu cầu gốc (MASTER PROMPT) → quyết định → chức năng → tiêu chí nghiệm thu trong REQ-01 / REQ-02.
Ký hiệu trạng thái: ✅ đã đặc tả đầy đủ · ⚠️ đã đặc tả, còn phụ thuộc câu hỏi mở/PoC · ⛔ ngoài phạm vi có chủ đích (ghi ở Roadmap).

---

## 1. Website 1 — Hệ thống học IELTS (REQ-01)

| RQ | Yêu cầu gốc | Quyết định | Chức năng | Nghiệm thu | Trạng thái |
|---|---|---|---|---|---|
| W1-R01 | Học viên chỉ thấy và làm bài được giao | D-05 | ACC-01, ACC-02, SEC-04 | AC-01 | ✅ |
| W1-R02 | Giáo viên vẫn duyệt toàn bộ kho đề, làm thử | — | ACC-03 | AC-14 | ⚠️ OQ-W1-05 |
| W1-R03 | Khu vực giao bài trong console, giao hàng loạt | D-05, D-06 | ASG-01, ASG-02, ASG-03 | AC-02 | ✅ |
| W1-R04 | Nhiều giáo viên cùng giao trong một lớp | D-06 | ASG-08 | AC-02 | ✅ |
| W1-R05 | Thu hồi = ẩn, giữ dữ liệu; khôi phục | D-07 | ASG-04, ASG-05 | AC-03 | ⚠️ OQ-W1-09 |
| W1-R06 | Hạn tài khoản & hạn bài độc lập; gia hạn | D-08, D-W1-02 | ACC-04, ASG-06 | AC-04 | ✅ |
| W1-R07 | Quá hạn vẫn làm được, đánh dấu trễ (kể cả chưa bắt đầu) | D-09, D-W1-09 | BL-03, ASG-06 | AC-04 | ✅ |
| W1-R08 | Số lần làm / giao lại | D-W1-10 | ASG-07 | AC-02 | ✅ |
| W1-R09 | Lịch sử học viên ẩn mặc định, giáo viên cấp quyền | D-10, D-W1-03 | HIS-01, HIS-02, HIS-03 | AC-05 | ⚠️ OQ-W1-01, -02 |
| W1-R10 | Giáo viên xem lịch sử đầy đủ | D-11, D-W1-04 | HIS-04 | AC-05 | ✅ |
| W1-R11 | Theo dõi realtime đáp án khi học viên chọn | D-12 | RT-01, RT-03 | AC-06 | ⚠️ PoC-4, OQ-W1-12 |
| W1-R12 | Không mất dữ liệu khi mất mạng | — | RT-02 | AC-07 | ✅ |
| W1-R13 | Theo dõi Writing/Speaking | D-12 | RT-04 | AC-06 | ✅ |
| W1-R14 | Dashboard tinh gọn, cảnh báo có căn cứ, AI không bịa | — | DSH-01..03 | AC-13 | ⚠️ OQ-W1-06 |
| W1-R15 | Thông báo trong hệ thống (không SMS/email/Zalo khi chưa duyệt) | — | NTF-01..09 | AC-12 | ✅ |
| W1-R16 | Khoá toàn site khi chưa đăng nhập | D-13 | SEC-01 | AC-08 | ✅ |
| W1-R17 | Không lộ nội dung đề/đáp án/media | — | SEC-02, SEC-03, BRD-02 | AC-08, AC-09 | ✅ |
| W1-R18 | Không CAPTCHA | D-14 | (không chức năng; ràng buộc mục 17) | TC-SEC | ✅ |
| W1-R19 | Giữ ngưỡng vi phạm học viên hiện tại | D-15 | SEC-08 | AC-10 (hồi quy) | ✅ |
| W1-R20 | Bảo mật giáo viên (IP, rate, màn hình 3 lần) | D-W1-05 | SEC-05 | AC-10 | ⚠️ OQ-W1-03, -04, -07 |
| W1-R21 | Khoá = khoá đăng nhập + đăng xuất mọi thiết bị; admin mở | D-16 | SEC-06, SEC-07 | AC-10 | ✅ |
| W1-R22 | 9 kịch bản kiểm thử bảo mật trong yêu cầu | — | SEC-10 | TC-SEC-01..09 | ✅ |
| W1-R23 | Gia cố nền (xmlrpc, header, IP thật sau CDN) | — | SEC-09 | TC-SEC | ✅ |
| W1-R24 | Data API / backup | D-W1-08 | SEC-11 (rủi ro chấp nhận) | — | ✅ |
| W1-R25 | Thương hiệu MIA, loại dấu vết YouPass | D-01, D-W1-06 | BRD-01, BRD-02 | AC-11 | ⚠️ OQ-W1-08 |
| W1-R26 | Giữ tự đăng ký + duyệt | D-W1-07 | ACC (luồng hiện có) | AC-14 | ✅ |
| W1-R27 | UI/UX Apple HIG, Laws of UX, không AI slop, token MIA | — | UI-01, UI-02, mục 15–16 | AC-14, AC-15 | ✅ |
| W1-R28 | Không bỏ qua chức năng hiện có — đánh giá tác động | — | Mục 6 (bảng gap), DB-02/03 migration, cờ `mia_assign_mode` | AC-14 | ✅ |
| W1-R29 | Deploy không ghi đè dữ liệu production | D-27 | Mục 22 | Mục 22 | ✅ |

## 2. Website 2 — Quản lý học viên & AI (REQ-02)

| RQ | Yêu cầu gốc | Quyết định | Chức năng | Nghiệm thu | Trạng thái |
|---|---|---|---|---|---|
| W2-R01 | Nền tảng WordPress riêng, độc lập | D-04, D-W2-05, D-W2-07 | PLT-01..05, mục 22 | AC-01, AC-15 | ⚠️ OQ-W2-10 |
| W2-R02 | Tài khoản học viên (tự đăng ký + duyệt), không phụ huynh | D-22, D-W2-06 | PLT-02 | AC-02 | ⚠️ OQ-W2-04 |
| W2-R03 | Hồ sơ học viên theo tài khoản | D-19 | STU-01 | AC-03 | ✅ |
| W2-R04 | Lớp, giáo viên phụ trách | — | STU-02 | AC-03 | ⚠️ OQ-W2-01 |
| W2-R05 | Điểm Starters/Movers/Flyers | D-W2-08 | SCO-01 | AC-03 | ⚠️ **OQ-W2-03**, OQ-W2-02 |
| W2-R06 | Nhập/sửa điểm thủ công + lịch sử thay đổi | D-20 | SCO-02, SCO-03 | AC-03, AC-04 | ✅ |
| W2-R07 | Nhập Excel: mẫu, kiểm tra cấu trúc/định dạng, xem trước, dòng lỗi, xác nhận, hoàn tác, file sai không ghi | D-20 | SCO-04, SCO-05 | AC-03 | ⚠️ OQ-W2-03 (định dạng ngang) |
| W2-R08 | AI giáo viên: ChatGPT + Claude, trải nghiệm quen thuộc, token MIA | D-17, D-W2-01 | AIW-01, AIW-02, AIW-03 | AC-05, AC-06 | ⚠️ PoC-1, PoC-2 |
| W2-R09 | Lịch sử & usage riêng từng giáo viên | D-17 | AIW-04, AIW-05 | AC-06, AC-07 | ⚠️ PoC-1 |
| W2-R10 | Admin quản lý AI, không lộ khoá, không vi phạm điều khoản | D-W2-01 | AIW-06, mục 18 | AC-08 | ✅ |
| W2-R11 | Dữ liệu học viên chỉ dùng cho giảng dạy, riêng tư | — | AIW-07, BL-10, mục 17 | AC-08 | ⚠️ OQ-W2-06 |
| W2-R12 | Báo cáo AI có căn cứ, tách dữ liệu/nhận định/đề xuất/đã duyệt | D-21 | AIB-01 | AC-09 | ⚠️ OQ-W2-11 |
| W2-R13 | Phân tích điểm, nhận xét, gợi ý luyện tập & phương pháp | D-21 | AIB-02, AIB-03, AIB-04 | AC-09 | ✅ |
| W2-R14 | AI Speaking thời gian thực như Advanced Voice Mode | D-18 | SPK-01 | AC-10 | ⚠️ PoC-3 |
| W2-R15 | Trạng thái giao diện + mascot | D-18 | SPK-02 | AC-10 | ⚠️ mascot chưa có (R-09) |
| W2-R16 | System prompt chuyên biệt, hội thoại tự do định hướng tiếng Anh | D-18 | SPK-03, SPK-04, Phụ lục A, B | AC-11 | ✅ (cần duyệt nội dung) |
| W2-R17 | An toàn trẻ em < 15 tuổi | — | SPK-05 | AC-11 | ⚠️ **OQ-W2-12** |
| W2-R18 | Lưu âm thanh có thời hạn, tự xoá | D-25, D-W2-04 | SPK-06 | AC-13 | ✅ |
| W2-R19 | Giới hạn do giáo viên đặt + theo dõi chi phí | D-23 | SPK-07, AIW-05 | AC-14, AC-07 | ⚠️ OQ-W2-14, -18 |
| W2-R20 | Đánh giá 6 tiêu chí, lỗi phát âm, câu gợi ý; tách lỗi do nhận dạng | D-18, D-W2-03 | SPK-08, Phụ lục C | AC-12 | ⚠️ OQ-W2-15 |
| W2-R21 | Lịch sử Speaking | — | SPK-09 | AC-12 | ✅ |
| W2-R22 | Quy mô < 10 GV, < 30 HV đồng thời | D-24 | NFR-02, mục 21 | Kiểm thử hiệu năng mục 24 | ✅ |
| W2-R23 | Deploy tự động an toàn | D-27 | Mục 22 | AC-15 | ✅ |
| W2-R24 | Giao bài trên W2 | D-26 | Mục 27 | — | ⛔ |

## 3. Yêu cầu chung (cả hai phiếu)

| RQ | Yêu cầu | Đáp ứng |
|---|---|---|
| G-01 | Cấu trúc 28 mục bắt buộc | REQ-01 và REQ-02 đều đủ mục 1–28 |
| G-02 | Mỗi chức năng có ID, mô tả, mục đích, đối tượng, đầu vào, xử lý, đầu ra, ngoại lệ, nghiệm thu | Có cho chức năng chính; chức năng nhỏ (vd PLT-03, PLT-05, AIB-04, SPK-09) ghi gọn — xem ghi chú 4.2 |
| G-03 | Hai website độc lập, không SSO/đồng bộ | D-04; REQ-02 NFR-11; không chức năng nào tham chiếu chéo |
| G-04 | Chỉ chia sẻ token, nguyên tắc bảo mật, mẫu giải pháp | REQ-02 mục 16 (sao chép token), mục 6 (sao chép module, không runtime chung) |
| G-05 | AI không bịa điểm/kết quả | REQ-01 DSH-03; REQ-02 AIB-01 hậu kiểm số liệu, mục 18 nguyên tắc 2 |
| G-06 | Không SMS/email/Zalo khi chưa duyệt | REQ-01 NTF chỉ trong hệ thống; REQ-02 xuất PDF/sao chép, giáo viên tự gửi |
| G-07 | Không đề xuất phương án vi phạm điều khoản | Báo cáo 00 mục 4.1; D-W2-01 dùng API tổ chức |
| G-08 | Không tự chuyển phương án B/C | AIW-02, PoC-1..4 ghi "báo cáo, chờ quyết định" |
| G-09 | Không suy diễn cấu trúc dữ liệu trước khi xem file mẫu | SCO-01 dựa trên file Drive thực tế; vẫn đánh dấu chờ xác nhận OQ-W2-03 |
| G-10 | Không đưa dữ liệu cá nhân học viên vào tài liệu | Đã kiểm tra: không có tên/ngày sinh học viên thật trong 4 tài liệu |
| G-11 | Deploy không ghi đè/mất dữ liệu production | Cả hai: rsync chỉ theme+plugin; không core/uploads/wp-config/DB |
| G-12 | Không code, không sửa repo, không commit/push/deploy | Toàn bộ tài liệu đặt tại `D:\2_MIA\requirements\` (ngoài mọi repo); không lệnh ghi nào chạy trên repo/server |

## 4. Kết quả kiểm tra Giai đoạn 6

### 4.1. Thiếu sót
- Không phát hiện yêu cầu gốc nào chưa có chức năng/quyết định tương ứng (mục 1–3).
- Các điểm còn phụ thuộc đã được đưa vào câu hỏi mở/PoC, không tự quyết: 14 OQ-W1, 18 OQ-W2, 4 PoC.

### 4.2. Ghi chú hoàn thiện
- Một số chức năng nhỏ của REQ-02 (PLT-03, PLT-05, AIB-04, SPK-09) và REQ-01 (UI-01, UI-02) mô tả gọn, chưa tách đủ 9 trường; nội dung đủ để ước lượng nhưng nên bổ sung khi chốt OQ liên quan.
- Phụ lục A/B/C REQ-02 là **bản nháp** — cần giáo viên MIA duyệt trước P6.

### 4.3. Trùng lặp
- Theo dõi chi phí AI xuất hiện ở AIW-05 và SPK-07: không trùng — AIW-05 là hạn mức USD giáo viên, SPK-07 là phút Speaking học viên; cùng ghi vào bảng `ai_usage`.
- Khoá tài khoản (REQ-01 SEC-06 và REQ-02 PLT-04) là hai triển khai riêng theo nguyên tắc độc lập — chủ ý, không phải trùng.

### 4.4. Xung đột giữa hai website
- **Phạm vi giáo viên:** W1 đã chốt "tất cả học viên" (D-W1-04); W2 đề xuất "chỉ lớp mình" (OQ-W2-01). Hai hệ độc lập nên được phép khác nhau — cần người yêu cầu xác nhận, không coi là xung đột kỹ thuật.
- **Bảo mật:** W1 có bộ phát hiện vi phạm đầy đủ; W2 đề xuất nhẹ hơn (OQ-W2-08). Chờ quyết định.
- **Hiển thị điểm AI:** W1 hiện điểm ngay rồi ẩn (D-W1-03); W2 Speaking cho học viên xem đánh giá ngay (SPK-08) — phù hợp vì không có quy tắc "ẩn lịch sử" cho W2 trong yêu cầu gốc; ghi nhận để người yêu cầu lưu ý.
- Không có chức năng nào yêu cầu dữ liệu chéo giữa hai site.

### 4.5. Ngoài phạm vi
- Giao bài W2, tài khoản phụ huynh, SSO, chấm phát âm ngoài OpenAI, KET/PET/IELTS trên W2, điểm danh/học phí: đã nằm trong "Out of Scope"/Roadmap, không có chức năng trong phạm vi.

### 4.6. Khả thi
| Hạng mục | Kết luận |
|---|---|
| Nhúng app chính chủ bằng subscription dùng chung | **Không khả thi** (điều khoản) → thay bằng A3 đã được chọn |
| ChatKit trên Hostinger PHP | Khả thi với bản hosted; self-hosted cần máy chủ Python — PoC-1 |
| Streaming Claude qua PHP | Khả thi có điều kiện (đệm LiteSpeed) — PoC-2 |
| Realtime Voice | Khả thi: WebRTC trực tiếp trình duyệt–OpenAI, Hostinger chỉ cấp ephemeral key — PoC-3 cho chi phí |
| Chấm phát âm chỉ OpenAI | Khả thi ở mức nhận định model; giới hạn đã ghi (R-07) |
| Realtime W1 bằng poll 3 s | Khả thi với 30 học viên nếu gói hosting đủ process — PoC-4/OQ-W1-12 |
| Excel (PhpSpreadsheet) | Khả thi; cần quyết định Composer/vendor trong CI (REQ-02 mục 22) |
| Người dùng trẻ em | **Chưa xác minh** chính sách OpenAI & pháp lý VN — điều kiện tiên quyết mở Speaking |
