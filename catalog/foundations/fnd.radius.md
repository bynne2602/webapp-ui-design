---
id: fnd.radius
kind: foundation
name: Corner Radius
name_vi: Bo góc
aliases:
- border radius
- rounded corners
- bo tròn
summary: 2–3 radius values for the whole product; nested radius = outer − padding.
summary_vi: Chỉ 2–3 giá trị bo góc cho cả sản phẩm; bo lồng nhau = bo ngoài − padding.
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
- shape
- tokens
- style
use_when:
- mọi component
avoid_when:
- —
related:
- sty.minimal
- sty.claymorphism
- sty.neo-brutalism
- cmp.card
anti_patterns:
- anti.nested-cards
tokens:
- radius
platform_overrides:
  ios:
    notes:
    - 'iOS dùng continuous corner (squircle) — .clipShape(.rect(cornerRadius:, style: .continuous))'
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
scale:
- loại sản phẩm: docs / app dày
  radius: 2–6px
- loại sản phẩm: SaaS / landing
  radius: 8–24px (card 16–24)
- loại sản phẩm: playful / clay
  radius: 24–32px
- loại sản phẩm: sang trọng / brutalist
  radius: 0px
- loại sản phẩm: nút/tag
  radius: pill hoặc bằng control
rules:
- inner = outer − padding để góc song song
- 'nhất quán: không trộn 4px và 24px cùng cấp'
token_group: radius
checklist:
- ≤ 3 giá trị
---

# Corner Radius · Bo góc

## Tổng quan

Chỉ 2–3 giá trị bo góc cho cả sản phẩm; bo lồng nhau = bo ngoài − padding.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi component

**Không dùng khi**

- —

## Giải phẫu & biến thể

| loại sản phẩm | radius |
|---|---|
| docs / app dày | 2–6px |
| SaaS / landing | 8–24px (card 16–24) |
| playful / clay | 24–32px |
| sang trọng / brutalist | 0px |
| nút/tag | pill hoặc bằng control |

**Luật:**
- inner = outer − padding để góc song song
- nhất quán: không trộn 4px và 24px cùng cấp

**Nhóm token:** `radius`

## Theo nền tảng

- **iOS / iPadOS**: iOS dùng continuous corner (squircle) — .clipShape(.rect(cornerRadius:, style: .continuous))

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] ≤ 3 giá trị

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.radius --all`.
