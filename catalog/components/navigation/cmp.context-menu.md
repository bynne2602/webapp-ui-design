---
id: cmp.context-menu
kind: component
name: Context Menu
name_vi: Menu ngữ cảnh
aliases:
- right-click menu
- long-press menu
- menu chuột phải
summary: Menu of actions for the item under the pointer, opened by right-click, long-press or the Menu key.
summary_vi: Menu hành động cho đối tượng dưới con trỏ, mở bằng chuột phải, nhấn giữ hoặc phím Menu.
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
- pointer
- touch
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- menu
- desktop
- power-user
use_when:
- 'app năng suất: file, dòng bảng, khối editor'
- lối tắt cho hành động đã có ở nơi khác
avoid_when:
- là nơi DUY NHẤT chứa hành động (không ai biết để chuột phải)
- website marketing
related:
- cmp.dropdown-menu
- int.long-press
- int.keyboard-shortcuts
anti_patterns:
- anti.gesture-only-action
tokens:
- shadow.3
- radius.md
a11y:
- mọi hành động cũng có ở nút/menu hiện sẵn
- mở được bằng bàn phím
sources:
- title: webapp-ui-design — ghi chú nghiên cứu 11/2026
  url: own:docs/research/navigation-sticky-footer.md
  type: own
  accessed: '2026-11-28'
- title: Microsoft Learn — Menus and context menus
  url: https://learn.microsoft.com/en-us/windows/apps/design/controls/menus-and-context-menus
  type: guideline
  accessed: '2026-11-28'
  note: Menu cho nút chuyên hiện lệnh; context menu cho phần tử có vai trò khác; lệnh chung dùng flyout.
maintainers:
- '@bynne2602'
anatomy:
- panel tại vị trí con trỏ
- nhóm hành động
- phím tắt căn phải
- submenu (≤ 1 cấp)
variants:
- desktop right-click
- touch long-press + preview (iOS)
- Shift+F10 / phím Menu
states:
- closed
- open
- item-focus
- item-disabled
behavior:
  role: menu
  keyboard:
  - Shift+F10 hoặc phím Menu mở cho phần tử đang focus
  - ↑↓, →/← submenu, Esc đóng
native_equivalent:
  ios: .contextMenu
  android: long-press DropdownMenu
  windows: ContextFlyout
  macos: contextMenu / NSMenu
  html-css: contextmenu event + popover
checklist:
- Có lối thay thế không cần chuột phải
- Không đè menu trình duyệt trên văn bản thường
implementations:
  kit: <div class="file" tabindex="0" data-ui-contextmenu="ctx-menu" aria-label="Báo cáo quý 3, bấm chuột phải hoặc Shift+F10 để mở thao tác"><span><svg class="ui-icon" aria-hidden="true"><use href="#i-calendar"></use></svg></span><span>Báo cáo quý 3.xlsx<small>Chuột phải hoặc Shift+F10</small></span></div>
---

# Context Menu · Menu ngữ cảnh

## Tổng quan

Menu hành động cho đối tượng dưới con trỏ, mở bằng chuột phải, nhấn giữ hoặc phím Menu.

## Khi nào dùng / không dùng

**Dùng khi**

- app năng suất: file, dòng bảng, khối editor
- lối tắt cho hành động đã có ở nơi khác

**Không dùng khi**

- là nơi DUY NHẤT chứa hành động (không ai biết để chuột phải)
- website marketing

## Giải phẫu & biến thể

**Giải phẫu:** panel tại vị trí con trỏ · nhóm hành động · phím tắt căn phải · submenu (≤ 1 cấp)

**Biến thể:**
- desktop right-click
- touch long-press + preview (iOS)
- Shift+F10 / phím Menu

**Hành vi:** role `menu`. Bàn phím: Shift+F10 hoặc phím Menu mở cho phần tử đang focus; ↑↓, →/← submenu, Esc đóng

## Theo nền tảng


**Tương đương native:** ios: `.contextMenu`; android: `long-press DropdownMenu`; windows: `ContextFlyout`; macos: `contextMenu / NSMenu`; html-css: `contextmenu event + popover`

## Trạng thái

- `closed`
- `open`
- `item-focus`
- `item-disabled`

## Accessibility

- mọi hành động cũng có ở nút/menu hiện sẵn
- mở được bằng bàn phím

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<div class="file" tabindex="0" data-ui-contextmenu="ctx-menu" aria-label="Báo cáo quý 3, bấm chuột phải hoặc Shift+F10 để mở thao tác"><span><svg class="ui-icon" aria-hidden="true"><use href="#i-calendar"></use></svg></span><span>Báo cáo quý 3.xlsx<small>Chuột phải hoặc Shift+F10</small></span></div>
```

## Checklist

- [ ] Có lối thay thế không cần chuột phải
- [ ] Không đè menu trình duyệt trên văn bản thường

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.context-menu --all`.
