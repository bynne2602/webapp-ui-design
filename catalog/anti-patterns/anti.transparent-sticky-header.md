---
id: anti.transparent-sticky-header
kind: anti-pattern
name: Transparent Sticky Header
name_vi: Header dính trong suốt
summary: Sticky header with translucent or no background over content.
summary_vi: Header dính có nền trong suốt/mờ đè lên nội dung.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- navigation
- sticky
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.sticky-header
- cmp.navbar
sources:
- title: 'NN/g — Sticky Headers: 5 Ways to Make Them Better'
  url: https://www.nngroup.com/articles/sticky-headers/
  type: research
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
symptom: 'position: sticky/fixed + background trong suốt hoặc alpha thấp khi đã cuộn qua hero.'
why_bad: Chữ header lẫn vào nội dung bên dưới, contrast không ổn định (NN/g).
detect:
  method: css
  rule: sticky-transparent
  note: 'heuristic: sticky/fixed header có background alpha < 0.9 sau khi cuộn'
fix:
- ptn.sticky-header
- cmp.navbar
severity: minor
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Transparent Sticky Header · Header dính trong suốt

## Tổng quan

Header dính có nền trong suốt/mờ đè lên nội dung.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** minor

**Triệu chứng:** position: sticky/fixed + background trong suốt hoặc alpha thấp khi đã cuộn qua hero.

**Vì sao tệ:** Chữ header lẫn vào nội dung bên dưới, contrast không ổn định (NN/g).

**Phát hiện:** css — luật `sticky-transparent` (heuristic: sticky/fixed header có background alpha < 0.9 sau khi cuộn)

**Sửa bằng:** `ptn.sticky-header`, `cmp.navbar`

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

Chưa có reference đã duyệt. Thử `uid refs anti.transparent-sticky-header --all`.
