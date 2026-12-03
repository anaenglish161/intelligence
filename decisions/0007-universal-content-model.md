# 0007 — Mô hình nội dung chung cho mọi chương trình

**Trạng thái:** Accepted (2026-12-03)

**Bối cảnh:** Sau IELTS sẽ có Starters/Movers/Flyers, KET/PET, tiếng Trung. Không muốn mỗi chương trình sinh thêm bảng.

**Quyết định:** Một CPT `mia_item`; phân loại bằng taxonomy `mia_program` (phân cấp, term gốc có meta `language`),
`mia_skill`, `mia_question_type`; nội dung trong meta `_mia_content` (JSON schema v2, kiểu tương tác `interaction`
quyết định cách hiển thị/chấm). Dữ liệu học viên chỉ 3 bảng riêng: `mia_attempts`, `mia_attempt_answers`,
`mia_item_versions` (+ `mia_data_log` có sẵn). Lớp học = CPT `mia_class`; báo cáo = CPT `mia_report`; hồ sơ học viên = usermeta.
Chấm điểm trên server; đáp án không gửi ra trình duyệt trước khi nộp.

**Hệ quả:** Chương trình mới = thêm term + (nếu cần) kiểu tương tác mới trong code. Chi tiết: repo `design`,
`docs/architecture/data-model.md`.
