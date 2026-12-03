# Reverse engineering YouPass (phân hệ luyện 4 kỹ năng)

Nguồn tham chiếu: youpass.vn + e-learning.youpass.vn, tài khoản PRO của chủ dự án. Giấy phép nội dung: có (memory nhóm 5–6).
Phạm vi đã chốt: `memory/03-requirements.md` nhóm 6.

| File | Nội dung |
|---|---|
| `spec.md` | Đặc tả quan sát được: bố cục, trạng thái, hành vi, dữ liệu, API |
| `matrix.md` | Feature Coverage Matrix — nguồn sự thật để nghiệm thu |
| `data.md` | Cấu trúc dữ liệu YouPass → Mia, cách thu thập, kiểm tra chất lượng |
| `screens/` | Ảnh chụp đối chiếu YouPass ↔ Mia (webp) |

## Cách thu thập (đã kiểm chứng 2026-12-04)
- Chỉ qua trang YouPass đã đăng nhập trong browser (không gọi API YouPass từ script trên máy).
  Trang gọi đúng các API nó tự dùng, ~1 yêu cầu/giây, rồi gửi JSON lên `POST derival.online/wp-json/mia-core/v1/raw`
  (token `mia_raw_token`, lưu ở `uploads/mia-private/raw/youpass/`). Xoá option để tắt.
- Dữ liệu cào cũ trên ổ D (`D:\2_MIA\youpass\data`, 8.923 đề) dùng làm nền; dữ liệu mới từ browser ghi đè khi có.

## Không tái hiện (ngoài phạm vi hoặc thương hiệu YouPass)
Logo, màu cam, mascot "Đậu", chatbot "Anh giáo Đậu", Practice Plan, Khoá học, Dictation, Shadowing, bình luận cộng đồng,
"Sửa từng bước" (PRO guided retry), quảng cáo khoá học trên trang kết quả.
