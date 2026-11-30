---
id: sty.glassmorphism
kind: style
name: Glassmorphism
name_vi: Kính mờ
aliases:
- glass
- frosted glass
- backdrop blur
- kính mờ
summary: Translucent frosted panels (backdrop blur) over vivid gradients or imagery, with light borders.
summary_vi: Lớp kính mờ trong suốt (backdrop blur) đặt trên gradient hoặc ảnh rực, viền sáng mảnh.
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
- glassmorphism
themes:
- light
- dark
tags:
- style
- glass
- visual-effect
use_when:
- nav/badge nổi trên ảnh, hero landing, widget
avoid_when:
- bảng dữ liệu, form dài
- thiết bị yếu / nhiều lớp blur chồng nhau
related:
- sty.aurora-gradient
- fnd.color-contrast
- fnd.elevation
anti_patterns:
- anti.low-contrast-text
tokens:
- glass.bg
- glass.blur
platform_overrides:
  ios:
    notes:
    - dùng Material hệ thống (.ultraThinMaterial…) thay vì tự blur
  windows:
    notes:
    - Acrylic/Mica là vật liệu hệ thống tương đương
  web:
    notes:
    - '@supports (backdrop-filter) + fallback nền đặc; tối đa 2–3 lớp blur trên màn'
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Glassmorphism
  url: https://www.nngroup.com/articles/glassmorphism/
  type: research
  accessed: '2026-11-28'
  note: Đủ tương phản trên nền mờ, tăng blur khi nền rối, dùng tiết chế.
maintainers:
- '@bynne2602'
visual_traits:
  color: nền gradient đậm hoặc ảnh; kính trắng 60–75% (light) / tối 60% (dark)
  surface: 'backdrop-filter: blur(16px) saturate(1.4)'
  border: 1px trắng 40%
  shadow: mềm, rộng
  radius: 20–28px
  typography: sans đậm vừa, chữ đặc trên kính
  imagery: gradient, blob, ảnh mờ
token_preset: glass
era: 2020–nay (Apple visionOS / Liquid Glass phổ biến lại)
pairs_well_with:
- sty.aurora-gradient
- sty.dark-tech
conflicts_with:
- sty.neo-brutalism
- sty.swiss
performance_cost: high
a11y_risks:
- chữ trên kính mất contrast khi nền phía sau thay đổi
- blur nặng gây giật trên máy yếu
- cần fallback khi prefers-reduced-transparency
checklist:
- Có fallback nền đặc
- ≤ 3 lớp blur
- Đo contrast trên nền xấu nhất
implementations:
  css: ".glass{background:var(--glass-bg);border:1px solid var(--glass-border);border-radius:var(--radius-xl);\n  -webkit-backdrop-filter:blur(var(--glass-blur)) saturate(var(--glass-saturate));backdrop-filter:blur(var(--glass-blur)) saturate(var(--glass-saturate))}\n@supports not (backdrop-filter:blur(1px)){.glass{background:var(--color-surface-raised)}}\n@media (prefers-reduced-transparency:reduce){.glass{background:var(--color-surface-raised);backdrop-filter:none}}"
---

# Glassmorphism · Kính mờ

## Tổng quan

> **Hạn chế (COL-07).** Chỉ cho lớp nổi tạm thời (thanh điều hướng khi cuộn, sheet, menu) trên nền ít chi tiết; chữ trên kính đạt 4.5:1 ở vùng xấu nhất; có fallback nền đặc. Không làm card nội dung bằng kính.

Lớp kính mờ trong suốt (backdrop blur) đặt trên gradient hoặc ảnh rực, viền sáng mảnh.

## Khi nào dùng / không dùng

**Dùng khi**

- nav/badge nổi trên ảnh, hero landing, widget

**Không dùng khi**

- bảng dữ liệu, form dài
- thiết bị yếu / nhiều lớp blur chồng nhau

## Giải phẫu & biến thể

**Đặc trưng thị giác:**
- color: nền gradient đậm hoặc ảnh; kính trắng 60–75% (light) / tối 60% (dark)
- surface: backdrop-filter: blur(16px) saturate(1.4)
- border: 1px trắng 40%
- shadow: mềm, rộng
- radius: 20–28px
- typography: sans đậm vừa, chữ đặc trên kính
- imagery: gradient, blob, ảnh mờ

**Token preset:** `tokens/presets/glass.tokens.json`

**Thời kỳ:** 2020–nay (Apple visionOS / Liquid Glass phổ biến lại)

**Hợp với:** `sty.aurora-gradient`, `sty.dark-tech`

**Kỵ:** `sty.neo-brutalism`, `sty.swiss`

**Chi phí hiệu năng:** high

## Theo nền tảng

- **iOS / iPadOS**: dùng Material hệ thống (.ultraThinMaterial…) thay vì tự blur
- **Windows**: Acrylic/Mica là vật liệu hệ thống tương đương
- **Web**: @supports (backdrop-filter) + fallback nền đặc; tối đa 2–3 lớp blur trên màn

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**css**

```css
.glass{background:var(--glass-bg);border:1px solid var(--glass-border);border-radius:var(--radius-xl);
  -webkit-backdrop-filter:blur(var(--glass-blur)) saturate(var(--glass-saturate));backdrop-filter:blur(var(--glass-blur)) saturate(var(--glass-saturate))}
@supports not (backdrop-filter:blur(1px)){.glass{background:var(--color-surface-raised)}}
@media (prefers-reduced-transparency:reduce){.glass{background:var(--color-surface-raised);backdrop-filter:none}}
```

## Checklist

- [ ] Có fallback nền đặc
- [ ] ≤ 3 lớp blur
- [ ] Đo contrast trên nền xấu nhất

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs sty.glassmorphism --all`.
