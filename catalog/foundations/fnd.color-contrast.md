---
id: fnd.color-contrast
kind: foundation
name: Color Contrast
name_vi: Độ tương phản màu
aliases:
- contrast ratio
- wcag contrast
- tương phản
summary: 'Contrast floors: 4.5:1 body text, 3:1 large text and UI parts, 7:1 for high-contrast theme.'
summary_vi: 'Ngưỡng tương phản: chữ thường 4.5:1, chữ lớn và thành phần UI 3:1, theme tương phản cao 7:1.'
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
- accessibility
- core
use_when:
- chọn màu chữ, viền, icon, focus
avoid_when:
- —
related:
- fnd.color-roles
- a11y.wcag-22-aa
- a11y.color-independence
- sty.glassmorphism
anti_patterns:
- anti.low-contrast-text
tokens:
- color.text.muted
- color.border.strong
- color.focus.ring
sources:
- title: WCAG 2.2
  url: https://www.w3.org/TR/WCAG22/
  type: spec
- title: Understanding SC 1.4.3 Contrast (Minimum)
  url: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
  type: guideline
maintainers:
- '@bynne2602'
scale:
- loại: chữ thường (< 24px, < 18.66px đậm)
  AA: 4.5:1
  AAA: '7:1'
- loại: chữ lớn
  AA: '3:1'
  AAA: 4.5:1
- loại: viền control, icon, focus, series biểu đồ
  AA: '3:1'
  AAA: —
- loại: logo, chữ trang trí, control disabled
  AA: miễn
  AAA: miễn
rules:
- đo trên nền thực tế (kể cả ảnh/gradient phía sau)
- 'chữ trên ảnh: thêm lớp phủ 45–70% hoặc nền chữ'
- placeholder cũng cần 4.5:1 nếu chứa thông tin
- uid check contrast kiểm mọi cặp trong token
token_group: color
checklist:
- Chạy uid check contrast
- Chữ trên ảnh có lớp phủ
---

# Color Contrast · Độ tương phản màu

## Tổng quan

Ngưỡng tương phản: chữ thường 4.5:1, chữ lớn và thành phần UI 3:1, theme tương phản cao 7:1.

## Khi nào dùng / không dùng

**Dùng khi**

- chọn màu chữ, viền, icon, focus

**Không dùng khi**

- —

## Giải phẫu & biến thể

| loại | AA | AAA |
|---|---|---|
| chữ thường (< 24px, < 18.66px đậm) | 4.5:1 | 7:1 |
| chữ lớn | 3:1 | 4.5:1 |
| viền control, icon, focus, series biểu đồ | 3:1 | — |
| logo, chữ trang trí, control disabled | miễn | miễn |

**Luật:**
- đo trên nền thực tế (kể cả ảnh/gradient phía sau)
- chữ trên ảnh: thêm lớp phủ 45–70% hoặc nền chữ
- placeholder cũng cần 4.5:1 nếu chứa thông tin
- uid check contrast kiểm mọi cặp trong token

**Nhóm token:** `color`

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Chạy uid check contrast
- [ ] Chữ trên ảnh có lớp phủ

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.color-contrast --all`.
