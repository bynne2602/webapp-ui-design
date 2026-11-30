---
id: cmp.select
kind: component
name: Select
name_vi: Danh sách chọn
aliases:
- dropdown
- combobox
- picker
- menu chọn
summary: Pick one (or several) values from a list; becomes a combobox with search when the list is long.
summary_vi: Chọn một (hoặc nhiều) giá trị từ danh sách; thành combobox có tìm kiếm khi danh sách dài.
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
- 5–15 lựa chọn cố định
- danh sách dài (tỉnh/thành) → combobox có tìm
avoid_when:
- ≤ 4 lựa chọn → radio hoặc cmp.segmented-control (thấy hết, ít thao tác hơn)
related:
- cmp.text-field
- cmp.segmented-control
- cmp.popover
- cmp.sheet
anti_patterns:
- anti.placeholder-as-label
tokens:
- input.border
- input.radius
- shadow.2
platform_overrides:
  ios:
    notes:
    - 'iPhone: danh sách dài mở màn hình chọn riêng (push) thay vì menu nổi'
  web:
    notes:
    - 'ưu tiên <select> native trên mobile web: picker hệ thống dễ dùng hơn custom'
form_factor_overrides:
  phone:
    notes:
    - danh sách > 7 mục mở dạng bottom sheet có ô tìm
a11y:
- theo mẫu ARIA combobox (APG)
- option được chọn có aria-selected
references:
- ref-000007
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: GOV.UK Design System — Select
  url: https://design-system.service.gov.uk/components/select/
  type: guideline
  accessed: '2026-11-28'
  note: Select là phương án cuối; ưu tiên hỏi để giảm lựa chọn; không chọn sẵn đáp án.
maintainers:
- '@bynne2602'
anatomy:
- label
- trigger (giá trị hiện tại + chevron)
- listbox
- option
- search input (combobox)
- helper/error
variants:
- native select
- custom listbox
- combobox (autocomplete)
- multi-select với chip
states:
- default
- hover
- focus-visible
- open
- disabled
- error
behavior:
  role: combobox + listbox
  keyboard:
  - Alt+↓ / Enter mở
  - ↑↓ di chuyển
  - Enter chọn
  - Esc đóng
  - gõ ký tự để nhảy
  focus: focus ở trigger; aria-activedescendant cho option
native_equivalent:
  ios: Picker (.menu) / Menu
  android: ExposedDropdownMenuBox
  windows: ComboBox
  macos: Picker (.menu) / NSPopUpButton
checklist:
- ≤ 4 lựa chọn thì dùng radio
- Có tìm khi > 15 mục
- Esc đóng, focus về trigger
implementations:
  html-css: '<label class="field">Tỉnh/thành<select name="city" autocomplete="address-level1"><option>Hà Nội</option><option>TP. Hồ Chí Minh</option><option>Đà Nẵng</option></select></label>

    <style>.field{display:grid;gap:var(--space-1)}.field select{min-height:var(--size-target-touch);padding-inline:var(--space-3);border:var(--border-width-thin) solid var(--color-border-default);border-radius:var(--radius-md);background:var(--color-surface-default);color:var(--color-text-default)}</style>'
---

# Select · Danh sách chọn

## Tổng quan

Chọn một (hoặc nhiều) giá trị từ danh sách; thành combobox có tìm kiếm khi danh sách dài.

## Khi nào dùng / không dùng

**Dùng khi**

- 5–15 lựa chọn cố định
- danh sách dài (tỉnh/thành) → combobox có tìm

**Không dùng khi**

- ≤ 4 lựa chọn → radio hoặc cmp.segmented-control (thấy hết, ít thao tác hơn)

## Giải phẫu & biến thể

**Giải phẫu:** label · trigger (giá trị hiện tại + chevron) · listbox · option · search input (combobox) · helper/error

**Biến thể:**
- native select
- custom listbox
- combobox (autocomplete)
- multi-select với chip

**Hành vi:** role `combobox + listbox`. Bàn phím: Alt+↓ / Enter mở; ↑↓ di chuyển; Enter chọn; Esc đóng; gõ ký tự để nhảy. Focus: focus ở trigger; aria-activedescendant cho option

## Theo nền tảng

- **iOS / iPadOS**: iPhone: danh sách dài mở màn hình chọn riêng (push) thay vì menu nổi
- **Web**: ưu tiên <select> native trên mobile web: picker hệ thống dễ dùng hơn custom
- **phone**: danh sách > 7 mục mở dạng bottom sheet có ô tìm

**Tương đương native:** ios: `Picker (.menu) / Menu`; android: `ExposedDropdownMenuBox`; windows: `ComboBox`; macos: `Picker (.menu) / NSPopUpButton`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `open`
- `disabled`
- `error`

## Accessibility

- theo mẫu ARIA combobox (APG)
- option được chọn có aria-selected

## Code mẫu

**html-css**

```html
<label class="field">Tỉnh/thành<select name="city" autocomplete="address-level1"><option>Hà Nội</option><option>TP. Hồ Chí Minh</option><option>Đà Nẵng</option></select></label>
<style>.field{display:grid;gap:var(--space-1)}.field select{min-height:var(--size-target-touch);padding-inline:var(--space-3);border:var(--border-width-thin) solid var(--color-border-default);border-radius:var(--radius-md);background:var(--color-surface-default);color:var(--color-text-default)}</style>
```

## Checklist

- [ ] ≤ 4 lựa chọn thì dùng radio
- [ ] Có tìm khi > 15 mục
- [ ] Esc đóng, focus về trigger

## Reference tiêu biểu

- `ref-000007` — Thư viện form: floating label, input đặc biệt
