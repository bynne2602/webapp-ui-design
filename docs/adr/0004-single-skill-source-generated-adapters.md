# ADR 0004 — Một nguồn skill, adapter sinh tự động

**Trạng thái:** chấp nhận · 2026-11-28

## Quyết định
- `skill/` là nguồn duy nhất. `tools/sync_skill.py` sinh: `.claude/skills/…`, `.agents/skills/…` (chép, đổi đường dẫn wrapper), `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/*.mdc`, `.github/copilot-instructions.md`, `GEMINI.md`, `.windsurf/rules/*.md` (template Jinja2).
- `AGENTS.md`/`CLAUDE.md` ở gốc phục vụ **hai** vai: hướng dẫn đóng góp repo + trỏ tới skill.
- CI chạy `uid sync-skill --check`.
- `uid build --export-tokens` chỉ ghi preset mặc định vào repo; preset khác export vào `dist/` để giới hạn số file commit.

## Lý do
Mỗi tool đọc một chỗ khác nhau; sửa tay nhiều bản sẽ lệch. File sinh vẫn được commit để tool đọc được ngay khi clone, không cần chạy Python.

## Hệ quả
Sửa nhầm file sinh sẽ bị CI báo. Nội dung rút gọn cho Cursor/Copilot/Gemini lấy từ mục “Luật bắt buộc” và “Chọn workflow” của SKILL.md — đổi tiêu đề các mục này phải sửa `sync_skill.py`.
