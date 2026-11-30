---
id: cmp.stepper
kind: component
name: Stepper
name_vi: Thanh bước
aliases:
- step indicator
- progress steps
- wizard steps
- các bước
summary: 'Shows position in a multi-step task: completed, current and upcoming steps.'
summary_vi: 'Cho biết đang ở bước nào trong tác vụ nhiều bước: đã xong, hiện tại, sắp tới.'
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
- navigation
- form
- progress
use_when:
- form/checkout/đặt lịch 3–6 bước
- onboarding có thứ tự
avoid_when:
- '> 7 bước → task list (GOV.UK)'
- 1–2 bước
related:
- ptn.multi-step-form
- ptn.checkout
- cmp.progress
anti_patterns:
- anti.color-only-status
tokens:
- color.action.primary
- color.status.success
- color.border.default
a11y:
- trạng thái có chữ/icon, không chỉ màu
- “Bước 2 trên 4” cho screen reader
references:
- ref-000081
- ref-000105
sources:
- title: GOV.UK Design System
  url: https://design-system.service.gov.uk/
  type: guideline
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- danh sách bước
- số/icon trạng thái
- nhãn bước
- đường nối
- (phone) “Bước 2/4 · Thông tin” rút gọn
variants:
- horizontal
- vertical
- compact text (phone)
- clickable (quay lại bước đã xong)
states:
- complete
- current
- upcoming
- error
behavior:
  role: ol > li; bước hiện tại aria-current=step
  keyboard:
  - bước đã xong có thể là link quay lại
checklist:
- Nhãn bước là danh từ ngắn
- Quay lại không mất dữ liệu
implementations:
  kit: <ol class="ui-stepper" aria-label="Tiến độ đặt lịch khám"> <li data-state="complete">Chọn chuyên khoa</li><li data-state="complete">Chọn bác sĩ</li><li aria-current="step">Chọn giờ</li><li>Xác nhận</li> </ol>
native_equivalent:
  android: (tự dựng) Row chỉ báo bước
  ios: '(tự dựng); lưu ý: Stepper của SwiftUI là bộ tăng/giảm số, không phải chỉ báo bước'
  html-css: ol (aria-current=step)
---

# Stepper · Thanh bước

## Tổng quan

Cho biết đang ở bước nào trong tác vụ nhiều bước: đã xong, hiện tại, sắp tới.

## Khi nào dùng / không dùng

**Dùng khi**

- form/checkout/đặt lịch 3–6 bước
- onboarding có thứ tự

**Không dùng khi**

- > 7 bước → task list (GOV.UK)
- 1–2 bước

## Giải phẫu & biến thể

**Giải phẫu:** danh sách bước · số/icon trạng thái · nhãn bước · đường nối · (phone) “Bước 2/4 · Thông tin” rút gọn

**Biến thể:**
- horizontal
- vertical
- compact text (phone)
- clickable (quay lại bước đã xong)

**Hành vi:** role `ol > li; bước hiện tại aria-current=step`. Bàn phím: bước đã xong có thể là link quay lại

## Theo nền tảng

**Tương đương native:** android: `(tự dựng) Row chỉ báo bước`; ios: `(tự dựng); lưu ý: Stepper của SwiftUI là bộ tăng/giảm số, không phải chỉ báo bước`; html-css: `ol (aria-current=step)`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `complete`
- `current`
- `upcoming`
- `error`

## Accessibility

- trạng thái có chữ/icon, không chỉ màu
- “Bước 2 trên 4” cho screen reader

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<ol class="ui-stepper" aria-label="Tiến độ đặt lịch khám"> <li data-state="complete">Chọn chuyên khoa</li><li data-state="complete">Chọn bác sĩ</li><li aria-current="step">Chọn giờ</li><li>Xác nhận</li> </ol>
```

## Checklist

- [ ] Nhãn bước là danh từ ngắn
- [ ] Quay lại không mất dữ liệu

## Reference tiêu biểu

- `ref-000081` — Timbuk2 — drawer + stepper trước/sau
- `ref-000105` — GOV.UK Design System — question pages, check answers, task list, cookie banner, phase banner
