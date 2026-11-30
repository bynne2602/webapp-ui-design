# Adapters

`adapters/targets.yaml` liệt kê đích; `adapters/templates/*.j2` là template Jinja2; `tools/sync_skill.py` sinh file.

| Đích | File sinh | Cách sinh |
|---|---|---|
| Claude Code skill | `.claude/skills/webapp-ui-design/` | chép `skill/`, đổi đường dẫn wrapper |
| Agents skill (Codex…) | `.agents/skills/webapp-ui-design/` | chép |
| AGENTS.md | `AGENTS.md` | template: hướng dẫn đóng góp + tóm tắt skill |
| Claude memory | `CLAUDE.md` | `@AGENTS.md` + mục riêng |
| Cursor | `.cursor/rules/webapp-ui-design.mdc` | rule `alwaysApply: false` + globs UI |
| Copilot | `.github/copilot-instructions.md` | |
| Gemini CLI | `GEMINI.md` | |
| Windsurf | `.windsurf/rules/webapp-ui-design.md` | `trigger: model_decision` |

```bash
uid sync-skill          # ghi
uid sync-skill --check  # CI: fail nếu file sinh lệch skill/
```
Mỗi file sinh có dòng `GENERATED … đừng sửa tay`.

## Plugin & installer
- `.claude-plugin/plugin.json` + `marketplace.json`: cài repo như plugin Claude Code (`/plugin marketplace add <repo>`). Trường `skills` trỏ `.claude/skills/` — **cần kiểm trên Claude Code thật** vì định dạng plugin có thể đổi.
- `npx webapp-ui-design init [--target claude,agents,cursor,copilot,gemini,windsurf|all]`: chép skill vào dự án, ghi `scripts/.uid-home` trỏ về package (nơi có catalog + engine), chạy `doctor`.
