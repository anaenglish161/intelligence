# 0012 — Design system v2: chất liệu claymorphism theo ảnh mẫu, giữ màu Mia

**Trạng thái:** Accepted (2026-12-09). Đã áp dụng: design 2.0.0, mia-theme 0.4.0, mia-core 0.13.0, mia-site 0.2.0. Mở rộng ADR 0011 (pipeline token không đổi).

**Bối cảnh:** Chủ dự án gửi bộ ảnh claymorphism (Dribbble 27571529 "Claymorphism Kids Learning App" và hai ảnh "Clay Dashboard"). Yêu cầu: chất liệu thẻ, cách bo góc, độ bóng và cảm giác khi bấm phải "giống nguyên si" ảnh mẫu, màu thì giữ của Mia. Khi rà soát (phân tích trước khi code, artifact "Mia clay audit"), v1 chỉ giống chất liệu khoảng 3/10. Lý do: thẻ trắng tinh có viền 1px, bóng 4%, nút có gờ cứng 4px, bo góc 10–18.

**Quyết định** (chủ dự án chốt 2026-12-09: "Chọn A, bỏ Lora, cho phép clay"):
1. **Nền và mặt thẻ:** tông navy, không trắng tinh (`mist.100` #EDF1F8 / `mist.50` #F7F9FD). Thẻ không có viền. Độ nổi tạo bằng bóng nhiều lớp pha navy: một bóng ngoài rộng, một vệt sáng ở mép trên, một bóng trong ở mép dưới.
2. **Nút:** gối đất sét có gradient dọc. Gradient thành kiểu token mới (`$type: gradient`). Bỏ gờ cứng. Khi bấm: `scale(.97)` kèm bóng co lại. Khi thả: bật nhẹ (`easing.clay`).
3. **Bo góc lớn:**

   | Thành phần | Bo góc |
   |---|---|
   | Thẻ | 28 |
   | Modal | 36 |
   | Nút | 18, nút CTA bo tròn hẳn |
   | Ô nhập | 16 |
   | Lựa chọn | 20 |
   | Ô biểu tượng | 20 |

   Thay REQUIREMENT_01 §16 (bo 12, bóng ≤ 2 mức); ghi D-28.
4. **Ô nhập kiểu A:** gối trắng nổi, viền 1px `navy.400` để giữ tương phản ≥ 3:1.
5. **Font:** bỏ Lora. Tiêu đề dùng Open Sans 800.
6. **Phần giữ phẳng:** đoạn văn đề thi, bảng và chế độ Thi thật. Chế độ Luyện tập dùng lựa chọn clay cao 56px.
7. **Viền trong suốt:** viền của các thành phần clay chuyển thành trong suốt (không xoá) để chế độ forced-colors vẫn vẽ được đường viền.

**Hệ quả:**
- Mọi CSS của hai site đổi theo token. Tên cũ `shadow.clay-ledge` vẫn còn, trỏ sang `clay-pillow`.
- Minh hoạ 3D nhân vật như ảnh mẫu chưa có. Tạm thời dùng khối cầu CSS; khi có nguồn hình sẽ đặt vẽ.
- Chi tiết: `design/DESIGN.md` (D-11…D-16) và `memory/10-claymorphism-v2.md`.
