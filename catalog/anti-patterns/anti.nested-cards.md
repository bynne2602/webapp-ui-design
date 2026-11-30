---
id: anti.nested-cards
kind: anti-pattern
name: Nested Cards
name_vi: Card lồng card
summary: Cards inside cards inside panels to create grouping.
summary_vi: Card nằm trong card nằm trong panel để tạo nhóm.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- layout
- visual
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ux.gestalt
- fnd.spacing-scale
- cmp.card
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
symptom: ≥ 2 tầng viền/bóng lồng nhau.
why_bad: Nhiễu thị giác, tốn chỗ, phân cấp mơ hồ; nhóm nên tạo bằng khoảng cách.
detect:
  method: css
  rule: nested-surface
  note: 'heuristic: card trong card'
fix:
- ux.gestalt
- fnd.spacing-scale
- cmp.card
severity: minor
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Nested Cards · Card lồng card

## Tổng quan

Card nằm trong card nằm trong panel để tạo nhóm.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** minor

**Triệu chứng:** ≥ 2 tầng viền/bóng lồng nhau.

**Vì sao tệ:** Nhiễu thị giác, tốn chỗ, phân cấp mơ hồ; nhóm nên tạo bằng khoảng cách.

**Phát hiện:** css — luật `nested-surface` (heuristic: card trong card)

**Sửa bằng:** `ux.gestalt`, `fnd.spacing-scale`, `cmp.card`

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

Chưa có reference đã duyệt. Thử `uid refs anti.nested-cards --all`.
