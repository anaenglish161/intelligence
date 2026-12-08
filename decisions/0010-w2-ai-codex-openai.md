# 0010 — W2 (miaenglish.online): AI chỉ dùng OpenAI, Codex mặc định

**Trạng thái:** Accepted (2026-12-08) — đã code và deploy (`site@7dca23c` Codex, `site@0a10451` tạo ảnh, `site@807f626` bỏ Claude/ChatKit).
Tương ứng D-W2-26 và D-W2-27 trong `D:\2_MIA\requirements\01_QUYET_DINH_VA_VAN_DE_MO.md`; thay D-W2-01.

**Bối cảnh:** Ban đầu (D-W2-01) AI giáo viên của W2 dùng ChatKit (OpenAI) + giao diện Claude tự dựng, chạy bằng API key.
Chủ dự án muốn tốn ít tiền API nhất: dùng gói ChatGPT sẵn có qua **Codex CLI**, chỉ trả tiền API khi thật sự cần.
Gói Claude Pro/Max **không** được dùng thay API cho người khác (điều khoản Anthropic), nên không có lựa chọn "Claude CLI".

**Quyết định:**
1. **Chỉ OpenAI.** Bỏ hẳn Claude (khóa Anthropic, model Claude) và ChatKit; xoá mọi cuộc trò chuyện Claude cũ.
2. **Codex mặc định** cho chat, báo cáo, bản nháp: `codex exec --sandbox read-only --ephemeral`, gọi bằng `proc_open`
   với mảng tham số (không qua shell), prompt qua stdin, tối đa 2 tiến trình, mỗi giáo viên 1 lượt cùng lúc.
   Tự ẩn khi server không chạy được Codex.
3. **OpenAI API khi cần:** giáo viên tự chọn model API trong chat (`gpt-6.2-astra`, `gpt-6.2-sol`), hoặc tự động
   khi Codex không có/bận/lỗi (báo cáo, bản nháp → `gpt-6.2-astra`). Tạo ảnh và Luyện nói luôn dùng API.
4. Dữ liệu học viên gửi AI vẫn ẩn danh (mã + tên gọi, ghi `ai_sends` với provider thật: `codex` / `openai`).

**Hệ quả:**
- Chủ dự án chấp nhận rủi ro: dùng chung một gói ChatGPT cho nhiều giáo viên có thể trái điều khoản OpenAI;
  lượt dùng tính chung, có giới hạn theo khung giờ; ai đọc được `CODEX_HOME/auth.json` là dùng được tài khoản ChatGPT.
- Codex vẫn **đọc** được file mà user PHP đọc được (sandbox chỉ chặn ghi).
- Chi phí Codex ghi 0 USD trong Usage & cost (chỉ đếm token); chi phí API ghi theo bảng giá trong `class-ai.php`.
- W1 (`wordpress`/mia-core) **không** đổi theo quyết định này; W1 vẫn dùng Claude qua MCP để chấm.
