---
id: cmp.switch
kind: component
name: Switch
name_vi: Công tắc
aliases:
- toggle
- toggle switch
- nút gạt
summary: Binary on/off control that takes effect immediately.
summary_vi: Bật/tắt hai trạng thái, có hiệu lực ngay lập tức.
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
- settings
- selection
use_when:
- thiết lập có hiệu lực ngay (bật thông báo, chế độ tối)
avoid_when:
- giá trị chỉ áp dụng khi bấm Lưu → cmp.checkbox
related:
- cmp.checkbox
- ptn.settings
anti_patterns:
- anti.color-only-status
tokens:
- color.action.primary
- color.border.strong
- motion.duration.fast
platform_overrides:
  ios:
    notes:
    - đặt bên phải hàng List, label bên trái
  windows:
    notes:
    - ToggleSwitch có chữ Bật/Tắt bên cạnh
a11y:
- role=switch + aria-checked
- 'trạng thái không chỉ bằng màu: vị trí thumb + icon'
- label mô tả thứ được bật, không mô tả hành động
references:
- ref-000007
- ref-000017
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WAI-ARIA APG — Switch Pattern
  url: https://www.w3.org/WAI/ARIA/apg/patterns/switch/
  type: spec
  accessed: '2026-11-28'
  note: role switch + aria-checked; nhãn không đổi theo trạng thái.
maintainers:
- '@bynne2602'
anatomy:
- track
- thumb
- label
- icon trong thumb (tùy chọn)
variants:
- standard
- with icons
- with description
states:
- default
- hover
- focus-visible
- selected
- disabled
- loading
behavior:
  role: switch
  keyboard:
  - Space bật/tắt
native_equivalent:
  ios: Toggle
  android: Switch
  windows: ToggleSwitch
  macos: Toggle(.switch)
checklist:
- Có hiệu lực ngay
- Có loading nếu gọi server
- Thumb di chuyển ≤ 150ms
implementations:
  html-css: '<label class="switch"><input type="checkbox" role="switch"><span class="switch__track" aria-hidden="true"></span> Nhận thông báo</label>

    <style>.switch{display:inline-flex;gap:var(--space-3);align-items:center;cursor:pointer}.switch input{position:absolute;opacity:0}

    .switch__track{inline-size:44px;block-size:26px;border-radius:999px;background:var(--color-border-strong);position:relative;transition:background var(--motion-duration-fast)}

    .switch__track::after{content:"";position:absolute;inset:3px auto 3px 3px;inline-size:20px;border-radius:50%;background:#fff;transition:transform var(--motion-duration-fast) var(--motion-easing-standard)}

    .switch input:checked+.switch__track{background:var(--color-action-primary)}.switch input:checked+.switch__track::after{transform:translateX(18px)}

    .switch input:focus-visible+.switch__track{outline:2px solid var(--color-focus-ring);outline-offset:2px}</style>'
---

# Switch · Công tắc

## Tổng quan

Bật/tắt hai trạng thái, có hiệu lực ngay lập tức.

## Khi nào dùng / không dùng

**Dùng khi**

- thiết lập có hiệu lực ngay (bật thông báo, chế độ tối)

**Không dùng khi**

- giá trị chỉ áp dụng khi bấm Lưu → cmp.checkbox

## Giải phẫu & biến thể

**Giải phẫu:** track · thumb · label · icon trong thumb (tùy chọn)

**Biến thể:**
- standard
- with icons
- with description

**Hành vi:** role `switch`. Bàn phím: Space bật/tắt

## Theo nền tảng

- **iOS / iPadOS**: đặt bên phải hàng List, label bên trái
- **Windows**: ToggleSwitch có chữ Bật/Tắt bên cạnh

**Tương đương native:** ios: `Toggle`; android: `Switch`; windows: `ToggleSwitch`; macos: `Toggle(.switch)`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `selected`
- `disabled`
- `loading`

## Accessibility

- role=switch + aria-checked
- trạng thái không chỉ bằng màu: vị trí thumb + icon
- label mô tả thứ được bật, không mô tả hành động

## Code mẫu

**html-css**

```html
<label class="switch"><input type="checkbox" role="switch"><span class="switch__track" aria-hidden="true"></span> Nhận thông báo</label>
<style>.switch{display:inline-flex;gap:var(--space-3);align-items:center;cursor:pointer}.switch input{position:absolute;opacity:0}
.switch__track{inline-size:44px;block-size:26px;border-radius:999px;background:var(--color-border-strong);position:relative;transition:background var(--motion-duration-fast)}
.switch__track::after{content:"";position:absolute;inset:3px auto 3px 3px;inline-size:20px;border-radius:50%;background:#fff;transition:transform var(--motion-duration-fast) var(--motion-easing-standard)}
.switch input:checked+.switch__track{background:var(--color-action-primary)}.switch input:checked+.switch__track::after{transform:translateX(18px)}
.switch input:focus-visible+.switch__track{outline:2px solid var(--color-focus-ring);outline-offset:2px}</style>
```

## Checklist

- [ ] Có hiệu lực ngay
- [ ] Có loading nếu gọi server
- [ ] Thumb di chuyển ≤ 150ms

## Reference tiêu biểu

- `ref-000007` — Thư viện form: floating label, input đặc biệt
- `ref-000017` — Components: logo marquee, mega menu, theme switch
