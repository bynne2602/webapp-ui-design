---
id: sty.editorial
kind: style
name: Editorial
name_vi: Tạp chí
aliases:
- magazine
- newspaper
- serif editorial
summary: 'Magazine-like: serif display, strong typographic contrast, multi-column grids, generous margins, rules.'
summary_vi: 'Kiểu tạp chí: tiêu đề serif, tương phản chữ mạnh, lưới nhiều cột, lề rộng, đường kẻ.'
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
- editorial
themes:
- light
- dark
tags:
- style
- content
- typography
use_when:
- blog, tin tức, thương hiệu cao cấp, portfolio
avoid_when:
- app thao tác nhiều
related:
- lay.blog-article
- lay.portfolio
- fnd.font-pairing
anti_patterns:
- anti.low-contrast-text
tokens:
- font.family.serif
references:
- ref-000013
- ref-000018
- ref-000049
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
visual_traits:
  color: giấy ngà + mực đen, 1 màu nhấn
  surface: phẳng
  border: đường kẻ 1px
  shadow: không
  radius: 0–4px
  typography: serif display lớn + sans body, xen italic
  imagery: ảnh lớn có chú thích
token_preset: minimal
era: cổ điển → nay
pairs_well_with:
- sty.swiss
- sty.warm-light
conflicts_with:
- sty.claymorphism
- sty.bento
performance_cost: low
a11y_risks:
- serif mảnh ở cỡ nhỏ khó đọc
- chữ xám trên giấy ngà dễ thiếu contrast
checklist:
- Body sans hoặc serif đủ dày
---

# Editorial · Tạp chí

## Tổng quan

Kiểu tạp chí: tiêu đề serif, tương phản chữ mạnh, lưới nhiều cột, lề rộng, đường kẻ.

## Khi nào dùng / không dùng

**Dùng khi**

- blog, tin tức, thương hiệu cao cấp, portfolio

**Không dùng khi**

- app thao tác nhiều

## Giải phẫu & biến thể

**Đặc trưng thị giác:**
- color: giấy ngà + mực đen, 1 màu nhấn
- surface: phẳng
- border: đường kẻ 1px
- shadow: không
- radius: 0–4px
- typography: serif display lớn + sans body, xen italic
- imagery: ảnh lớn có chú thích

**Token preset:** `tokens/presets/minimal.tokens.json`

**Thời kỳ:** cổ điển → nay

**Hợp với:** `sty.swiss`, `sty.warm-light`

**Kỵ:** `sty.claymorphism`, `sty.bento`

**Chi phí hiệu năng:** low

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Body sans hoặc serif đủ dày

## Reference tiêu biểu

- `ref-000013` — Hero chữ serif chồng ảnh (typographic overlap)
- `ref-000018` — Hero chia đôi 50/50: ảnh + panel màu, serif hoa
- `ref-000049` — Hotel d'Angleterre — ảnh full-width, form đặt phòng chính giữa, lưới ảnh khách
