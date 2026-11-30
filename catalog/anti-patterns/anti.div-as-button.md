---
id: anti.div-as-button
kind: anti-pattern
name: Div as Button
name_vi: Dùng div làm nút
summary: Clickable div/span without button semantics.
summary_vi: div/span có onclick nhưng không có ngữ nghĩa nút.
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
- html
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- cmp.button
- a11y.screen-readers
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WAI-ARIA APG — Button Pattern
  url: https://www.w3.org/WAI/ARIA/apg/patterns/button/
  type: spec
  accessed: '2026-11-28'
  note: Nhãn truy cập được; aria-disabled khi không khả dụng; toggle dùng aria-pressed.
maintainers:
- '@bynne2602'
symptom: onclick trên div/span, không role, không tabindex.
why_bad: Không tab tới được, screen reader không biết là nút, Enter/Space không hoạt động.
detect:
  method: html
  rule: div-button
fix:
- cmp.button
- a11y.screen-readers
severity: critical
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Div as Button · Dùng div làm nút

## Tổng quan

div/span có onclick nhưng không có ngữ nghĩa nút.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** critical

**Triệu chứng:** onclick trên div/span, không role, không tabindex.

**Vì sao tệ:** Không tab tới được, screen reader không biết là nút, Enter/Space không hoạt động.

**Phát hiện:** html — luật `div-button`

**Sửa bằng:** `cmp.button`, `a11y.screen-readers`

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

Chưa có reference đã duyệt. Thử `uid refs anti.div-as-button --all`.
