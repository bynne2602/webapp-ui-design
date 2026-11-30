---
id: cmp.button-group
kind: component
name: Button Group / Split Button
name_vi: Nhóm nút / nút tách
aliases:
- split button
- button group
- nút đôi
summary: Related buttons joined visually; split button = default action + menu of alternatives.
summary_vi: Các nút liên quan ghép liền; nút tách = hành động mặc định + menu lựa chọn khác.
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
use_when:
- hành động có phương án mặc định rõ (Lưu ▾ Lưu nháp/Lưu và gửi)
- công cụ cùng nhóm trong toolbar
avoid_when:
- chọn 1 trong nhiều chế độ → cmp.segmented-control
related:
- cmp.button
- cmp.dropdown-menu
- cmp.segmented-control
anti_patterns:
- anti.multiple-primary-cta
tokens:
- radius.md
a11y:
- 'hai phần có tên riêng: “Lưu”, “Tuỳ chọn lưu khác”'
references:
- ref-000073
sources:
- title: Material 3 — Buttons
  url: https://m3.material.io/components/all-buttons
  type: guideline
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- nút chính
- divider
- nút mũi tên mở menu
variants:
- split
- attached group
- toolbar group
states:
- default
- hover
- focus-visible
- pressed
- disabled
- menu-open
behavior:
  role: group; phần mũi tên aria-haspopup=menu
checklist:
- Hành động mặc định là phổ biến nhất
implementations:
  kit: <span class="ui-btn-group"><button class="ui-btn ui-btn--primary">Lưu</button><button class="ui-btn ui-btn--primary ui-btn--icon" data-ui-menu="" popovertarget="save-menu" aria-haspopup="menu" aria-expanded="false" aria-label="Tuỳ chọn lưu khác"><svg class="ui-icon" aria-hidden="true"><use href="#i-chevron-down"></use></svg></button></span>
native_equivalent:
  android: SingleChoiceSegmentedButtonRow / Row các Button
  ios: ControlGroup / HStack
  html-css: div[role=group]
---

# Button Group / Split Button · Nhóm nút / nút tách

## Tổng quan

Các nút liên quan ghép liền; nút tách = hành động mặc định + menu lựa chọn khác.

## Khi nào dùng / không dùng

**Dùng khi**

- hành động có phương án mặc định rõ (Lưu ▾ Lưu nháp/Lưu và gửi)
- công cụ cùng nhóm trong toolbar

**Không dùng khi**

- chọn 1 trong nhiều chế độ → cmp.segmented-control

## Giải phẫu & biến thể

**Giải phẫu:** nút chính · divider · nút mũi tên mở menu

**Biến thể:**
- split
- attached group
- toolbar group

**Hành vi:** role `group; phần mũi tên aria-haspopup=menu`

## Theo nền tảng

**Tương đương native:** android: `SingleChoiceSegmentedButtonRow / Row các Button`; ios: `ControlGroup / HStack`; html-css: `div[role=group]`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `pressed`
- `disabled`
- `menu-open`

## Accessibility

- hai phần có tên riêng: “Lưu”, “Tuỳ chọn lưu khác”

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<span class="ui-btn-group"><button class="ui-btn ui-btn--primary">Lưu</button><button class="ui-btn ui-btn--primary ui-btn--icon" data-ui-menu="" popovertarget="save-menu" aria-haspopup="menu" aria-expanded="false" aria-label="Tuỳ chọn lưu khác"><svg class="ui-icon" aria-hidden="true"><use href="#i-chevron-down"></use></svg></button></span>
```

## Checklist

- [ ] Hành động mặc định là phổ biến nhất

## Reference tiêu biểu

- `ref-000073` — ArcBest — 3 nút ngang hàng (tra cứu, báo giá, sales) + thanh công cụ dính trái
