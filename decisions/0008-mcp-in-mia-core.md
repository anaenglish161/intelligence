# 0008 — Máy chủ MCP và OAuth nằm trong mia-core

**Trạng thái:** Accepted (2026-12-03)

**Bối cảnh:** Claude (Claude Code, phiên cloud, claude.ai) cần đọc tiến độ, chấm nháp, viết báo cáo, nhập đề, quản lý
tài khoản. Thiết kế ban đầu dùng Abilities API + plugin MCP Adapter.

**Quyết định:** Tự viết máy chủ MCP gọn (Streamable HTTP, JSON) tại `/wp-json/mia-core/v1/mcp` và một máy chủ OAuth 2.1
tối thiểu (metadata, đăng ký client động, authorization code + PKCE S256, refresh token) cho claude.ai. Claude Code/cloud
dùng Application Password của user role `mia_agent`. Không cài plugin bên thứ ba; không có công cụ xoá; mọi lệnh ghi có nhật ký.

**Hệ quả:** Không phụ thuộc phiên bản MCP Adapter; deploy cùng mia-core. Redirect OAuth chỉ chấp nhận claude.ai/claude.com/anthropic.com
và loopback. Bearer token chỉ dùng cho `/mcp` và `/ingest`. Hướng dẫn: `workflows/mcp/README.md`.
