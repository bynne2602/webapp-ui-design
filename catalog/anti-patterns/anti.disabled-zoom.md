---
id: anti.disabled-zoom
kind: anti-pattern
name: Disabled Zoom
name_vi: Chặn phóng to
summary: Viewport meta prevents pinch zoom.
summary_vi: Thẻ viewport chặn phóng to.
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
- mobile
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- a11y.text-scaling
- int.pinch-zoom
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 1.4.4 Resize Text
  url: https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html
  type: spec
  accessed: '2026-11-28'
  note: Phóng chữ 200% không mất nội dung/chức năng.
maintainers:
- '@bynne2602'
symptom: user-scalable=no hoặc maximum-scale=1.
why_bad: Người thị lực kém không phóng to được; vi phạm 1.4.4.
detect:
  method: html
  rule: disabled-zoom
fix:
- a11y.text-scaling
- int.pinch-zoom
severity: critical
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Disabled Zoom · Chặn phóng to

## Tổng quan

Thẻ viewport chặn phóng to.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** critical

**Triệu chứng:** user-scalable=no hoặc maximum-scale=1.

**Vì sao tệ:** Người thị lực kém không phóng to được; vi phạm 1.4.4.

**Phát hiện:** html — luật `disabled-zoom`

**Sửa bằng:** `a11y.text-scaling`, `int.pinch-zoom`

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

Chưa có reference đã duyệt. Thử `uid refs anti.disabled-zoom --all`.
