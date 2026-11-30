---
id: sty.minimal
kind: style
name: Minimal
name_vi: Tối giản
aliases:
- minimalist
- clean
- tối giản
summary: Neutral palette, one accent, generous whitespace, thin borders instead of shadows, typography-led hierarchy.
summary_vi: Bảng màu trung tính, một màu nhấn, nhiều khoảng trắng, viền mảnh thay bóng, phân cấp bằng chữ.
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
- minimal
themes:
- light
- dark
tags:
- style
- clean
- saas
use_when:
- SaaS, dev tool, công cụ năng suất, fintech
- 'khi chưa rõ brand: điểm khởi đầu an toàn'
avoid_when:
- brand cần cảm xúc mạnh (F&B, trẻ em)
related:
- fnd.color-roles
- fnd.type-scale
- ind.saas
anti_patterns:
- anti.low-contrast-text
references:
- ref-000003
- ref-000004
- ref-000017
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
visual_traits:
  color: trung tính xám/đen, 1 accent
  surface: phẳng, nền trắng/ngà
  border: 1px subtle
  shadow: rất ít hoặc không
  radius: 6–8px
  typography: một họ sans (Inter/Geist/Be Vietnam Pro), weight 400–600
  imagery: screenshot sản phẩm, ít ảnh trang trí
token_preset: minimal
era: 2015–nay
pairs_well_with:
- sty.swiss
- sty.bento
conflicts_with:
- sty.claymorphism
- sty.neo-brutalism
performance_cost: low
a11y_risks:
- xám nhạt cho chữ phụ dễ tụt dưới 4.5:1
- viền quá mảnh làm control khó thấy (cần ≥ 3:1)
checklist:
- Chữ muted ≥ 4.5:1
- Viền control ≥ 3:1
---

# Minimal · Tối giản

## Tổng quan

Bảng màu trung tính, một màu nhấn, nhiều khoảng trắng, viền mảnh thay bóng, phân cấp bằng chữ.

## Khi nào dùng / không dùng

**Dùng khi**

- SaaS, dev tool, công cụ năng suất, fintech
- khi chưa rõ brand: điểm khởi đầu an toàn

**Không dùng khi**

- brand cần cảm xúc mạnh (F&B, trẻ em)

## Giải phẫu & biến thể

**Đặc trưng thị giác:**
- color: trung tính xám/đen, 1 accent
- surface: phẳng, nền trắng/ngà
- border: 1px subtle
- shadow: rất ít hoặc không
- radius: 6–8px
- typography: một họ sans (Inter/Geist/Be Vietnam Pro), weight 400–600
- imagery: screenshot sản phẩm, ít ảnh trang trí

**Token preset:** `tokens/presets/minimal.tokens.json`

**Thời kỳ:** 2015–nay

**Hợp với:** `sty.swiss`, `sty.bento`

**Kỵ:** `sty.claymorphism`, `sty.neo-brutalism`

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

- [ ] Chữ muted ≥ 4.5:1
- [ ] Viền control ≥ 3:1

## Reference tiêu biểu

- `ref-000003` — Notebook — app shell docs (sidebar + mục lục)
- `ref-000004` — Notebook — app shell docs, mobile
- `ref-000017` — Components: logo marquee, mega menu, theme switch
