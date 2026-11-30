---
id: cmp.text-field
kind: component
name: Text Field
name_vi: Ô nhập văn bản
aliases:
- input
- text input
- textbox
- ô nhập
- textarea
summary: Single- or multi-line text input with persistent label, helper text and inline validation.
summary_vi: Ô nhập một hoặc nhiều dòng, có label luôn hiển thị, helper text và báo lỗi ngay tại chỗ.
status: stable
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
- core
use_when:
- 'nhập dữ liệu tự do: tên, email, ghi chú'
avoid_when:
- lựa chọn trong tập cố định → cmp.select / radio
- ngày giờ → cmp.date-picker
related:
- ptn.form-validation
- cmp.select
- cmp.search-field
- cmp.otp-input
- fnd.vietnamese-typography
anti_patterns:
- anti.placeholder-as-label
- anti.disabled-zoom
tokens:
- input.bg
- input.border
- input.radius
- input.height
- color.status.danger
platform_overrides:
  ios:
    notes:
    - đặt keyboardType/textContentType đúng (emailAddress, oneTimeCode, telephoneNumber) để bật AutoFill
  android:
    notes:
    - Material 3 label nổi lên viền khi focus; đặt KeyboardOptions + autofill hints
  web:
    notes:
    - dùng type, inputmode, autocomplete đúng (email, tel, one-time-code) — bàn phím mobile và trình quản lý mật khẩu dựa vào đó
form_factor_overrides:
  phone:
    notes:
    - font-size ≥ 16px để iOS Safari không tự zoom
    - một cột, label trên ô
a11y:
- <label for> hoặc aria-labelledby bắt buộc
- lỗi liên kết bằng aria-describedby + aria-invalid=true
- viền ô ≥ 3:1 với nền (1.4.11)
references:
- ref-000007
- ref-000008
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: GOV.UK Design System — Text input
  url: https://design-system.service.gov.uk/components/text-input/
  type: guideline
  accessed: '2026-11-28'
  note: Nhãn luôn hiện, không thay bằng placeholder; không dùng maxlength cắt âm thầm; không chặn dán.
maintainers:
- '@bynne2602'
anatomy:
- label
- container
- input
- placeholder (ví dụ, không thay label)
- prefix/suffix (₫, @, icon)
- helper text
- error text
- character counter
variants:
- outlined
- filled
- textarea (multi-line)
- password (nút hiện/ẩn)
- with prefix/suffix
sizes:
- name: md
  height: 40px
- name: lg
  height: 48px (mobile)
states:
- default
- hover
- focus-visible
- disabled
- read-only
- error
- success
behavior:
  role: textbox
  keyboard:
  - Tab vào ô
  - Enter submit form (single-line)
  focus: viền đậm + ring
content_rules:
- label ngắn, ở trên ô
- 'placeholder là ví dụ định dạng: “vd: 0912 345 678”'
- 'lỗi nói cách sửa: “Email thiếu @”'
native_equivalent:
  ios: TextField / SecureField
  android: OutlinedTextField / TextField
  windows: TextBox / PasswordBox
  macos: TextField
checklist:
- Label luôn hiển thị
- Có autocomplete đúng
- Lỗi có chữ, không chỉ màu
- 16px trên mobile
implementations:
  html-css: "<div class=\"field\">\n  <label for=\"email\">Email</label>\n  <input id=\"email\" type=\"email\" autocomplete=\"email\" inputmode=\"email\" aria-describedby=\"email-help\" placeholder=\"vd: ten@congty.vn\">\n  <p id=\"email-help\" class=\"field__help\">Dùng để đăng nhập và nhận hóa đơn.</p>\n</div>\n<style>.field{display:grid;gap:var(--space-1)}.field label{font-weight:var(--font-weight-medium)}\n.field input{min-height:var(--input-height);padding:0 var(--space-3);border:1px solid var(--input-border);border-radius:var(--input-radius);background:var(--input-bg);font-size:max(16px,var(--font-size-md))}\n.field input:focus-visible{outline:2px solid var(--color-focus-ring);outline-offset:1px}\n.field input[aria-invalid=true]{border-color:var(--color-status-danger)}.field__help{color:var(--color-text-muted);font-size:var(--font-size-sm)}</style>"
  swiftui: "TextField(\"Email\", text: $email)\n    .textContentType(.emailAddress)\n    .keyboardType(.emailAddress)\n    .textInputAutocapitalization(.never)"
---

# Text Field · Ô nhập văn bản

## Tổng quan

Ô nhập một hoặc nhiều dòng, có label luôn hiển thị, helper text và báo lỗi ngay tại chỗ.

## Khi nào dùng / không dùng

**Dùng khi**

- nhập dữ liệu tự do: tên, email, ghi chú

**Không dùng khi**

- lựa chọn trong tập cố định → cmp.select / radio
- ngày giờ → cmp.date-picker

## Giải phẫu & biến thể

**Giải phẫu:** label · container · input · placeholder (ví dụ, không thay label) · prefix/suffix (₫, @, icon) · helper text · error text · character counter

**Biến thể:**
- outlined
- filled
- textarea (multi-line)
- password (nút hiện/ẩn)
- with prefix/suffix

**Kích thước:** md 40px, lg 48px (mobile)

**Nội dung:**
- label ngắn, ở trên ô
- placeholder là ví dụ định dạng: “vd: 0912 345 678”
- lỗi nói cách sửa: “Email thiếu @”

**Hành vi:** role `textbox`. Bàn phím: Tab vào ô; Enter submit form (single-line). Focus: viền đậm + ring

## Theo nền tảng

- **iOS / iPadOS**: đặt keyboardType/textContentType đúng (emailAddress, oneTimeCode, telephoneNumber) để bật AutoFill
- **Android**: Material 3 label nổi lên viền khi focus; đặt KeyboardOptions + autofill hints
- **Web**: dùng type, inputmode, autocomplete đúng (email, tel, one-time-code) — bàn phím mobile và trình quản lý mật khẩu dựa vào đó
- **phone**: font-size ≥ 16px để iOS Safari không tự zoom; một cột, label trên ô

**Tương đương native:** ios: `TextField / SecureField`; android: `OutlinedTextField / TextField`; windows: `TextBox / PasswordBox`; macos: `TextField`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `disabled`
- `read-only` — không có viền nhập, vẫn chọn/copy được
- `error` — viền + icon + chữ lỗi bên dưới (không chỉ đổi màu); nêu cách sửa
- `success`

## Accessibility

- <label for> hoặc aria-labelledby bắt buộc
- lỗi liên kết bằng aria-describedby + aria-invalid=true
- viền ô ≥ 3:1 với nền (1.4.11)

## Code mẫu

**html-css**

```html
<div class="field">
  <label for="email">Email</label>
  <input id="email" type="email" autocomplete="email" inputmode="email" aria-describedby="email-help" placeholder="vd: ten@congty.vn">
  <p id="email-help" class="field__help">Dùng để đăng nhập và nhận hóa đơn.</p>
</div>
<style>.field{display:grid;gap:var(--space-1)}.field label{font-weight:var(--font-weight-medium)}
.field input{min-height:var(--input-height);padding:0 var(--space-3);border:1px solid var(--input-border);border-radius:var(--input-radius);background:var(--input-bg);font-size:max(16px,var(--font-size-md))}
.field input:focus-visible{outline:2px solid var(--color-focus-ring);outline-offset:1px}
.field input[aria-invalid=true]{border-color:var(--color-status-danger)}.field__help{color:var(--color-text-muted);font-size:var(--font-size-sm)}</style>
```

**swiftui**

```swift
TextField("Email", text: $email)
    .textContentType(.emailAddress)
    .keyboardType(.emailAddress)
    .textInputAutocapitalization(.never)
```

## Checklist

- [ ] Label luôn hiển thị
- [ ] Có autocomplete đúng
- [ ] Lỗi có chữ, không chỉ màu
- [ ] 16px trên mobile

## Reference tiêu biểu

- `ref-000007` — Thư viện form: floating label, input đặc biệt
- `ref-000008` — Thư viện form, mobile
