# Đối chiếu điểm chấm Mia ↔ YouPass (grading calibration)

Quyết định: `decisions/0015-grading-calibration.md` (D-55). Lần đo đầu: báo cáo "So sánh chấm Writing/Speaking: Mia và YouPass"
(2026-12-19) và `memory/16-grading-youpass-2026-12-19.md`.

**Chỉ chạy trong phiên Claude desktop, khi chủ dự án yêu cầu** (ví dụ "rà soát điểm chấm Mia với YouPass"). Không lập lịch,
không chạy trên cloud: cần browser pane đã đăng nhập YouPass của chủ dự án và khoá Mia Data API (`secrets/mia.env`).

## Mục đích

1. Lấy các bài Writing/Speaking Mia đã chấm AI (đề có nguồn `youpass:<id>`).
2. Nộp **chính bài làm đó** lên YouPass (gói PRO của chủ dự án) để YouPass chấm.
3. So lệch theo từng tiêu chí (Writing TR/CC/LR/GR, Speaking FC/PR/LR/GR) + Overall, viết báo cáo.
4. Khi được duyệt: **ghi đè** kết quả YouPass lên bài trên Mia (điểm + giải thích + lỗi), học viên thấy nhãn
   "Giáo viên đã rà soát"; bản Mia cũ giữ trong `review.auto_before` để khôi phục.
5. Đề xuất **bảng bù lệch** theo tiêu chí (option `mia_grade_calibration`); chỉ ghi vào production khi chủ dự án đồng ý
   **từng lần**.

## Giới hạn phải tôn trọng

- Hạn mức YouPass PRO: **15 lượt chấm AI mỗi đề mỗi chu kỳ gói** (Writing và Speaking; kiểm tra bằng `ypQuota(quizId)`).
  Hết lượt thì dừng đề đó, không mua thêm, không dùng xu.
- YouPass từ chối câu Speaking quá ngắn (`skipped_too_short`, khoảng < 10 từ) → ghi "không so được".
- Writing: chỉ đề YouPass dạng `free_style` (quiz type 7, quiz_type 3). Bài Mia bị cắt/trống thì bỏ qua.
- Speaking: bản ghi `.webm` cũ vẫn nộp được; YouPass tự chép lời.
- Mỗi lần ghi đè/ghi bảng bù là thao tác ghi production → hỏi trước, nói rõ số bài và bài nào.

## Các bước (Claude làm)

```
0. Đọc README này + memory/16. Hỏi phạm vi: từ ngày nào / những bài nào, Writing hay Speaking hay cả hai,
   có ghi đè không, có đề xuất bảng bù không.
1. python workflows/grading-calibration/mia.py pull --since 2026-12-19 [--skill writing|speaking] > _local/calib/jobs.json
   (đọc DB production qua Data API: id bài, học viên, đề youpass:<id>, bài viết / đường dẫn ghi âm, điểm Mia từng tiêu chí)
2. Mở browser pane ở https://e-learning.youpass.vn (chủ dự án đăng nhập), dán nội dung browser.js bằng javascript_tool
   (định nghĩa hàm window.YPC.*), rồi:
     await YPC.init()                         // token, device id, kiểm tra đăng nhập
     await YPC.quota(quizId)                  // còn bao nhiêu lượt
     await YPC.submitWriting(jobs)            // jobs = mảng {mia, quiz, text}; trả {mia: answerId}
     await YPC.submitSpeaking(jobs)           // jobs = mảng {mia, quiz, audio}; tải audio từ Mia Data API
     await YPC.collect(map)                   // chờ COMPLETED, trả kết quả gọn: điểm + nguồn chốt điểm (cap/rubric/…)
   Dữ liệu nằm trong tab (window.YPC.results); trình duyệt không ghi được file về máy (ERR_BLOCKED_BY_CLIENT với
   localhost), nên chỉ lấy về bản gọn (điểm) qua kết quả javascript_tool rồi lưu _local/calib/yp.json.
3. python workflows/grading-calibration/mia.py compare _local/calib/jobs.json _local/calib/yp.json > _local/calib/report.md
   → bảng lệch theo tiêu chí, theo mức band, danh sách bài lệch ≥ 1 band, bảng bù đề xuất (lệch TB làm tròn 0,25,
   chỉ khi ≥ 10 cặp và |lệch| ≥ 0,25).
4. Báo cáo cho chủ dự án (doc hoặc chat). Hỏi: ghi đè bài nào? áp bảng bù không?
5. Ghi đè (khi được duyệt): trong tab YouPass  await YPC.overwrite([miaId, …])
   → gọi POST https://derival.online/wp-json/mia-core/v1/attempts/<id>/external-review (Bearer khoá Data API) với điểm,
   giải thích, lỗi của YouPass. Hoàn tác: await YPC.restore([miaId, …]).
6. Bảng bù (khi được duyệt): python workflows/grading-calibration/mia.py offsets --writing TR=0,CC=0.25,LR=0.5,GR=0.5 --speaking FC=0.5
   (ghi option mia_grade_calibration; bảng cũ in ra trước để hoàn tác). Áp cho bài chấm **sau** thời điểm ghi.
7. Ghi kết quả vào memory/16 (một dòng mỗi lần chạy: ngày, số cặp, lệch TB Overall, đã ghi đè gì, bảng bù gì).
```

## Cách đọc kết quả

- `source` của YouPass: `council` (3 lượt đồng ý), `arbitrate` (trọng tài), `cap` (luật trần: thiếu chữ, không có
  overview, giới hạn band cao), `rubric` (chỉnh LR/GR theo mật độ lỗi), `highband_lift`.
- Mia (từ 0.18.0): `council`, `arbitrate`, `cap` (luật độ dài / overview của Mia), `review` (đã ghi đè).
- Lệch có hướng ổn định (cùng dấu ở ≥ 70% cặp) → sửa bằng bảng bù hoặc prompt; lệch ngẫu nhiên → không dùng bảng bù.
