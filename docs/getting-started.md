# Bắt đầu

## Yêu cầu
- Python ≥ 3.10 (engine). Node ≥ 18 chỉ cần cho `npx` installer.
- Tuỳ chọn: `pip install -e ".[image]"` (Pillow: phân tích ảnh, refs-like), `".[browser]"` (Playwright: check a11y/responsive), `".[embed]"` (sentence-transformers).

## Cài
```bash
git clone <repo> webapp-ui-design && cd webapp-ui-design
pip install -e ".[dev,image]"
uid build            # → dist/catalog.json, dist/search.db, dist/graph.json
uid validate         # 0 lỗi
```
Không muốn cài: dùng wrapper `skill/scripts/uid` (POSIX) hoặc `skill\scripts\uid.cmd` (Windows) — tự tìm repo và chạy `python -m ui_intel`.

## 5 lệnh đầu tiên
```bash
uid search "bottom navigation" --platform ios
uid show cmp.tab-bar --platform ios --form-factor tablet --industry fintech
uid related cmp.tab-bar
uid brief --purpose "dashboard bán hàng" --platform web --industry ecommerce
uid tokens export --to css,tailwind --preset minimal --out ./design-tokens
```

## Dùng như skill cho AI
- Trong repo này: Claude Code tự thấy `.claude/skills/webapp-ui-design/`; Cursor đọc `.cursor/rules/`; Copilot đọc `.github/copilot-instructions.md`.
- Ở dự án khác: `npx webapp-ui-design init --target claude` (hoặc `all`) → chép skill + ghi `.uid-home` trỏ về catalog.
- Trên claude.ai: zip thư mục `.claude/skills/webapp-ui-design/` rồi tải lên mục Skills. Không có Python thì skill vẫn đọc được `references/` và file catalog theo ID, nhưng không có tìm kiếm/resolve.

## Duyệt catalog bằng trình duyệt
```bash
uid build && python tools/catalog-browser/build.py   # → dist/catalog-browser/index.html
```
