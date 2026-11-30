---
id: anti.low-contrast-text
kind: anti-pattern
name: Low-contrast Text
name_vi: Chữ tương phản thấp
summary: Text below WCAG contrast minimums.
summary_vi: Chữ dưới ngưỡng tương phản WCAG.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- color
- accessibility
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- fnd.color-contrast
- a11y.wcag-22-aa
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 1.4.3 Contrast (Minimum)
  url: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
  type: spec
  accessed: '2026-11-28'
  note: 4.5:1 chữ thường, 3:1 chữ lớn; không làm tròn.
maintainers:
- '@bynne2602'
symptom: Xám nhạt trên trắng, chữ trắng trên ảnh sáng, chữ trên kính mờ.
why_bad: Khó đọc với mọi người, nhất là ngoài trời và người lớn tuổi; 1.4.3.
detect:
  method: tokens
  rule: contrast
fix:
- fnd.color-contrast
- a11y.wcag-22-aa
severity: critical
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Low-contrast Text · Chữ tương phản thấp

## Tổng quan

Chữ dưới ngưỡng tương phản WCAG.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** critical

**Triệu chứng:** Xám nhạt trên trắng, chữ trắng trên ảnh sáng, chữ trên kính mờ.

**Vì sao tệ:** Khó đọc với mọi người, nhất là ngoài trời và người lớn tuổi; 1.4.3.

**Phát hiện:** tokens — luật `contrast`

**Sửa bằng:** `fnd.color-contrast`, `a11y.wcag-22-aa`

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

Chưa có reference đã duyệt. Thử `uid refs anti.low-contrast-text --all`.
