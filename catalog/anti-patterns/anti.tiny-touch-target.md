---
id: anti.tiny-touch-target
kind: anti-pattern
name: Tiny Touch Target
name_vi: Vùng chạm quá nhỏ
summary: Interactive targets below 24px (or 44px on touch).
summary_vi: Vùng bấm nhỏ hơn 24px (hoặc 44px trên cảm ứng).
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- touch
- accessibility
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- a11y.target-size
- ux.fitts-law
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 2.5.8 Target Size (Minimum)
  url: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
  type: spec
  accessed: '2026-11-28'
  note: Vùng chạm tối thiểu 24×24 CSS px hoặc đủ khoảng cách.
maintainers:
- '@bynne2602'
symptom: Icon 16px không padding, link sát nhau trên mobile.
why_bad: Bấm trượt, khó với người run tay, vi phạm 2.5.8.
detect:
  method: visual
  rule: target-size
fix:
- a11y.target-size
- ux.fitts-law
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Tiny Touch Target · Vùng chạm quá nhỏ

## Tổng quan

Vùng bấm nhỏ hơn 24px (hoặc 44px trên cảm ứng).

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Icon 16px không padding, link sát nhau trên mobile.

**Vì sao tệ:** Bấm trượt, khó với người run tay, vi phạm 2.5.8.

**Phát hiện:** visual — luật `target-size`

**Sửa bằng:** `a11y.target-size`, `ux.fitts-law`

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

Chưa có reference đã duyệt. Thử `uid refs anti.tiny-touch-target --all`.
