---
id: anti.unlabeled-icon-button
kind: anti-pattern
name: Unlabeled Icon Button
name_vi: Nút icon không tên
summary: Icon-only button without accessible name.
summary_vi: Nút chỉ có icon nhưng không có tên truy cập.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- accessibility
- icon
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- cmp.icon-button
- a11y.screen-readers
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Icon Usability
  url: https://www.nngroup.com/articles/icon-usability/
  type: research
  accessed: '2026-11-28'
  note: Icon cần nhãn chữ; kiểm thử khả năng nhận biết.
maintainers:
- '@bynne2602'
symptom: <button><svg/></button> không aria-label/title/text.
why_bad: Screen reader đọc “button” trơn; người dùng mới đoán nghĩa icon.
detect:
  method: html
  rule: icon-button-name
fix:
- cmp.icon-button
- a11y.screen-readers
severity: critical
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Unlabeled Icon Button · Nút icon không tên

## Tổng quan

Nút chỉ có icon nhưng không có tên truy cập.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** critical

**Triệu chứng:** <button><svg/></button> không aria-label/title/text.

**Vì sao tệ:** Screen reader đọc “button” trơn; người dùng mới đoán nghĩa icon.

**Phát hiện:** html — luật `icon-button-name`

**Sửa bằng:** `cmp.icon-button`, `a11y.screen-readers`

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Đã quét bằng `uid check` hoặc review tay

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs anti.unlabeled-icon-button --all`.
