---
id: cmp.banner
kind: component
name: Banner
name_vi: Dải thông báo
aliases:
- alert
- inline alert
- callout
- info bar
- message bar
summary: Persistent inline message about system status or required attention, shown until resolved or dismissed.
summary_vi: Thông báo nằm trong trang về trạng thái hệ thống hoặc việc cần chú ý, hiện tới khi xử lý xong hoặc đóng.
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
- feedback
- notification
- status
use_when:
- mất kết nối, gói sắp hết hạn, lỗi cấp trang
- thông tin cần đọc nhưng không chặn
avoid_when:
- xác nhận thành công nhỏ → cmp.toast
related:
- cmp.toast
- ptn.error-state
- fnd.color-roles
anti_patterns:
- anti.color-only-status
tokens:
- color.status.warning-bg
- color.status.warning-text
- color.status.danger-bg
- color.status.info-bg
a11y:
- có icon + chữ, không chỉ màu
- role=alert chỉ khi khẩn, tránh spam screen reader
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: GOV.UK Design System — Notification banner
  url: https://design-system.service.gov.uk/components/notification-banner/
  type: guideline
  accessed: '2026-11-28'
  note: Banner chỉ cho thông tin ngoài việc đang làm; lỗi form dùng error summary; tránh nhiều banner cùng lúc.
maintainers:
- '@bynne2602'
anatomy:
- icon
- title
- message
- actions
- dismiss
variants:
- info
- success
- warning
- danger
- page-level (trên cùng)
- section-level
states:
- default
- warning
- error
- success
- closed
behavior:
  role: status hoặc alert (khi khẩn)
native_equivalent:
  windows: InfoBar
  android: (Material) Banner
  ios: (tự dựng) inline view
checklist:
- Nói cách xử lý
- Có icon
- Đóng được nếu không bắt buộc
---

# Banner · Dải thông báo

## Tổng quan

Thông báo nằm trong trang về trạng thái hệ thống hoặc việc cần chú ý, hiện tới khi xử lý xong hoặc đóng.

## Khi nào dùng / không dùng

**Dùng khi**

- mất kết nối, gói sắp hết hạn, lỗi cấp trang
- thông tin cần đọc nhưng không chặn

**Không dùng khi**

- xác nhận thành công nhỏ → cmp.toast

## Giải phẫu & biến thể

**Giải phẫu:** icon · title · message · actions · dismiss

**Biến thể:**
- info
- success
- warning
- danger
- page-level (trên cùng)
- section-level

**Hành vi:** role `status hoặc alert (khi khẩn)`

## Theo nền tảng


**Tương đương native:** windows: `InfoBar`; android: `(Material) Banner`; ios: `(tự dựng) inline view`

## Trạng thái

- `default`
- `warning`
- `error`
- `success`
- `closed`

## Accessibility

- có icon + chữ, không chỉ màu
- role=alert chỉ khi khẩn, tránh spam screen reader

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Nói cách xử lý
- [ ] Có icon
- [ ] Đóng được nếu không bắt buộc

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.banner --all`.
