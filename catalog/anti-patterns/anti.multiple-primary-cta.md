---
id: anti.multiple-primary-cta
kind: anti-pattern
name: Multiple Primary CTAs
name_vi: Nhiều nút chính
summary: Several equally prominent primary buttons compete in one view.
summary_vi: Nhiều nút primary nổi bật ngang nhau tranh nhau trong một vùng.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- hierarchy
- cta
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- cmp.button
- ux.visual-hierarchy
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
symptom: 2+ nút cùng style primary trong một section/form/dialog.
why_bad: Phá phân cấp, người dùng không biết bước tiếp theo, giảm chuyển đổi.
detect:
  method: html
  rule: multiple-primary-cta
fix:
- cmp.button
- ux.visual-hierarchy
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Multiple Primary CTAs · Nhiều nút chính

## Tổng quan

Nhiều nút primary nổi bật ngang nhau tranh nhau trong một vùng.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** 2+ nút cùng style primary trong một section/form/dialog.

**Vì sao tệ:** Phá phân cấp, người dùng không biết bước tiếp theo, giảm chuyển đổi.

**Phát hiện:** html — luật `multiple-primary-cta`

**Sửa bằng:** `cmp.button`, `ux.visual-hierarchy`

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

Chưa có reference đã duyệt. Thử `uid refs anti.multiple-primary-cta --all`.
