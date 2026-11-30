---
id: lay.desktop-editor
kind: layout
name: Desktop Editor
name_vi: Trình soạn thảo desktop
aliases:
- document editor
- canvas app
- design tool layout
- editor
summary: Toolbar + canvas/document + collapsible side panels (layers, inspector) + status bar.
summary_vi: Toolbar + vùng canvas/tài liệu + panel bên thu gọn được (layers, thuộc tính) + thanh trạng thái.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- desktop-app
- web-app
platforms:
- windows
- macos
- linux
- web
form_factors:
- desktop
input_modes:
- pointer
- keyboard
- stylus
industries:
- productivity
themes:
- light
- dark
density:
- compact
tags:
- desktop
- productivity
- layout
use_when:
- editor tài liệu, thiết kế, bảng tính, video
avoid_when:
- phone
related:
- cmp.window
- cmp.menu-bar
- cmp.split-view
- int.keyboard-shortcuts
- int.drag-and-drop
- plt.electron
anti_patterns:
- anti.web-chrome-in-desktop-app
- anti.hamburger-on-desktop
platform_overrides:
  macos:
    notes:
    - toolbar hợp nhất với title bar; inspector bên phải theo quy ước Mac
  windows:
    notes:
    - có thể dùng ribbon/CommandBar; phím tắt Ctrl
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
regions:
- menu-bar
- toolbar
- sidebar
- main
- inspector
- status-bar
grid:
  columns: 240px 1fr 280px
  rows: auto 1fr 24px
  areas:
  - toolbar toolbar toolbar
  - sidebar main inspector
  - status-bar status-bar status-bar
breakpoints:
  desktop: '< 1100px: ẩn inspector thành popover'
content_priority:
- canvas
- công cụ thường dùng
- thuộc tính đối tượng đang chọn
scroll_behavior: canvas pan/zoom riêng; panel cuộn độc lập
checklist:
- Panel thu gọn được
- Phím tắt cho lệnh chính
- Autosave + trạng thái lưu
---

# Desktop Editor · Trình soạn thảo desktop

## Tổng quan

Toolbar + vùng canvas/tài liệu + panel bên thu gọn được (layers, thuộc tính) + thanh trạng thái.

## Khi nào dùng / không dùng

**Dùng khi**

- editor tài liệu, thiết kế, bảng tính, video

**Không dùng khi**

- phone

## Giải phẫu & biến thể

**Vùng:** menu-bar · toolbar · sidebar · main · inspector · status-bar

**Lưới:** columns: 240px 1fr 280px; rows: auto 1fr 24px

**Breakpoint:** desktop: < 1100px: ẩn inspector thành popover

**Ưu tiên nội dung:** canvas > công cụ thường dùng > thuộc tính đối tượng đang chọn

**Cuộn:** canvas pan/zoom riêng; panel cuộn độc lập

## Theo nền tảng

- **macOS**: toolbar hợp nhất với title bar; inspector bên phải theo quy ước Mac
- **Windows**: có thể dùng ribbon/CommandBar; phím tắt Ctrl

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Panel thu gọn được
- [ ] Phím tắt cho lệnh chính
- [ ] Autosave + trạng thái lưu

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs lay.desktop-editor --all`.
