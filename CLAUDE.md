<!-- GENERATED bởi tools/sync_skill.py từ skill/ — đừng sửa tay, sửa skill/ hoặc adapters/templates/ rồi chạy `uid sync-skill` -->
# CLAUDE.md

@AGENTS.md

## Riêng cho Claude Code
- Skill đã cài ở `.claude/skills/webapp-ui-design/` (sinh từ `skill/`). Khi người dùng nhờ tạo/sửa/audit UI, dùng skill đó.
- Plugin: `.claude-plugin/plugin.json`. Cài ngoài repo: `npx webapp-ui-design init` (ghi `.uid-home`).
- Trước khi kết thúc thay đổi trong repo: `uid validate --strict && pytest -q && uid sync-skill --check`.
