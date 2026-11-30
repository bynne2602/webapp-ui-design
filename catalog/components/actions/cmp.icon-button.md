---
id: cmp.icon-button
kind: component
name: Icon Button
name_vi: Nút biểu tượng
aliases:
- icon btn
- nút icon
summary: Compact button showing only an icon; requires an accessible name and tooltip on pointer devices.
summary_vi: Nút gọn chỉ có icon; bắt buộc có tên truy cập và tooltip trên thiết bị có chuột.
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
- action
- toolbar
- core
use_when:
- hành động quen thuộc, icon đã chuẩn (đóng, xóa, chia sẻ, thêm)
- toolbar dày đặc
avoid_when:
- icon mơ hồ, người dùng phải đoán → dùng cmp.button có label
- hành động chính của màn hình
related:
- cmp.button
- cmp.tooltip
- fnd.iconography
anti_patterns:
- anti.unlabeled-icon-button
- anti.tiny-touch-target
tokens:
- size.icon.md
- size.target.min
- color.focus.ring
platform_overrides:
  ios:
    notes:
    - dùng SF Symbols; vùng chạm 44×44pt dù icon 22pt
  android:
    notes:
    - IconButton 40dp, vùng chạm 48dp; icon Material Symbols 24dp
a11y:
- aria-label bắt buộc
- toggle dùng aria-pressed
- icon trang trí bên trong đặt aria-hidden=true
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Icon buttons
  url: https://m3.material.io/components/icon-buttons/overview
  type: guideline
  accessed: '2026-11-28'
  note: Trang component icon button của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- container (vùng chạm)
- icon
- badge (tùy chọn)
variants:
- standard
- filled
- tonal
- toggle (aria-pressed)
sizes:
- name: sm
  height: 32px (vùng chạm vẫn 24+)
- name: md
  height: 40px
- name: touch
  height: 44–48px
states:
- default
- hover
- focus-visible
- pressed
- selected
- disabled
behavior:
  role: button
  keyboard:
  - Enter/Space
  focus: ring quanh container, không quanh icon
content_rules:
- 'aria-label mô tả hành động: “Xóa tệp”, không “icon thùng rác”'
- tooltip hiện sau 500ms hover hoặc khi focus
native_equivalent:
  ios: Button { Image(systemName:) } + accessibilityLabel
  android: IconButton
  windows: AppBarButton
checklist:
- Có aria-label
- Vùng chạm đủ lớn
- Có tooltip trên desktop
implementations:
  html-css: "<button class=\"icon-btn\" type=\"button\" aria-label=\"Xóa tệp\" title=\"Xóa tệp\">\n  <svg aria-hidden=\"true\" width=\"20\" height=\"20\"><use href=\"#i-trash\"/></svg>\n</button>\n<style>.icon-btn{inline-size:40px;block-size:40px;display:grid;place-items:center;border:0;border-radius:var(--radius-pill);background:transparent;color:var(--color-text-default)}\n.icon-btn:hover{background:var(--color-surface-sunken)}.icon-btn:focus-visible{outline:2px solid var(--color-focus-ring);outline-offset:2px}</style>"
---

# Icon Button · Nút biểu tượng

## Tổng quan

Nút gọn chỉ có icon; bắt buộc có tên truy cập và tooltip trên thiết bị có chuột.

## Khi nào dùng / không dùng

**Dùng khi**

- hành động quen thuộc, icon đã chuẩn (đóng, xóa, chia sẻ, thêm)
- toolbar dày đặc

**Không dùng khi**

- icon mơ hồ, người dùng phải đoán → dùng cmp.button có label
- hành động chính của màn hình

## Giải phẫu & biến thể

**Giải phẫu:** container (vùng chạm) · icon · badge (tùy chọn)

**Biến thể:**
- standard
- filled
- tonal
- toggle (aria-pressed)

**Kích thước:** sm 32px (vùng chạm vẫn 24+), md 40px, touch 44–48px

**Nội dung:**
- aria-label mô tả hành động: “Xóa tệp”, không “icon thùng rác”
- tooltip hiện sau 500ms hover hoặc khi focus

**Hành vi:** role `button`. Bàn phím: Enter/Space. Focus: ring quanh container, không quanh icon

## Theo nền tảng

- **iOS / iPadOS**: dùng SF Symbols; vùng chạm 44×44pt dù icon 22pt
- **Android**: IconButton 40dp, vùng chạm 48dp; icon Material Symbols 24dp

**Tương đương native:** ios: `Button { Image(systemName:) } + accessibilityLabel`; android: `IconButton`; windows: `AppBarButton`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `pressed`
- `selected`
- `disabled`

## Accessibility

- aria-label bắt buộc
- toggle dùng aria-pressed
- icon trang trí bên trong đặt aria-hidden=true

## Code mẫu

**html-css**

```html
<button class="icon-btn" type="button" aria-label="Xóa tệp" title="Xóa tệp">
  <svg aria-hidden="true" width="20" height="20"><use href="#i-trash"/></svg>
</button>
<style>.icon-btn{inline-size:40px;block-size:40px;display:grid;place-items:center;border:0;border-radius:var(--radius-pill);background:transparent;color:var(--color-text-default)}
.icon-btn:hover{background:var(--color-surface-sunken)}.icon-btn:focus-visible{outline:2px solid var(--color-focus-ring);outline-offset:2px}</style>
```

## Checklist

- [ ] Có aria-label
- [ ] Vùng chạm đủ lớn
- [ ] Có tooltip trên desktop

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.icon-button --all`.
