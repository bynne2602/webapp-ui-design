---
id: sty.swiss
kind: style
name: Swiss / International
name_vi: Phong cách Thụy Sĩ
aliases:
- international typographic style
- swiss design
- grid design
summary: Strict grid, asymmetric layout, large grotesk type, flush-left text, minimal ornament.
summary_vi: Lưới nghiêm ngặt, bố cục bất đối xứng, chữ grotesk lớn, căn trái, gần như không trang trí.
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
- swiss
themes:
- light
- dark
tags:
- style
- typography
- grid
use_when:
- agency, kiến trúc, sự kiện thiết kế, tài liệu
avoid_when:
- brand ấm áp, trẻ em
related:
- fnd.grid-12-col
- lay.portfolio
anti_patterns:
- anti.low-contrast-text
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
visual_traits:
  color: đen/trắng + 1 màu cơ bản (đỏ)
  surface: phẳng
  border: kẻ lưới mảnh
  shadow: không
  radius: '0'
  typography: Helvetica-like grotesk, cỡ tương phản lớn
  imagery: ảnh đen trắng, hình học
token_preset: minimal
era: 1950s → nay
pairs_well_with:
- sty.minimal
- sty.editorial
- sty.neo-brutalism
conflicts_with:
- sty.glassmorphism
- sty.claymorphism
performance_cost: low
a11y_risks:
- 'chữ cực lớn + cực nhỏ: phần nhỏ dễ dưới 12px'
checklist:
- Chữ nhỏ nhất ≥ 12px
---

# Swiss / International · Phong cách Thụy Sĩ

## Tổng quan

Lưới nghiêm ngặt, bố cục bất đối xứng, chữ grotesk lớn, căn trái, gần như không trang trí.

## Khi nào dùng / không dùng

**Dùng khi**

- agency, kiến trúc, sự kiện thiết kế, tài liệu

**Không dùng khi**

- brand ấm áp, trẻ em

## Giải phẫu & biến thể

**Đặc trưng thị giác:**
- color: đen/trắng + 1 màu cơ bản (đỏ)
- surface: phẳng
- border: kẻ lưới mảnh
- shadow: không
- radius: 0
- typography: Helvetica-like grotesk, cỡ tương phản lớn
- imagery: ảnh đen trắng, hình học

**Token preset:** `tokens/presets/minimal.tokens.json`

**Thời kỳ:** 1950s → nay

**Hợp với:** `sty.minimal`, `sty.editorial`, `sty.neo-brutalism`

**Kỵ:** `sty.glassmorphism`, `sty.claymorphism`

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

- [ ] Chữ nhỏ nhất ≥ 12px

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs sty.swiss --all`.
