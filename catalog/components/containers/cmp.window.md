---
id: cmp.window
kind: component
name: Window
name_vi: Cửa sổ ứng dụng
aliases:
- app window
- title bar
- chrome
- window frame
summary: 'Top-level desktop window: title bar, window controls, toolbar integration, min size and state restoration.'
summary_vi: 'Cửa sổ desktop cấp cao: thanh tiêu đề, nút cửa sổ, tích hợp toolbar, kích thước tối thiểu, khôi phục trạng thái.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- desktop-app
platforms:
- windows
- macos
- linux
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
- container
- desktop
- window
use_when:
- desktop app (Electron, Tauri, native)
avoid_when:
- web app trong trình duyệt
related:
- lay.desktop-editor
- plt.electron
- plt.tauri
- cmp.menu-bar
anti_patterns:
- anti.web-chrome-in-desktop-app
tokens:
- color.surface.default
platform_overrides:
  macos:
    notes:
    - traffic lights bên trái; custom title bar phải chừa chỗ và giữ double-click để phóng to
  windows:
    notes:
    - nút cửa sổ bên phải; hỗ trợ Snap Layouts khi hover nút phóng to; nền Mica
  linux:
    notes:
    - tôn trọng decoration của WM; GNOME dùng header bar (CSD)
a11y:
- vùng kéo không che nút bấm
- tôn trọng chế độ tương phản cao của OS
references:
- ref-000028
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Apple HIG — Windows
  url: https://developer.apple.com/design/human-interface-guidelines/windows
  type: guideline
  accessed: '2026-11-28'
  note: Trang hướng dẫn cửa sổ của Apple (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- title bar / custom title bar
- window controls (đóng, thu nhỏ, phóng to)
- toolbar
- content
- status bar (tùy chọn)
variants:
- standard
- custom title bar (vùng kéo)
- utility/tool window
- settings window (không resize)
states:
- default
- active
- focus-visible
- collapsed
- expanded
behavior:
  role: application frame
  keyboard:
  - ⌘W/Ctrl+W đóng
  - ⌘,/Ctrl+, mở cài đặt
  - F11/⌃⌘F toàn màn
native_equivalent:
  macos: NSWindow / WindowGroup
  windows: AppWindow (WinUI 3)
  electron: BrowserWindow
  tauri: WebviewWindow
checklist:
- Có min size
- Nhớ vị trí/kích thước
- Nút cửa sổ đúng phía theo OS
---

# Window · Cửa sổ ứng dụng

## Tổng quan

Cửa sổ desktop cấp cao: thanh tiêu đề, nút cửa sổ, tích hợp toolbar, kích thước tối thiểu, khôi phục trạng thái.

## Khi nào dùng / không dùng

**Dùng khi**

- desktop app (Electron, Tauri, native)

**Không dùng khi**

- web app trong trình duyệt

## Giải phẫu & biến thể

**Giải phẫu:** title bar / custom title bar · window controls (đóng, thu nhỏ, phóng to) · toolbar · content · status bar (tùy chọn)

**Biến thể:**
- standard
- custom title bar (vùng kéo)
- utility/tool window
- settings window (không resize)

**Hành vi:** role `application frame`. Bàn phím: ⌘W/Ctrl+W đóng; ⌘,/Ctrl+, mở cài đặt; F11/⌃⌘F toàn màn

## Theo nền tảng

- **macOS**: traffic lights bên trái; custom title bar phải chừa chỗ và giữ double-click để phóng to
- **Windows**: nút cửa sổ bên phải; hỗ trợ Snap Layouts khi hover nút phóng to; nền Mica
- **Linux**: tôn trọng decoration của WM; GNOME dùng header bar (CSD)

**Tương đương native:** macos: `NSWindow / WindowGroup`; windows: `AppWindow (WinUI 3)`; electron: `BrowserWindow`; tauri: `WebviewWindow`

## Trạng thái

- `default`
- `active` — cửa sổ inactive làm mờ title bar/selection theo hệ thống
- `focus-visible`
- `collapsed`
- `expanded`

## Accessibility

- vùng kéo không che nút bấm
- tôn trọng chế độ tương phản cao của OS

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Có min size
- [ ] Nhớ vị trí/kích thước
- [ ] Nút cửa sổ đúng phía theo OS

## Reference tiêu biểu

- `ref-000028` — Windows — Title bar
