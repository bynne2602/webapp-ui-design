---
id: cmp.menu-bar
kind: component
name: Menu Bar
name_vi: Thanh menu ứng dụng
aliases:
- menubar
- application menu
- file edit view
summary: Application-level command menus (File, Edit, View…) with keyboard shortcuts.
summary_vi: Menu lệnh cấp ứng dụng (Tệp, Sửa, Xem…) kèm phím tắt.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- desktop-app
- web-app
platforms:
- macos
- windows
- linux
- web
form_factors:
- desktop
input_modes:
- pointer
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- navigation
- desktop
- commands
use_when:
- desktop app có nhiều lệnh, người dùng chuyên nghiệp
- editor/IDE
avoid_when:
- website
- app ít lệnh → toolbar
related:
- int.keyboard-shortcuts
- ptn.command-palette
- lay.desktop-editor
- plt.macos
- plt.windows-fluent
anti_patterns:
- anti.hamburger-on-desktop
tokens:
- font.size.sm
- shadow.2
platform_overrides:
  macos:
    notes:
    - menu ở thanh hệ thống trên cùng, luôn có menu App, Edit (copy/paste), Window, Help
    - phím tắt dùng ⌘
  windows:
    notes:
    - menu trong cửa sổ, phím truy cập gạch chân với Alt
    - phím tắt dùng Ctrl
a11y:
- theo mẫu ARIA Menubar
- phím tắt hiển thị cạnh lệnh
references:
- ref-000029
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WAI-ARIA APG — Menu and Menubar Pattern
  url: https://www.w3.org/WAI/ARIA/apg/patterns/menubar/
  type: spec
  accessed: '2026-11-28'
  note: Mũi tên di chuyển, Esc đóng và trả focus; submenu có aria-haspopup/expanded.
maintainers:
- '@bynne2602'
anatomy:
- menu cấp 1
- menu item + phím tắt
- separator
- submenu
- checked item
variants:
- system menu bar (macOS)
- in-window menu (Windows/Linux, Electron)
states:
- default
- hover
- focus-visible
- open
- disabled
- selected
behavior:
  role: menubar / menu / menuitem
  keyboard:
  - Alt (Windows) / F10 vào menu
  - mũi tên di chuyển
  - Enter chọn
  - Esc đóng
native_equivalent:
  macos: NSMenu / .commands {}
  windows: MenuBar (WinUI)
  electron: Menu.setApplicationMenu
checklist:
- Đúng phím tắt theo OS
- Lệnh disabled vẫn hiện
---

# Menu Bar · Thanh menu ứng dụng

## Tổng quan

Menu lệnh cấp ứng dụng (Tệp, Sửa, Xem…) kèm phím tắt.

## Khi nào dùng / không dùng

**Dùng khi**

- desktop app có nhiều lệnh, người dùng chuyên nghiệp
- editor/IDE

**Không dùng khi**

- website
- app ít lệnh → toolbar

## Giải phẫu & biến thể

**Giải phẫu:** menu cấp 1 · menu item + phím tắt · separator · submenu · checked item

**Biến thể:**
- system menu bar (macOS)
- in-window menu (Windows/Linux, Electron)

**Hành vi:** role `menubar / menu / menuitem`. Bàn phím: Alt (Windows) / F10 vào menu; mũi tên di chuyển; Enter chọn; Esc đóng

## Theo nền tảng

- **macOS**: menu ở thanh hệ thống trên cùng, luôn có menu App, Edit (copy/paste), Window, Help; phím tắt dùng ⌘
- **Windows**: menu trong cửa sổ, phím truy cập gạch chân với Alt; phím tắt dùng Ctrl

**Tương đương native:** macos: `NSMenu / .commands {}`; windows: `MenuBar (WinUI)`; electron: `Menu.setApplicationMenu`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `open`
- `disabled`
- `selected`

## Accessibility

- theo mẫu ARIA Menubar
- phím tắt hiển thị cạnh lệnh

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Đúng phím tắt theo OS
- [ ] Lệnh disabled vẫn hiện

## Reference tiêu biểu

- `ref-000029` — Apple HIG — The menu bar
