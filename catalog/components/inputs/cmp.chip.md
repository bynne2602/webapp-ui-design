---
id: cmp.chip
kind: component
name: Chip
name_vi: Chip lọc / nhãn chọn
aliases:
- filter chip
- choice chip
- input chip
- tag input
- pill filter
summary: Compact selectable token for filters, choices or entered values.
summary_vi: Phần tử gọn chọn được, dùng cho bộ lọc, lựa chọn hoặc giá trị đã nhập.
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
- input
- filter
use_when:
- bộ lọc nhanh trên danh sách
- chọn nhiều từ ít lựa chọn
- email/tag đã nhập
avoid_when:
- trạng thái chỉ hiển thị → cmp.badge
- '> 10 lựa chọn → cmp.select'
related:
- cmp.badge
- ptn.search-filter
- cmp.segmented-control
anti_patterns:
- anti.color-only-status
- anti.tiny-touch-target
tokens:
- radius.pill
- color.action.secondary
a11y:
- chọn có ✓ không chỉ màu
- cao ≥ 32px (vùng chạm 44px trên touch)
references:
- ref-000035
- ref-000062
sources:
- title: Material 3 — Chips
  url: https://m3.material.io/components/chips/overview
  type: guideline
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- container pill
- icon/✓ khi chọn
- nhãn
- nút xoá (input chip)
variants:
- filter (toggle)
- choice (single)
- input (có ×)
- suggestion
states:
- default
- hover
- focus-visible
- selected
- disabled
behavior:
  role: 'filter: button aria-pressed; choice: radio trong radiogroup'
  keyboard:
  - Space chọn
  - Backspace xoá input chip
native_equivalent:
  android: FilterChip / InputChip
  ios: (tự dựng) Toggle style
  html-css: button[aria-pressed]
checklist:
- Có “Xoá lọc”
- Cuộn ngang trên phone có gợi ý tràn
implementations:
  kit: <div class="ui-chips ui-chips--scroll" role="group" aria-label="Lọc món"> <button class="ui-chip" aria-pressed="true"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-leaf"></use></svg> Món chay</button> <button class="ui-chip" aria-pressed="false"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-flame"></use></svg> Cay</button> <button class="ui-chip" aria-pressed="false">Không gluten</button> <button class="ui-chip" aria-pressed="false">Dưới 100.000 ₫</button> <button class="ui-chip" aria-pressed="false">Món mới</button> </div>
---

# Chip · Chip lọc / nhãn chọn

## Tổng quan

Phần tử gọn chọn được, dùng cho bộ lọc, lựa chọn hoặc giá trị đã nhập.

## Khi nào dùng / không dùng

**Dùng khi**

- bộ lọc nhanh trên danh sách
- chọn nhiều từ ít lựa chọn
- email/tag đã nhập

**Không dùng khi**

- trạng thái chỉ hiển thị → cmp.badge
- > 10 lựa chọn → cmp.select

## Giải phẫu & biến thể

**Giải phẫu:** container pill · icon/✓ khi chọn · nhãn · nút xoá (input chip)

**Biến thể:**
- filter (toggle)
- choice (single)
- input (có ×)
- suggestion

**Hành vi:** role `filter: button aria-pressed; choice: radio trong radiogroup`. Bàn phím: Space chọn; Backspace xoá input chip

## Theo nền tảng


**Tương đương native:** android: `FilterChip / InputChip`; ios: `(tự dựng) Toggle style`; html-css: `button[aria-pressed]`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `selected`
- `disabled`

## Accessibility

- chọn có ✓ không chỉ màu
- cao ≥ 32px (vùng chạm 44px trên touch)

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<div class="ui-chips ui-chips--scroll" role="group" aria-label="Lọc món"> <button class="ui-chip" aria-pressed="true"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-leaf"></use></svg> Món chay</button> <button class="ui-chip" aria-pressed="false"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-flame"></use></svg> Cay</button> <button class="ui-chip" aria-pressed="false">Không gluten</button> <button class="ui-chip" aria-pressed="false">Dưới 100.000 ₫</button> <button class="ui-chip" aria-pressed="false">Món mới</button> </div>
```

## Checklist

- [ ] Có “Xoá lọc”
- [ ] Cuộn ngang trên phone có gợi ý tràn

## Reference tiêu biểu

- `ref-000035` — Rebel Cheese — lọc sản phẩm theo kết cấu và hương vị
- `ref-000062` — Boombox Boxing — lịch lớp lọc theo ngày, HLV, phòng, loại
