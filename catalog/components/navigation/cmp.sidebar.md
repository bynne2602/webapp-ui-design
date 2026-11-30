---
id: cmp.sidebar
kind: component
name: Sidebar
name_vi: Thanh bên
aliases:
- side nav
- side navigation
- navigation drawer (permanent)
- menu trái
- left nav
summary: Persistent vertical navigation with sections and nested items for web apps and desktop.
summary_vi: Điều hướng dọc cố định, có nhóm và mục con, cho web app và desktop.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
- web-app
- pwa
- native-app
- desktop-app
platforms:
- any
form_factors:
- tablet
- desktop
input_modes:
- pointer
- keyboard
- touch
themes:
- light
- dark
- high-contrast
tags:
- navigation
- desktop
- web-app
- core
use_when:
- web app / admin có > 5 khu vực hoặc có cấp 2
- desktop app kiểu Mail/Finder
avoid_when:
- website marketing → top nav
- phone → cmp.tab-bar hoặc cmp.drawer
related:
- cmp.navigation-rail
- cmp.drawer
- lay.saas-dashboard
- lay.admin-panel
- cmp.top-app-bar
anti_patterns:
- anti.hamburger-on-desktop
tokens:
- size.sidebar.expanded
- size.sidebar.collapsed
- color.surface.sunken
- color.border.subtle
platform_overrides:
  macos:
    notes:
    - sidebar trong suốt/vibrancy theo hệ thống, cho phép ẩn bằng nút toolbar
  windows:
    notes:
    - Fluent NavigationView, pane có nền Mica/Acrylic
  ios:
    notes:
    - 'iPadOS: sidebar trong NavigationSplitView, thu gọn khi Slide Over'
form_factor_overrides:
  tablet:
    notes:
    - 'dọc: collapse thành rail hoặc overlay drawer'
a11y:
- <nav aria-label>
- mục active aria-current=page
- nhóm thu gọn dùng button + aria-expanded
references:
- ref-000003
- ref-000005
- ref-000022
- ref-000027
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Apple HIG — Sidebars
  url: https://developer.apple.com/design/human-interface-guidelines/sidebars
  type: guideline
  accessed: '2026-11-28'
  note: Trang hướng dẫn sidebar của Apple (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- header (logo/workspace switcher)
- nhóm mục (section label)
- 'item: icon + label + badge'
- mục con (thu gọn được)
- footer (tài khoản, cài đặt)
- nút thu gọn
variants:
- expanded 240–280px
- collapsed 64px (chỉ icon + tooltip)
- floating/inset
- dual (rail + panel)
states:
- default
- hover
- focus-visible
- selected
- expanded
- collapsed
behavior:
  role: navigation
  keyboard:
  - Tab vào; ↑↓ giữa mục (roving tabindex)
  - →/← mở/đóng nhóm
  focus: giữ vị trí cuộn và mục active khi chuyển trang
native_equivalent:
  macos: NavigationSplitView sidebar
  windows: NavigationView (Left)
  ios: NavigationSplitView (iPad)
checklist:
- Mục active rõ
- Thu gọn được
- Không quá 2 cấp
---

# Sidebar · Thanh bên

## Tổng quan

Điều hướng dọc cố định, có nhóm và mục con, cho web app và desktop.

## Khi nào dùng / không dùng

**Dùng khi**

- web app / admin có > 5 khu vực hoặc có cấp 2
- desktop app kiểu Mail/Finder

**Không dùng khi**

- website marketing → top nav
- phone → cmp.tab-bar hoặc cmp.drawer

## Giải phẫu & biến thể

**Giải phẫu:** header (logo/workspace switcher) · nhóm mục (section label) · item: icon + label + badge · mục con (thu gọn được) · footer (tài khoản, cài đặt) · nút thu gọn

**Biến thể:**
- expanded 240–280px
- collapsed 64px (chỉ icon + tooltip)
- floating/inset
- dual (rail + panel)

**Hành vi:** role `navigation`. Bàn phím: Tab vào; ↑↓ giữa mục (roving tabindex); →/← mở/đóng nhóm. Focus: giữ vị trí cuộn và mục active khi chuyển trang

## Theo nền tảng

- **macOS**: sidebar trong suốt/vibrancy theo hệ thống, cho phép ẩn bằng nút toolbar
- **Windows**: Fluent NavigationView, pane có nền Mica/Acrylic
- **iOS / iPadOS**: iPadOS: sidebar trong NavigationSplitView, thu gọn khi Slide Over
- **tablet**: dọc: collapse thành rail hoặc overlay drawer

**Tương đương native:** macos: `NavigationSplitView sidebar`; windows: `NavigationView (Left)`; ios: `NavigationSplitView (iPad)`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `selected`
- `expanded`
- `collapsed`

## Accessibility

- <nav aria-label>
- mục active aria-current=page
- nhóm thu gọn dùng button + aria-expanded

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Mục active rõ
- [ ] Thu gọn được
- [ ] Không quá 2 cấp

## Reference tiêu biểu

- `ref-000003` — Notebook — app shell docs (sidebar + mục lục)
- `ref-000005` — Nhịp — dashboard: sidebar, KPI, sparkline
- `ref-000022` — Apple HIG — Sidebars
- `ref-000027` — Windows — NavigationView
