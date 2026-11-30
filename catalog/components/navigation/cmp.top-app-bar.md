---
id: cmp.top-app-bar
kind: component
name: Top App Bar
name_vi: Thanh tiêu đề trên
aliases:
- header
- navbar
- navigation bar (iOS)
- app bar
- toolbar
- top nav
summary: Top bar with title, navigation (back/menu) and a few actions; on websites it is the main nav.
summary_vi: Thanh trên cùng có tiêu đề, điều hướng (quay lại/menu) và vài hành động; ở website là menu chính.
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
- any
input_modes:
- touch
- pointer
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- navigation
- core
- header
use_when:
- mọi màn hình cần tiêu đề và đường quay lại
avoid_when:
- màn hình nhập vai toàn màn (media, camera)
related:
- cmp.sidebar
- cmp.tab-bar
- cmp.breadcrumb
- cmp.menu-bar
- cmp.search-field
anti_patterns:
- anti.hamburger-on-desktop
- anti.multiple-primary-cta
tokens:
- color.surface.default
- color.border.subtle
- shadow.1
platform_overrides:
  ios:
    notes:
    - large title ở màn gốc, inline khi push; nút back hiện tên màn trước
    - hành động phải ≤ 2
  android:
    notes:
    - 'Material 3: small/medium/large/center-aligned, đổi màu nền khi cuộn'
  web:
    notes:
    - 'website: sticky, thu nhỏ hoặc ẩn khi cuộn xuống, hiện khi cuộn lên'
form_factor_overrides:
  phone:
    notes:
    - 'website: link chính thu vào menu; CTA chính vẫn hiện'
  desktop:
    notes:
    - 'website: hiện đủ link chính (≤ 7), không hamburger'
a11y:
- <header> + <nav aria-label>
- skip link
- title là h1 của màn
references:
- ref-000001
- ref-000002
- ref-000004
- ref-000010
- ref-000017
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Top app bar
  url: https://m3.material.io/components/top-app-bar/overview
  type: guideline
  accessed: '2026-11-28'
  note: Trang component top app bar của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- 'leading: back / menu / logo'
- title (+ subtitle)
- actions (≤ 3 icon)
- overflow menu
- search (tùy chọn)
variants:
- small/center-aligned
- medium/large (tiêu đề lớn co lại khi cuộn)
- 'website header: logo + links + CTA'
- transparent trên hero
states:
- default
- collapsed
- expanded
- focus-visible
behavior:
  role: banner (website) / toolbar
  keyboard:
  - skip link “Bỏ qua tới nội dung” trước header
native_equivalent:
  ios: NavigationStack .navigationTitle + toolbar
  android: TopAppBar / LargeTopAppBar
  windows: TitleBar + CommandBar
  macos: toolbar + title
checklist:
- Có đường quay lại
- ≤ 3 action
- Sticky không che anchor (scroll-margin-top)
---

# Top App Bar · Thanh tiêu đề trên

## Tổng quan

Thanh trên cùng có tiêu đề, điều hướng (quay lại/menu) và vài hành động; ở website là menu chính.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi màn hình cần tiêu đề và đường quay lại

**Không dùng khi**

- màn hình nhập vai toàn màn (media, camera)

## Giải phẫu & biến thể

**Giải phẫu:** leading: back / menu / logo · title (+ subtitle) · actions (≤ 3 icon) · overflow menu · search (tùy chọn)

**Biến thể:**
- small/center-aligned
- medium/large (tiêu đề lớn co lại khi cuộn)
- website header: logo + links + CTA
- transparent trên hero

**Hành vi:** role `banner (website) / toolbar`. Bàn phím: skip link “Bỏ qua tới nội dung” trước header

## Theo nền tảng

- **iOS / iPadOS**: large title ở màn gốc, inline khi push; nút back hiện tên màn trước; hành động phải ≤ 2
- **Android**: Material 3: small/medium/large/center-aligned, đổi màu nền khi cuộn
- **Web**: website: sticky, thu nhỏ hoặc ẩn khi cuộn xuống, hiện khi cuộn lên
- **phone**: website: link chính thu vào menu; CTA chính vẫn hiện
- **desktop**: website: hiện đủ link chính (≤ 7), không hamburger

**Tương đương native:** ios: `NavigationStack .navigationTitle + toolbar`; android: `TopAppBar / LargeTopAppBar`; windows: `TitleBar + CommandBar`; macos: `toolbar + title`

## Trạng thái

- `default`
- `collapsed` — khi cuộn: tiêu đề lớn thu nhỏ, có viền/bóng tách nội dung
- `expanded`
- `focus-visible`

## Accessibility

- <header> + <nav aria-label>
- skip link
- title là h1 của màn

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Có đường quay lại
- [ ] ≤ 3 action
- [ ] Sticky không che anchor (scroll-margin-top)

## Reference tiêu biểu

- `ref-000001` — Lumen — landing SaaS AI (demo tự viết)
- `ref-000002` — Lumen — landing SaaS AI, mobile
- `ref-000004` — Notebook — app shell docs, mobile
- `ref-000010` — Navbar, menu & footer
- `ref-000017` — Components: logo marquee, mega menu, theme switch
