---
id: anti.chart-junk
kind: anti-pattern
name: Chart Junk
name_vi: Rác biểu đồ
summary: 'Decoration that obscures data: 3D, heavy gridlines, gradients, too many series.'
summary_vi: 'Trang trí che dữ liệu: 3D, lưới đậm, gradient, quá nhiều series.'
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- dataviz
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- cmp.chart
- fnd.data-viz-color
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
symptom: Pie 3D, > 6 màu, legend xa, trục không đơn vị.
why_bad: Đọc sai tỉ lệ, tốn thời gian, khó tiếp cận.
detect:
  method: manual
fix:
- cmp.chart
- fnd.data-viz-color
severity: minor
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Chart Junk · Rác biểu đồ

## Tổng quan

Trang trí che dữ liệu: 3D, lưới đậm, gradient, quá nhiều series.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** minor

**Triệu chứng:** Pie 3D, > 6 màu, legend xa, trục không đơn vị.

**Vì sao tệ:** Đọc sai tỉ lệ, tốn thời gian, khó tiếp cận.

**Phát hiện:** manual

**Sửa bằng:** `cmp.chart`, `fnd.data-viz-color`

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

Chưa có reference đã duyệt. Thử `uid refs anti.chart-junk --all`.
