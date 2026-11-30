---
id: cmp.dropdown-menu
kind: component
name: Dropdown Menu
name_vi: Menu thả xuống
aliases:
- dropdown
- action menu
- overflow menu
- kebab menu
- more menu
- menu ba chấm
summary: Button that opens a short list of actions or options; overflow (⋯) for secondary actions.
summary_vi: Nút mở danh sách ngắn hành động/lựa chọn; menu ⋯ cho hành động phụ.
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
- menu
- action
use_when:
- 3–10 hành động phụ của một đối tượng
- chọn chế độ hiển thị, sắp xếp
avoid_when:
- chọn giá trị cho form → cmp.select
- hành động chính → nút hiện sẵn
related:
- cmp.popover
- cmp.context-menu
- cmp.button-group
anti_patterns:
- anti.hover-only-disclosure
tokens:
- shadow.3
- radius.md
- color.surface.overlay
a11y:
- trigger aria-haspopup=menu + aria-expanded
- item disabled vẫn đọc được
references:
- ref-000085
sources:
- title: Hidde de Vries — Dialogs, modals and popovers
  url: https://hidde.blog/dialog-modal-popover-differences/
  type: article
  accessed: '2026-11-28'
- title: Chrome for Developers — Dialog guide
  url: https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/dialog
  type: spec
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- trigger (button + chevron hoặc ⋯)
- panel
- 'item: icon (tuỳ chọn) · nhãn · phím tắt'
- divider
- item nguy hiểm ở cuối
variants:
- action menu
- overflow (⋯)
- with checkable items (menuitemcheckbox/radio)
- nested submenu (tối đa 1 cấp)
- split button menu
states:
- closed
- open
- item-hover
- item-focus
- item-disabled
behavior:
  role: menu/menuitem (hành động) — không dùng cho danh sách link điều hướng
  keyboard:
  - Enter/Space/↓ mở và focus item đầu
  - ↑↓ di chuyển, Home/End
  - gõ chữ cái để nhảy
  - Esc đóng, focus về trigger
native_equivalent:
  ios: Menu
  android: DropdownMenu
  windows: MenuFlyout
  macos: NSMenu / Menu
  html-css: popover=auto + anchor positioning
checklist:
- Tự lật khi chạm mép
- Hành động xoá tách bằng divider, màu danger + chữ
implementations:
  kit: <div id="save-menu" class="ui-menu" popover="" role="menu" aria-label="Tuỳ chọn lưu"> <button role="menuitem">Lưu và gửi duyệt</button><button role="menuitem">Lưu thành mẫu</button><hr><button role="menuitem">Lưu bản sao</button> </div>
---

# Dropdown Menu · Menu thả xuống

## Tổng quan

Nút mở danh sách ngắn hành động/lựa chọn; menu ⋯ cho hành động phụ.

## Khi nào dùng / không dùng

**Dùng khi**

- 3–10 hành động phụ của một đối tượng
- chọn chế độ hiển thị, sắp xếp

**Không dùng khi**

- chọn giá trị cho form → cmp.select
- hành động chính → nút hiện sẵn

## Giải phẫu & biến thể

**Giải phẫu:** trigger (button + chevron hoặc ⋯) · panel · item: icon (tuỳ chọn) · nhãn · phím tắt · divider · item nguy hiểm ở cuối

**Biến thể:**
- action menu
- overflow (⋯)
- with checkable items (menuitemcheckbox/radio)
- nested submenu (tối đa 1 cấp)
- split button menu

**Hành vi:** role `menu/menuitem (hành động) — không dùng cho danh sách link điều hướng`. Bàn phím: Enter/Space/↓ mở và focus item đầu; ↑↓ di chuyển, Home/End; gõ chữ cái để nhảy; Esc đóng, focus về trigger

## Theo nền tảng


**Tương đương native:** ios: `Menu`; android: `DropdownMenu`; windows: `MenuFlyout`; macos: `NSMenu / Menu`; html-css: `popover=auto + anchor positioning`

## Trạng thái

- `closed`
- `open`
- `item-hover`
- `item-focus`
- `item-disabled`

## Accessibility

- trigger aria-haspopup=menu + aria-expanded
- item disabled vẫn đọc được

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<div id="save-menu" class="ui-menu" popover="" role="menu" aria-label="Tuỳ chọn lưu"> <button role="menuitem">Lưu và gửi duyệt</button><button role="menuitem">Lưu thành mẫu</button><hr><button role="menuitem">Lưu bản sao</button> </div>
```

## Checklist

- [ ] Tự lật khi chạm mép
- [ ] Hành động xoá tách bằng divider, màu danger + chữ

## Reference tiêu biểu

- `ref-000085` — Samsung — thanh dính > 5 mục dùng menu tràn
