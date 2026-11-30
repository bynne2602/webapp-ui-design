---
id: cmp.otp-input
kind: component
name: OTP Input
name_vi: Ô nhập mã OTP
aliases:
- one-time code
- verification code
- pin input
- mã xác thực
summary: Enter a short one-time code; supports paste and SMS autofill.
summary_vi: Nhập mã dùng một lần ngắn; hỗ trợ dán và tự điền từ SMS.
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
- auth
- security
use_when:
- xác thực 2 bước, xác minh số điện thoại/email
avoid_when:
- mật khẩu dài hoặc mã chữ dài
related:
- ptn.authentication
- cmp.text-field
anti_patterns:
- anti.placeholder-as-label
tokens:
- input.border
- font.family.mono
platform_overrides:
  ios:
    notes:
    - textContentType(.oneTimeCode) để gợi ý mã từ SMS trên bàn phím
  android:
    notes:
    - SMS Retriever / autofill hint SMS_OTP
  web:
    notes:
    - autocomplete=one-time-code + inputmode=numeric; một <input> duy nhất dễ dán và tương thích screen reader hơn 6 input
a11y:
- một input với aria-label “Mã xác thực 6 số”
- thông báo lỗi qua aria-live
references:
- ref-000007
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: web.dev — SMS OTP form best practices
  url: https://web.dev/articles/sms-otp-form
  type: guideline
  accessed: '2026-11-28'
  note: inputmode numeric + autocomplete one-time-code; tin OTP gắn tên miền.
maintainers:
- '@bynne2602'
anatomy:
- label
- 4–8 ô ký tự (hoặc 1 input chia ô bằng CSS)
- đếm ngược gửi lại
- link gửi lại
- error
variants:
- numeric
- alphanumeric
states:
- default
- focus-visible
- error
- success
- disabled
- loading
behavior:
  role: textbox (một input duy nhất)
  keyboard:
  - gõ tự nhảy ô
  - Backspace lùi
  - dán điền tất cả
content_rules:
- 'nói rõ mã gửi tới đâu: “Mã 6 số đã gửi tới •••• 678”'
- đếm ngược 60s trước khi cho gửi lại
checklist:
- Dán được
- Tự điền SMS
- Có gửi lại + đếm ngược
implementations:
  html-css: '<label for="otp">Mã 6 số gửi tới 0903 ••• 456</label>

    <input id="otp" inputmode="numeric" autocomplete="one-time-code" pattern="[0-9]{6}" maxlength="6" class="otp">

    <style>.otp{font-family:var(--font-family-mono);font-size:var(--font-size-2xl);letter-spacing:.5em;inline-size:12ch;min-height:var(--size-target-touch);text-align:center}</style>

    <!-- Một ô duy nhất (không 6 ô rời) để dán và tự điền từ SMS hoạt động -->'
native_equivalent:
  android: TextField + KeyboardType.NumberPassword + autofill SmsOtpCode
  ios: TextField + .textContentType(.oneTimeCode)
  html-css: input[autocomplete=one-time-code]
---

# OTP Input · Ô nhập mã OTP

## Tổng quan

Nhập mã dùng một lần ngắn; hỗ trợ dán và tự điền từ SMS.

## Khi nào dùng / không dùng

**Dùng khi**

- xác thực 2 bước, xác minh số điện thoại/email

**Không dùng khi**

- mật khẩu dài hoặc mã chữ dài

## Giải phẫu & biến thể

**Giải phẫu:** label · 4–8 ô ký tự (hoặc 1 input chia ô bằng CSS) · đếm ngược gửi lại · link gửi lại · error

**Biến thể:**
- numeric
- alphanumeric

**Nội dung:**
- nói rõ mã gửi tới đâu: “Mã 6 số đã gửi tới •••• 678”
- đếm ngược 60s trước khi cho gửi lại

**Hành vi:** role `textbox (một input duy nhất)`. Bàn phím: gõ tự nhảy ô; Backspace lùi; dán điền tất cả

## Theo nền tảng

**Tương đương native:** android: `TextField + KeyboardType.NumberPassword + autofill SmsOtpCode`; ios: `TextField + .textContentType(.oneTimeCode)`; html-css: `input[autocomplete=one-time-code]`

- **iOS / iPadOS**: textContentType(.oneTimeCode) để gợi ý mã từ SMS trên bàn phím
- **Android**: SMS Retriever / autofill hint SMS_OTP
- **Web**: autocomplete=one-time-code + inputmode=numeric; một <input> duy nhất dễ dán và tương thích screen reader hơn 6 input

## Trạng thái

- `default`
- `focus-visible`
- `error`
- `success`
- `disabled`
- `loading`

## Accessibility

- một input với aria-label “Mã xác thực 6 số”
- thông báo lỗi qua aria-live

## Code mẫu

**html-css**

```html
<label for="otp">Mã 6 số gửi tới 0903 ••• 456</label>
<input id="otp" inputmode="numeric" autocomplete="one-time-code" pattern="[0-9]{6}" maxlength="6" class="otp">
<style>.otp{font-family:var(--font-family-mono);font-size:var(--font-size-2xl);letter-spacing:.5em;inline-size:12ch;min-height:var(--size-target-touch);text-align:center}</style>
<!-- Một ô duy nhất (không 6 ô rời) để dán và tự điền từ SMS hoạt động -->
```

## Checklist

- [ ] Dán được
- [ ] Tự điền SMS
- [ ] Có gửi lại + đếm ngược

## Reference tiêu biểu

- `ref-000007` — Thư viện form: floating label, input đặc biệt
