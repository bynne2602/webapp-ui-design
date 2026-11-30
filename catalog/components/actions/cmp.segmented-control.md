---
id: cmp.segmented-control
kind: component
name: Segmented Control
name_vi: Nút phân đoạn
aliases:
- segmented button
- toggle group
- nhóm nút chọn
summary: 2–5 mutually exclusive options shown as a joined button group; switches views or filters in place.
summary_vi: 2–5 lựa chọn loại trừ nhau hiển thị thành nhóm nút liền; đổi chế độ xem hoặc bộ lọc tại chỗ.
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
- selection
- filter
use_when:
- chuyển chế độ xem (ngày/tuần/tháng, lưới/danh sách)
- bộ lọc ít lựa chọn luôn hiển thị
avoid_when:
- '> 5 lựa chọn → cmp.select hoặc cmp.tabs'
- điều hướng giữa các trang nội dung khác nhau → cmp.tabs
related:
- cmp.tabs
- cmp.button
- cmp.select
anti_patterns:
- anti.color-only-status
tokens:
- radius.md
- color.action.primary
- color.surface.sunken
platform_overrides:
  ios:
    notes:
    - đặt dưới navigation bar hoặc trong toolbar; tối đa ~5 segment trên iPhone
  android:
    notes:
    - Material 3 segmented button có viền, dấu check ở segment đã chọn
a11y:
- 'trạng thái chọn không chỉ bằng màu: thêm nền/viền/check'
- role radio + aria-checked
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Apple HIG — Segmented controls
  url: https://developer.apple.com/design/human-interface-guidelines/segmented-controls
  type: guideline
  accessed: '2026-11-28'
  note: Trang hướng dẫn segmented control của Apple (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- track
- segment
- label/icon
- selected indicator
variants:
- single-select
- multi-select (Material segmented button)
states:
- default
- hover
- focus-visible
- selected
- disabled
behavior:
  role: radiogroup (single) / group of toggle buttons (multi)
  keyboard:
  - mũi tên trái/phải chuyển lựa chọn
  - Tab vào/ra nhóm
native_equivalent:
  ios: Picker(.segmented)
  android: SingleChoiceSegmentedButtonRow
  windows: SegmentedControl / RadioButtons
  macos: Picker(.segmented)
checklist:
- ≤ 5 segment
- Nhãn ngắn bằng nhau
- Đổi ngay, không cần nút Áp dụng
implementations:
  html-css: '<div class="seg" role="radiogroup" aria-label="Chế độ xem"><label><input type="radio" name="v" checked>Danh sách</label><label><input type="radio" name="v">Lưới</label><label><input type="radio" name="v">Bản đồ</label></div>

    <style>.seg{display:inline-flex;padding:var(--space-1);border-radius:var(--radius-md);background:var(--color-surface-sunken)}

    .seg label{position:relative;padding:var(--space-2) var(--space-4);min-height:var(--size-target-min);border-radius:var(--radius-sm);cursor:pointer}

    .seg input{position:absolute;opacity:0;inset:0}.seg label:has(:checked){background:var(--color-surface-raised);box-shadow:var(--shadow-1)}.seg label:has(:focus-visible){outline:var(--focus-width) solid var(--color-focus-ring)}</style>'
---

# Segmented Control · Nút phân đoạn

## Tổng quan

2–5 lựa chọn loại trừ nhau hiển thị thành nhóm nút liền; đổi chế độ xem hoặc bộ lọc tại chỗ.

## Khi nào dùng / không dùng

**Dùng khi**

- chuyển chế độ xem (ngày/tuần/tháng, lưới/danh sách)
- bộ lọc ít lựa chọn luôn hiển thị

**Không dùng khi**

- > 5 lựa chọn → cmp.select hoặc cmp.tabs
- điều hướng giữa các trang nội dung khác nhau → cmp.tabs

## Giải phẫu & biến thể

**Giải phẫu:** track · segment · label/icon · selected indicator

**Biến thể:**
- single-select
- multi-select (Material segmented button)

**Hành vi:** role `radiogroup (single) / group of toggle buttons (multi)`. Bàn phím: mũi tên trái/phải chuyển lựa chọn; Tab vào/ra nhóm

## Theo nền tảng

- **iOS / iPadOS**: đặt dưới navigation bar hoặc trong toolbar; tối đa ~5 segment trên iPhone
- **Android**: Material 3 segmented button có viền, dấu check ở segment đã chọn

**Tương đương native:** ios: `Picker(.segmented)`; android: `SingleChoiceSegmentedButtonRow`; windows: `SegmentedControl / RadioButtons`; macos: `Picker(.segmented)`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `selected`
- `disabled`

## Accessibility

- trạng thái chọn không chỉ bằng màu: thêm nền/viền/check
- role radio + aria-checked

## Code mẫu

**html-css**

```html
<div class="seg" role="radiogroup" aria-label="Chế độ xem"><label><input type="radio" name="v" checked>Danh sách</label><label><input type="radio" name="v">Lưới</label><label><input type="radio" name="v">Bản đồ</label></div>
<style>.seg{display:inline-flex;padding:var(--space-1);border-radius:var(--radius-md);background:var(--color-surface-sunken)}
.seg label{position:relative;padding:var(--space-2) var(--space-4);min-height:var(--size-target-min);border-radius:var(--radius-sm);cursor:pointer}
.seg input{position:absolute;opacity:0;inset:0}.seg label:has(:checked){background:var(--color-surface-raised);box-shadow:var(--shadow-1)}.seg label:has(:focus-visible){outline:var(--focus-width) solid var(--color-focus-ring)}</style>
```

## Checklist

- [ ] ≤ 5 segment
- [ ] Nhãn ngắn bằng nhau
- [ ] Đổi ngay, không cần nút Áp dụng

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.segmented-control --all`.
