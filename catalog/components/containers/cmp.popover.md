---
id: cmp.popover
kind: component
name: Popover
name_vi: Khung nổi
aliases:
- menu
- dropdown menu
- context menu
- flyout
- popup menu
- balloon
- bong bóng thông báo
summary: Lightweight floating panel anchored to a trigger for menus, pickers or extra info.
summary_vi: Khung nổi nhẹ neo vào nút kích hoạt, dùng cho menu, bộ chọn, thông tin thêm.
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
- container
- overlay
- menu
use_when:
- menu hành động, bộ chọn nhỏ, chi tiết nhanh
avoid_when:
- phone hẹp → cmp.sheet
- nội dung quan trọng phải đọc → dialog
related:
- cmp.tooltip
- cmp.select
- cmp.sheet
- int.long-press
anti_patterns:
- anti.hover-only-disclosure
tokens:
- shadow.3
- radius.lg
- color.surface.overlay
platform_overrides:
  ios:
    notes:
    - 'iPhone: .popover tự đổi thành sheet; context menu bằng long-press'
  web:
    notes:
    - thuộc tính popover + CSS anchor positioning; tự lật khi chạm mép
a11y:
- trigger có aria-expanded + aria-haspopup
- không mở bằng hover duy nhất
references:
- ref-000009
- ref-000102
sources:
- title: Hidde de Vries — Dialogs, modals and popovers
  url: https://hidde.blog/dialog-modal-popover-differences/
  type: article
  accessed: '2026-11-28'
- title: Chrome for Developers — Dialog guide
  url: https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/dialog
  type: spec
  accessed: '2026-11-28'
- title: OutSystems UI — Balloon
  url: https://outsystemsui.outsystems.com/WebStyleGuidePreview/Balloon.aspx
  type: guideline
  accessed: '2026-11-28'
  note: '''Balloon'' ở đây = khung nổi neo vào phần tử'
maintainers:
- '@bynne2602'
anatomy:
- anchor/trigger
- container + mũi tên (tùy chọn)
- content / menu items
variants:
- menu
- context menu (chuột phải / long-press)
- rich popover
- hover card
states:
- open
- closed
- focus-visible
behavior:
  role: menu (khi là menu) / dialog (khi chứa form)
  keyboard:
  - Enter/Space/↓ mở
  - ↑↓ trong menu
  - Esc đóng, focus về trigger
native_equivalent:
  ios: Menu / .popover / .contextMenu
  android: DropdownMenu
  windows: MenuFlyout / Flyout
  macos: Menu / .popover
  html-css: popover attribute + anchor positioning
checklist:
- Tự lật khi sát mép
- Esc đóng
- Click ngoài đóng
implementations:
  html-css: '<button popovertarget="info" class="ui-btn ui-btn--ghost">Phí giao hàng?</button>

    <div id="info" popover class="pop">Miễn phí cho đơn từ 300.000 ₫ trong nội thành.</div>

    <style>.pop{padding:var(--space-4);border:var(--border-width-thin) solid var(--color-border-default);border-radius:var(--radius-lg);background:var(--color-surface-raised);color:var(--color-text-default);box-shadow:var(--shadow-3);max-inline-size:32ch}</style>'
---

# Popover · Khung nổi

## Tổng quan

Khung nổi nhẹ neo vào nút kích hoạt, dùng cho menu, bộ chọn, thông tin thêm.

## Khi nào dùng / không dùng

**Dùng khi**

- menu hành động, bộ chọn nhỏ, chi tiết nhanh

**Không dùng khi**

- phone hẹp → cmp.sheet
- nội dung quan trọng phải đọc → dialog

## Giải phẫu & biến thể

**Giải phẫu:** anchor/trigger · container + mũi tên (tùy chọn) · content / menu items

**Biến thể:**
- menu
- context menu (chuột phải / long-press)
- rich popover
- hover card

**Hành vi:** role `menu (khi là menu) / dialog (khi chứa form)`. Bàn phím: Enter/Space/↓ mở; ↑↓ trong menu; Esc đóng, focus về trigger

## Theo nền tảng

- **iOS / iPadOS**: iPhone: .popover tự đổi thành sheet; context menu bằng long-press
- **Web**: thuộc tính popover + CSS anchor positioning; tự lật khi chạm mép

**Tương đương native:** ios: `Menu / .popover / .contextMenu`; android: `DropdownMenu`; windows: `MenuFlyout / Flyout`; macos: `Menu / .popover`; html-css: `popover attribute + anchor positioning`

## Trạng thái

- `open`
- `closed`
- `focus-visible`

## Accessibility

- trigger có aria-expanded + aria-haspopup
- không mở bằng hover duy nhất

## Code mẫu

**html-css**

```html
<button popovertarget="info" class="ui-btn ui-btn--ghost">Phí giao hàng?</button>
<div id="info" popover class="pop">Miễn phí cho đơn từ 300.000 ₫ trong nội thành.</div>
<style>.pop{padding:var(--space-4);border:var(--border-width-thin) solid var(--color-border-default);border-radius:var(--radius-lg);background:var(--color-surface-raised);color:var(--color-text-default);box-shadow:var(--shadow-3);max-inline-size:32ch}</style>
```

## Checklist

- [ ] Tự lật khi sát mép
- [ ] Esc đóng
- [ ] Click ngoài đóng

## Reference tiêu biểu

- `ref-000009` — Overlay: context menu, command palette
- `ref-000102` — Google Docs — bảng chọn font light-dismiss khi click ngoài
