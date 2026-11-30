---
id: cmp.list
kind: component
name: List
name_vi: Danh sách
aliases:
- list view
- table view (iOS)
- list item
- hàng danh sách
summary: Vertical rows of homogeneous items with optional leading media, supporting text and trailing actions.
summary_vi: Các hàng dọc cùng loại, có media đầu dòng, chữ phụ và hành động cuối dòng.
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
- data
- core
- mobile
use_when:
- danh bạ, cài đặt, tin nhắn, giao dịch
avoid_when:
- cần so sánh nhiều thuộc tính → cmp.data-table
related:
- int.swipe-actions
- cmp.data-table
- ptn.empty-state
- ptn.pull-to-refresh
- lay.master-detail
anti_patterns:
- anti.infinite-spinner
tokens:
- space.4
- color.border.subtle
platform_overrides:
  ios:
    notes:
    - insetGrouped cho cài đặt; chevron cho hàng mở màn mới
    - hàng tối thiểu 44pt
  android:
    notes:
    - ListItem 56/72/88dp cho 1/2/3 dòng
a11y:
- <ul>/<ol> ngữ nghĩa
- hành động vuốt phải có cách thay thế (menu)
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Lists
  url: https://m3.material.io/components/lists/overview
  type: guideline
  accessed: '2026-11-28'
  note: Trang component list của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- row
- leading (avatar/icon/checkbox)
- headline
- supporting text
- trailing (meta, chevron, switch)
- divider
- section header
variants:
- 1/2/3 dòng
- grouped / inset (iOS)
- selectable
- swipeable (int.swipe-actions)
- sticky section header
states:
- default
- hover
- focus-visible
- pressed
- selected
- disabled
- empty
- loading
behavior:
  role: list / listbox (khi chọn được)
  keyboard:
  - ↑↓ giữa hàng (listbox)
  - Enter mở
native_equivalent:
  ios: List / UITableView (insetGrouped)
  android: LazyColumn + ListItem
  windows: ListView
  macos: List / NSTableView
checklist:
- Có trạng thái rỗng
- Hàng ≥ 44px trên touch
implementations:
  html-css: '<ul class="list" role="list"><li><a href="/don/1023"><span>Đơn #1023 · 3 sản phẩm</span><span class="num">450.000 ₫</span></a></li></ul>

    <style>.list{list-style:none;padding:0}.list a{display:flex;justify-content:space-between;gap:var(--space-4);min-height:var(--size-target-touch);align-items:center;padding:var(--space-3) var(--space-4);border-bottom:var(--border-width-thin) solid var(--color-border-subtle);color:inherit;text-decoration:none}

    .list a:hover{background:var(--color-surface-sunken)}.list a:focus-visible{outline:var(--focus-width) solid var(--color-focus-ring);outline-offset:-2px}</style>'
---

# List · Danh sách

## Tổng quan

Các hàng dọc cùng loại, có media đầu dòng, chữ phụ và hành động cuối dòng.

## Khi nào dùng / không dùng

**Dùng khi**

- danh bạ, cài đặt, tin nhắn, giao dịch

**Không dùng khi**

- cần so sánh nhiều thuộc tính → cmp.data-table

## Giải phẫu & biến thể

**Giải phẫu:** row · leading (avatar/icon/checkbox) · headline · supporting text · trailing (meta, chevron, switch) · divider · section header

**Biến thể:**
- 1/2/3 dòng
- grouped / inset (iOS)
- selectable
- swipeable (int.swipe-actions)
- sticky section header

**Hành vi:** role `list / listbox (khi chọn được)`. Bàn phím: ↑↓ giữa hàng (listbox); Enter mở

## Theo nền tảng

- **iOS / iPadOS**: insetGrouped cho cài đặt; chevron cho hàng mở màn mới; hàng tối thiểu 44pt
- **Android**: ListItem 56/72/88dp cho 1/2/3 dòng

**Tương đương native:** ios: `List / UITableView (insetGrouped)`; android: `LazyColumn + ListItem`; windows: `ListView`; macos: `List / NSTableView`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `pressed`
- `selected`
- `disabled`
- `empty`
- `loading`

## Accessibility

- <ul>/<ol> ngữ nghĩa
- hành động vuốt phải có cách thay thế (menu)

## Code mẫu

**html-css**

```html
<ul class="list" role="list"><li><a href="/don/1023"><span>Đơn #1023 · 3 sản phẩm</span><span class="num">450.000 ₫</span></a></li></ul>
<style>.list{list-style:none;padding:0}.list a{display:flex;justify-content:space-between;gap:var(--space-4);min-height:var(--size-target-touch);align-items:center;padding:var(--space-3) var(--space-4);border-bottom:var(--border-width-thin) solid var(--color-border-subtle);color:inherit;text-decoration:none}
.list a:hover{background:var(--color-surface-sunken)}.list a:focus-visible{outline:var(--focus-width) solid var(--color-focus-ring);outline-offset:-2px}</style>
```

## Checklist

- [ ] Có trạng thái rỗng
- [ ] Hàng ≥ 44px trên touch

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.list --all`.
