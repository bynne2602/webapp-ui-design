---
id: fnd.data-viz-color
kind: foundation
name: Data Visualization Color
name_vi: Màu biểu đồ
aliases:
- chart colors
- categorical palette
- sequential palette
- màu dữ liệu
summary: Categorical (≤ 6), sequential and diverging palettes with ≥ 3:1 against surface and non-color encodings.
summary_vi: Bảng màu phân loại (≤ 6), tuần tự và phân kỳ, ≥ 3:1 với nền, kèm mã hóa không dùng màu.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
themes:
- light
- dark
- high-contrast
tags:
- color
- dataviz
- dashboard
use_when:
- biểu đồ, bản đồ nhiệt
avoid_when:
- —
related:
- cmp.chart
- fnd.color-roles
- ind.fintech
- a11y.color-independence
anti_patterns:
- anti.color-only-status
- anti.chart-junk
tokens:
- color.data
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 1.4.11 Non-text Contrast
  url: https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
  type: spec
  accessed: '2026-11-28'
  note: Thành phần UI và đồ hoạ cần thiết đạt 3:1 với nền kề.
maintainers:
- '@bynne2602'
scale:
  categorical: color.data.1–6 theo thứ tự cố định
  sequential: một sắc, sáng → đậm
  diverging: hai sắc qua trung tính ở giữa
  ngữ nghĩa: tăng/giảm dùng token riêng (color.finance.gain/loss)
rules:
- series ≥ 3:1 với nền; kèm marker/nét đứt
- ghi nhãn trực tiếp thay vì legend xa
- '> 6 series: gộp “Khác” hoặc small multiples'
- thứ tự màu cố định giữa các biểu đồ
token_group: color.data
checklist:
- ≤ 6 màu
- Có mã hóa phụ
---

# Data Visualization Color · Màu biểu đồ

## Tổng quan

Bảng màu phân loại (≤ 6), tuần tự và phân kỳ, ≥ 3:1 với nền, kèm mã hóa không dùng màu.

## Khi nào dùng / không dùng

**Dùng khi**

- biểu đồ, bản đồ nhiệt

**Không dùng khi**

- —

## Giải phẫu & biến thể

- categorical: color.data.1–6 theo thứ tự cố định
- sequential: một sắc, sáng → đậm
- diverging: hai sắc qua trung tính ở giữa
- ngữ nghĩa: tăng/giảm dùng token riêng (color.finance.gain/loss)

**Luật:**
- series ≥ 3:1 với nền; kèm marker/nét đứt
- ghi nhãn trực tiếp thay vì legend xa
- > 6 series: gộp “Khác” hoặc small multiples
- thứ tự màu cố định giữa các biểu đồ

**Nhóm token:** `color.data`

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] ≤ 6 màu
- [ ] Có mã hóa phụ

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.data-viz-color --all`.
