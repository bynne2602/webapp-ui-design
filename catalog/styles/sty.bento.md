---
id: sty.bento
kind: style
name: Bento Grid
name_vi: Lưới bento
aliases:
- bento box
- bento layout
summary: Feature tiles of varied sizes in a tight grid, each with one idea, visual + short label.
summary_vi: Các ô tính năng kích thước khác nhau xếp trong lưới chặt, mỗi ô một ý, có hình + nhãn ngắn.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
- web-app
- pwa
- native-app
- desktop-app
platforms:
- any
form_factors:
- any
styles:
- bento
themes:
- light
- dark
tags:
- style
- layout
- marketing
use_when:
- section capabilities trên landing
- dashboard cá nhân
avoid_when:
- nội dung cần đọc theo thứ tự
- '> 9 ô'
related:
- cmp.card
- lay.landing-page
- fnd.grid-12-col
anti_patterns:
- anti.nested-cards
tokens:
- card.radius
- space.4
references:
- ref-000012
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: One Page Love — Bento Grid Section Examples
  url: https://onepagelove.com/section/bento-grid
  type: article
  accessed: '2026-11-28'
  note: 97 landing thật dùng bento; học cách chia ô theo nhóm nội dung.
maintainers:
- '@bynne2602'
visual_traits:
  color: nền ô xen kẽ 2–3 màu từ token
  surface: card bo 16–24px
  border: 1px subtle hoặc không
  shadow: nhẹ
  radius: 16–24px
  typography: tiêu đề ô 18–24px
  imagery: mockup nhỏ, icon lớn, số liệu
token_preset: minimal
era: 2022–nay
pairs_well_with:
- sty.minimal
- sty.dark-tech
- sty.glassmorphism
conflicts_with:
- sty.editorial
performance_cost: low
a11y_risks:
- thứ tự đọc DOM phải hợp lý khi dùng grid-area
- ô chỉ có hình thiếu text
checklist:
- Thứ tự DOM hợp lý
- ≤ 9 ô
- Mobile 1 cột
implementations:
  css: '.bento{display:grid;gap:var(--space-4);grid-template-columns:repeat(4,1fr);grid-auto-rows:minmax(180px,auto)}

    .bento>.big{grid-column:span 2;grid-row:span 2}.bento>.wide{grid-column:span 2}

    @media (max-width:840px){.bento{grid-template-columns:1fr 1fr}}@media (max-width:600px){.bento{grid-template-columns:1fr}.bento>*{grid-column:auto;grid-row:auto}}'
---

# Bento Grid · Lưới bento

## Tổng quan

Các ô tính năng kích thước khác nhau xếp trong lưới chặt, mỗi ô một ý, có hình + nhãn ngắn.

## Khi nào dùng / không dùng

**Dùng khi**

- section capabilities trên landing
- dashboard cá nhân

**Không dùng khi**

- nội dung cần đọc theo thứ tự
- > 9 ô

## Giải phẫu & biến thể

**Đặc trưng thị giác:**
- color: nền ô xen kẽ 2–3 màu từ token
- surface: card bo 16–24px
- border: 1px subtle hoặc không
- shadow: nhẹ
- radius: 16–24px
- typography: tiêu đề ô 18–24px
- imagery: mockup nhỏ, icon lớn, số liệu

**Token preset:** `tokens/presets/minimal.tokens.json`

**Thời kỳ:** 2022–nay

**Hợp với:** `sty.minimal`, `sty.dark-tech`, `sty.glassmorphism`

**Kỵ:** `sty.editorial`

**Chi phí hiệu năng:** low

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**css**

```css
.bento{display:grid;gap:var(--space-4);grid-template-columns:repeat(4,1fr);grid-auto-rows:minmax(180px,auto)}
.bento>.big{grid-column:span 2;grid-row:span 2}.bento>.wide{grid-column:span 2}
@media (max-width:840px){.bento{grid-template-columns:1fr 1fr}}@media (max-width:600px){.bento{grid-template-columns:1fr}.bento>*{grid-column:auto;grid-row:auto}}
```

## Checklist

- [ ] Thứ tự DOM hợp lý
- [ ] ≤ 9 ô
- [ ] Mobile 1 cột

## Reference tiêu biểu

- `ref-000012` — Section landing: lưới tính năng có icon
