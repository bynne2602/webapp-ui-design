---
id: cmp.checkbox
kind: component
name: Checkbox
name_vi: Ô đánh dấu
aliases:
- check box
- tick box
- ô tích
summary: Toggle an option within a set or accept a statement; supports indeterminate for parent rows.
summary_vi: Chọn/bỏ một mục trong tập nhiều lựa chọn hoặc đồng ý một điều khoản; có trạng thái nửa chọn cho mục cha.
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
- form
- selection
use_when:
- chọn nhiều mục độc lập
- đồng ý điều khoản (giá trị áp dụng khi submit)
avoid_when:
- bật/tắt tức thì một thiết lập → cmp.switch
- chọn đúng một → radio
related:
- cmp.switch
- cmp.list
- cmp.data-table
anti_patterns:
- anti.color-only-status
- anti.tiny-touch-target
tokens:
- color.action.primary
- radius.sm
- size.target.min
platform_overrides:
  ios:
    notes:
    - 'iOS không có checkbox: dùng checkmark trong list (chọn nhiều) hoặc Toggle'
a11y:
- label bấm được (nằm trong <label>)
- nhóm dùng fieldset/legend
- vùng chạm gồm cả label
references:
- ref-000007
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WAI-ARIA APG — Checkbox Pattern
  url: https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/
  type: spec
  accessed: '2026-11-28'
  note: aria-checked true/false/mixed; Space đổi trạng thái; nhóm có nhãn.
maintainers:
- '@bynne2602'
anatomy:
- box
- check mark / dash
- label
- helper (tùy chọn)
variants:
- standalone
- group (fieldset + legend)
- indeterminate (mục cha)
states:
- default
- hover
- focus-visible
- selected
- indeterminate
- disabled
- error
behavior:
  role: checkbox
  keyboard:
  - Space bật/tắt
  focus: ring quanh box
native_equivalent:
  ios: Toggle(.checkbox) chỉ macOS; iOS dùng checkmark trong List
  android: Checkbox / TriStateCheckbox
  windows: CheckBox
  macos: Toggle(.checkbox)
checklist:
- Label bấm được
- Có indeterminate nếu có mục cha
implementations:
  html-css: '<label class="check"><input type="checkbox" name="vat"> Xuất hoá đơn VAT</label>

    <style>.check{display:flex;align-items:center;gap:var(--space-3);min-height:var(--size-target-touch);cursor:pointer}

    .check input{inline-size:var(--size-target-min);block-size:var(--size-target-min);margin:0;accent-color:var(--color-action-primary)}

    .check input:focus-visible{outline:var(--focus-width) solid var(--color-focus-ring);outline-offset:2px}</style>'
---

# Checkbox · Ô đánh dấu

## Tổng quan

Chọn/bỏ một mục trong tập nhiều lựa chọn hoặc đồng ý một điều khoản; có trạng thái nửa chọn cho mục cha.

## Khi nào dùng / không dùng

**Dùng khi**

- chọn nhiều mục độc lập
- đồng ý điều khoản (giá trị áp dụng khi submit)

**Không dùng khi**

- bật/tắt tức thì một thiết lập → cmp.switch
- chọn đúng một → radio

## Giải phẫu & biến thể

**Giải phẫu:** box · check mark / dash · label · helper (tùy chọn)

**Biến thể:**
- standalone
- group (fieldset + legend)
- indeterminate (mục cha)

**Hành vi:** role `checkbox`. Bàn phím: Space bật/tắt. Focus: ring quanh box

## Theo nền tảng

- **iOS / iPadOS**: iOS không có checkbox: dùng checkmark trong list (chọn nhiều) hoặc Toggle

**Tương đương native:** ios: `Toggle(.checkbox) chỉ macOS; iOS dùng checkmark trong List`; android: `Checkbox / TriStateCheckbox`; windows: `CheckBox`; macos: `Toggle(.checkbox)`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `selected`
- `indeterminate`
- `disabled`
- `error`

## Accessibility

- label bấm được (nằm trong <label>)
- nhóm dùng fieldset/legend
- vùng chạm gồm cả label

## Code mẫu

**html-css**

```html
<label class="check"><input type="checkbox" name="vat"> Xuất hoá đơn VAT</label>
<style>.check{display:flex;align-items:center;gap:var(--space-3);min-height:var(--size-target-touch);cursor:pointer}
.check input{inline-size:var(--size-target-min);block-size:var(--size-target-min);margin:0;accent-color:var(--color-action-primary)}
.check input:focus-visible{outline:var(--focus-width) solid var(--color-focus-ring);outline-offset:2px}</style>
```

## Checklist

- [ ] Label bấm được
- [ ] Có indeterminate nếu có mục cha

## Reference tiêu biểu

- `ref-000007` — Thư viện form: floating label, input đặc biệt
