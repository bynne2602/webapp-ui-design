---
id: anti.hover-only-disclosure
kind: anti-pattern
name: Hover-only Disclosure
name_vi: Chỉ hiện khi hover
summary: Content or actions only reachable on mouse hover.
summary_vi: Nội dung hoặc hành động chỉ hiện khi rê chuột.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- input
- accessibility
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- int.hover-vs-touch
- cmp.popover
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 1.4.13 Content on Hover or Focus
  url: https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html
  type: spec
  accessed: '2026-11-28'
  note: Bỏ qua được bằng Esc, rê chuột lên được, giữ hiện tới khi rời.
maintainers:
- '@bynne2602'
symptom: menu mở bằng :hover, nút ẩn trong hàng chỉ hiện khi hover.
why_bad: Không dùng được trên touch và bàn phím.
detect:
  method: css
  rule: hover-only
fix:
- int.hover-vs-touch
- cmp.popover
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Hover-only Disclosure · Chỉ hiện khi hover

## Tổng quan

Nội dung hoặc hành động chỉ hiện khi rê chuột.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** menu mở bằng :hover, nút ẩn trong hàng chỉ hiện khi hover.

**Vì sao tệ:** Không dùng được trên touch và bàn phím.

**Phát hiện:** css — luật `hover-only`

**Sửa bằng:** `int.hover-vs-touch`, `cmp.popover`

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

Chưa có reference đã duyệt. Thử `uid refs anti.hover-only-disclosure --all`.
