---
id: anti.stalker-menu
kind: anti-pattern
name: Stalker Menu
name_vi: Menu “đuổi theo” có độ trễ
summary: Sticky menu that animates in after a delay or slides around while scrolling.
summary_vi: Menu dính hiện ra sau độ trễ hoặc trượt lung tung khi cuộn.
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
- motion
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.sticky-header
- mot.reduced-motion
sources:
- title: 'NN/g — Sticky Headers: 5 Ways to Make Them Better'
  url: https://www.nngroup.com/articles/sticky-headers/
  type: research
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
symptom: Header biến mất rồi trượt vào chậm; animation dài hơn ~400ms; logo co giật khi thu nhỏ.
why_bad: Gây mất định hướng, tốn sự chú ý, dễ say chuyển động.
detect:
  method: manual
fix:
- ptn.sticky-header
- mot.reduced-motion
severity: minor
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Stalker Menu · Menu “đuổi theo” có độ trễ

## Tổng quan

Menu dính hiện ra sau độ trễ hoặc trượt lung tung khi cuộn.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** minor

**Triệu chứng:** Header biến mất rồi trượt vào chậm; animation dài hơn ~400ms; logo co giật khi thu nhỏ.

**Vì sao tệ:** Gây mất định hướng, tốn sự chú ý, dễ say chuyển động.

**Phát hiện:** manual

**Sửa bằng:** `ptn.sticky-header`, `mot.reduced-motion`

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

Chưa có reference đã duyệt. Thử `uid refs anti.stalker-menu --all`.
