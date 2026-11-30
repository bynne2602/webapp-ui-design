# tokens/ — Design tokens (W3C DTCG)

3 tầng:

| Tầng | Thư mục | Ví dụ |
|---|---|---|
| primitive | `primitives/` | `color.blue.600 = #2563eb` |
| semantic | `semantic/{light,dark,high-contrast}.tokens.json` | `color.action.primary = {color.blue.600}` (light), `{color.blue.400}` (dark) |
| component | `component/` | `button.primary.bg = {color.action.primary}` |

`presets/` ghi đè lên semantic theo phong cách (minimal, glass, brutalist, fintech-trust). Ghi đè riêng cho theme tối nằm ở `$extensions["dev.uid"].themes.dark`.

`exports/` **sinh tự động** (`uid build --export-tokens` hoặc `uid tokens export`): CSS variables, Tailwind (v3 + v4 `@theme`), SwiftUI, Jetpack Compose, Flutter, Figma (Tokens Studio JSON), JSON đã resolve. Đừng sửa tay: CI `sync-check.yml` sẽ fail.

Luật:
- Component chỉ tham chiếu semantic hoặc component token, không tham chiếu primitive.
- Mọi cặp chữ/nền trong `engine/ui_intel/validate/contrast.py::PAIRS` phải đạt WCAG AA ở light/dark và 7:1 ở high-contrast. `uid validate` kiểm tra mọi preset × theme.
- Thang màu 50–950 tham khảo thang màu mã nguồn mở (MIT) phổ biến.
