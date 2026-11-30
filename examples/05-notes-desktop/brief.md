# Design brief — App ghi chú desktop có command palette

## 1. Context (5 facet)

| surface | platform | form factor | industry | style |
|---|---|---|---|---|
| desktop-app | macos | desktop | productivity | ? |

Giả định: surface = desktop-app (suy từ platform)

## 2. Entity dùng

- Layout: `lay.desktop-editor` Desktop Editor
  - regions: menu-bar, toolbar, sidebar, main, inspector, status-bar
- Component: `cmp.menu-bar` Menu Bar, `cmp.tooltip` Tooltip, `cmp.window` Window, `cmp.drawer` Drawer, `cmp.search-field` Search Field, `cmp.sidebar` Sidebar
- Pattern: `ptn.command-palette` Command Palette, `ptn.undo` Undo, `ptn.empty-state` Empty State, `ptn.settings` Settings
- Motion: `mot.button-press` Button Press, `mot.shared-element` Shared Element Transition, `mot.sheet-present` Sheet Presentation
- Platform: `plt.macos` macOS
- Industry: `ind.productivity` Productivity Tools

## 3. Luật bắt buộc

- mọi lệnh có trong menu bar với phím tắt ⌘
- Edit menu chuẩn (Undo, Cut, Copy, Paste, Select All)
- ⌘, mở Settings; ⌘W đóng cửa sổ; ⌘Q thoát
- dùng vật liệu/vibrancy hệ thống cho sidebar
- hỗ trợ kéo thả file
- không bắt đóng cửa sổ cuối = thoát app (trừ app một cửa sổ)

Tín hiệu tin cậy của ngành: trạng thái lưu/đồng bộ hiển thị; xuất dữ liệu; lịch sử phiên bản

Ngành cấm: modal xác nhận cho mọi thao tác nhỏ; animation chậm hơn 250ms cho phản hồi

## 4. Tokens

- Preset: `tokens/presets/minimal.tokens.json` → `uid tokens export --to css --preset minimal`
- Chỉ dùng token semantic (`color.text.default`, `space.4`, `radius.md`…), không viết số lạ.

## 5. States phải có

default, hover/pressed, focus-visible, disabled, loading, empty, error, success

## 6. Tránh

- `anti.web-chrome-in-desktop-app` Web Chrome in Desktop App
- `anti.hamburger-on-desktop` Hamburger on Desktop
- `anti.hover-only-disclosure` Hover-only Disclosure
- `anti.hamburger-hides-primary-nav` Hamburger Hides Primary Nav
- `anti.placeholder-as-label` Placeholder as Label
- `anti.confirmshaming` Confirmshaming
- `anti.blank-screen-no-guidance` Blank Screen
- `anti.color-only-status` Color-only Status

## 7. Checklist nghiệm thu

- [ ] Đúng quy ước nền tảng (mục 3)
- [ ] Chỉ dùng token
- [ ] Đủ states (mục 5) kể cả empty/error/loading
- [ ] Đạt a11y.wcag-22-aa: contrast, focus-visible, target size, label
- [ ] Responsive theo form factor
- [ ] Tôn trọng prefers-reduced-motion
- [ ] Không sao chép logo, thương hiệu, nội dung của bên khác

