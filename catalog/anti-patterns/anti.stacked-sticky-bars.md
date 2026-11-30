---
id: anti.stacked-sticky-bars
kind: anti-pattern
name: Stacked Sticky Bars
name_vi: Chồng nhiều thanh dính
summary: Several sticky bars (promo + header + sub-nav + cookie + chat) eating the viewport.
summary_vi: Nhiều thanh dính chồng nhau (khuyến mãi + header + sub-nav + cookie + chat) ăn hết màn hình.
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
- mobile
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.sticky-header
- cmp.sticky-cta-bar
sources:
- title: 'Smashing Magazine — Designing Sticky Menus: UX Guidelines'
  url: https://www.smashingmagazine.com/2023/05/sticky-menus-ux-guidelines/
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
symptom: ≥ 3 phần tử fixed/sticky cùng lúc trên phone; nội dung còn < 60% chiều cao.
why_bad: Phone còn rất ít chỗ đọc, che phần tử đang focus (WCAG 2.4.11), dễ bấm nhầm.
detect:
  method: visual
  rule: sticky-coverage
fix:
- ptn.sticky-header
- cmp.sticky-cta-bar
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Stacked Sticky Bars · Chồng nhiều thanh dính

## Tổng quan

Nhiều thanh dính chồng nhau (khuyến mãi + header + sub-nav + cookie + chat) ăn hết màn hình.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** ≥ 3 phần tử fixed/sticky cùng lúc trên phone; nội dung còn < 60% chiều cao.

**Vì sao tệ:** Phone còn rất ít chỗ đọc, che phần tử đang focus (WCAG 2.4.11), dễ bấm nhầm.

**Phát hiện:** visual — luật `sticky-coverage`

**Sửa bằng:** `ptn.sticky-header`, `cmp.sticky-cta-bar`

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

Chưa có reference đã duyệt. Thử `uid refs anti.stacked-sticky-bars --all`.
