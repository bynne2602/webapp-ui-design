---
id: anti.color-only-status
kind: anti-pattern
name: Color-only Status
name_vi: Trạng thái chỉ bằng màu
summary: Status or meaning conveyed only by color.
summary_vi: Trạng thái hoặc ý nghĩa chỉ thể hiện bằng màu.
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
- a11y.color-independence
- cmp.badge
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 1.4.1 Use of Color
  url: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html
  type: spec
  accessed: '2026-11-28'
  note: Không dùng màu làm cách duy nhất truyền thông tin.
maintainers:
- '@bynne2602'
symptom: Chấm xanh/đỏ không chữ; lỗi form chỉ đỏ viền; biểu đồ chỉ khác màu.
why_bad: ~8% nam giới mù màu đỏ-lục; màn hình ngoài nắng; vi phạm 1.4.1.
detect:
  method: manual
  note: xem ở grayscale
fix:
- a11y.color-independence
- cmp.badge
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Color-only Status · Trạng thái chỉ bằng màu

## Tổng quan

Trạng thái hoặc ý nghĩa chỉ thể hiện bằng màu.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Chấm xanh/đỏ không chữ; lỗi form chỉ đỏ viền; biểu đồ chỉ khác màu.

**Vì sao tệ:** ~8% nam giới mù màu đỏ-lục; màn hình ngoài nắng; vi phạm 1.4.1.

**Phát hiện:** manual (xem ở grayscale)

**Sửa bằng:** `a11y.color-independence`, `cmp.badge`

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

Chưa có reference đã duyệt. Thử `uid refs anti.color-only-status --all`.
