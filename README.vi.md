# webapp-ui-design

[![License: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE) [![Content: CC BY 4.0](https://img.shields.io/badge/n%E1%BB%99i%20dung-CC%20BY%204.0-blue.svg)](LICENSE-CONTENT.md) ![Skill 3.1.0](https://img.shields.io/badge/skill-3.1.0-informational)

**Bộ quy chuẩn thiết kế UI và đồ hoạ cho AI agent** (Claude Code, Codex, Cursor, Copilot, Gemini, Windsurf). Agent đọc luật có mã, có lý do, ví dụ đúng/sai và nguồn chính thống, rồi làm giao diện web, iOS, Android, tablet, desktop đúng nguyên tắc thay vì "chất AI".

- **18 file luật** (`skill/rules/`): nguyên tắc thị giác, chữ, màu, lưới, luật UX, component, chuyển động, WCAG 2.2, nội dung, chống "chất AI", checklist review, Material 3 / HIG / Fluent / GOV.UK, 32 ngành, kho màu, sáng/tối, responsive, hành vi người dùng, thư viện component.
- **Dữ liệu từ site thật**: 1.062 site, 32 ngành (298 site Việt Nam), 92.465 mẫu component thuộc 26 loại, đo ở desktop, tablet, phone và chế độ tối (`docs/dataset/`).
- **15 workflow**: tạo màn hình, landing page, dashboard, luồng app, audit, redesign, design system, chuyển nền tảng, responsive…
- **Engine `uid`** (tuỳ chọn): tra 239 entity trong catalog, xuất design token (CSS, Tailwind, SwiftUI, Compose, Flutter, Figma), kiểm contrast và lỗi UX.

## Cài nhanh

Chọn **một** cách. Cách 1 và 2 không cần Python.

### 1. Claude Code plugin
Trong Claude Code:
```
/plugin marketplace add bynne2602/webapp-ui-design
/plugin install webapp-ui-design@webapp-ui-design
```

### 2. npx (Node ≥ 18 và git)
```bash
# cài cho mọi dự án: ~/.claude/skills và ~/.agents/skills
npx github:bynne2602/webapp-ui-design init --global

# hoặc chỉ cho dự án đang mở
npx github:bynne2602/webapp-ui-design init

# thêm rule cho Cursor, Copilot, Gemini, Windsurf
npx github:bynne2602/webapp-ui-design init --target all

# kiểm engine uid (không bắt buộc)
npx github:bynne2602/webapp-ui-design doctor
```
Dữ liệu catalog được chép vào `~/.webapp-ui-design`, nên dọn cache npm cũng không mất. Chạy lại lệnh `init` để cập nhật bản mới. Khi gói đã có trên npm, lệnh gọn hơn: `npx webapp-ui-design init --global`.

### 3. pip
Khi gói đã có trên PyPI (gói kèm sẵn skill và dữ liệu):
```bash
pip install webapp-ui-design
uid install-skill --global     # hoặc trong thư mục dự án: uid install-skill
```
Từ mã nguồn (để sửa hoặc đóng góp):
```bash
git clone https://github.com/bynne2602/webapp-ui-design
cd webapp-ui-design
pip install -e .            # Python ≥ 3.10; thêm ".[image,browser]" để phân tích ảnh và render
uid build && uid validate
```
Nếu đã cài bằng `npx ... --global` thì chỉ cần `pip install "git+https://github.com/bynne2602/webapp-ui-design"`: lệnh `uid` tự tìm dữ liệu ở `~/.webapp-ui-design`.

### 4. claude.ai (Skills)
Tải [repo dạng zip](https://github.com/bynne2602/webapp-ui-design/archive/refs/heads/main.zip), nén riêng thư mục `skill/` thành `webapp-ui-design.zip` rồi tải lên mục Skills trong phần cài đặt của claude.ai.

## Dùng thế nào
Sau khi cài, cứ nhờ agent như bình thường: *"làm landing page cho phòng khám nha khoa"*, *"review UI trang thanh toán này"*, *"thêm chế độ tối cho dashboard"*. Skill tự kích hoạt, chọn workflow, đọc đúng file luật, rồi trả theo thứ tự **Brief → Token → Code → Checklist**.

Lệnh engine (tuỳ chọn):
```bash
uid search "thanh tab dưới cho app ngân hàng" --platform ios --limit 5
uid show cmp.tab-bar --platform ios --form-factor tablet --industry fintech
uid tokens generate --brand-color "#0f766e" --name clinic && uid check contrast --preset clinic
uid tokens export --to css,tailwind,swiftui,compose,flutter --preset clinic
uid check ux index.html
```
Chi tiết: [docs/getting-started.md](docs/getting-started.md) · [docs/cli.md](docs/cli.md) · mục lục luật: [skill/rules/README.md](skill/rules/README.md).

Hướng dẫn đăng npm/PyPI cho người bảo trì: [docs/publishing.md](docs/publishing.md).

## Cấu trúc
| Lớp | Thư mục | Nội dung |
|---|---|---|
| Skill | `skill/` | SKILL.md, 18 file luật + 22 ảnh đúng/sai, 15 workflow, 11 tài liệu tra cứu, bộ kit UI |
| Dữ liệu | `docs/dataset/` | số đo site thật, ghi chú bố cục, thư viện component theo loại (CSV) |
| Tri thức | `catalog/`, `tokens/`, `references/` | 239 entity, token DTCG 3 tầng, 10 preset × sáng/tối/high-contrast |
| Engine | `engine/ui_intel/` | CLI `uid` |
| Phân phối | `adapters/`, `.claude-plugin/`, `bin/` | adapter cho từng agent, plugin Claude Code, trình cài npx |

Thêm: `pipeline/` (thu thập có cổng license, tôn trọng robots.txt), `evals/`, `tests/`, `examples/`, `tools/`.

## Trạng thái
Xem [docs/status.md](docs/status.md) và [CHANGELOG.md](CHANGELOG.md): phần nào đã kiểm, phần nào còn giới hạn, số mẫu thật từng loại component.

## Đóng góp
[CONTRIBUTING.md](CONTRIBUTING.md) · trước khi gửi: `uid validate --strict && pytest -q && uid sync-skill --check`.

## License
Code MIT · nội dung (luật, catalog, token, dữ liệu) CC-BY-4.0 · guideline Apple/Google/Microsoft chỉ tóm tắt bằng lời mình kèm link. Ảnh chụp site dùng để nghiên cứu không nằm trong repo.
