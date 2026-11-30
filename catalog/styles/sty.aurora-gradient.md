---
id: sty.aurora-gradient
kind: style
name: Aurora Gradient
name_vi: Gradient cực quang
aliases:
- mesh gradient
- aurora
- glow gradient
- gradient blob
summary: Soft blurred multi-color gradients as ambient light behind content, often on dark backgrounds.
summary_vi: Gradient nhiều màu mờ làm ánh sáng nền phía sau nội dung, thường trên nền tối.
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
- aurora-gradient
themes:
- dark
- light
tags:
- style
- gradient
- visual-effect
- marketing
use_when:
- chỉ khi gradient là tài sản thương hiệu có thật (brand guideline quy định), tối đa một vùng mỗi trang
avoid_when:
- mặc định cho hero AI/SaaS (dấu hiệu "chất AI", xem skill/rules/10-anti-ai.md AI-01, AI-02)
- app thao tác hàng ngày
- phía sau chữ nhỏ
- nền gradient đa hue tím–xanh, hồng–cam
related:
- lay.landing-page
- mot.parallax
anti_patterns:
- anti.motion-without-reduced-fallback
references:
- ref-000001
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
visual_traits:
  color: 2–3 sắc (tím/xanh/hồng) trên nền tối
  surface: radial-gradient + blur 80–120px
  border: không
  shadow: glow
  radius: theo component
  typography: sans lớn, trắng ngà
  imagery: mockup sản phẩm phát sáng
token_preset: glass
era: 2021–nay
pairs_well_with:
- sty.glassmorphism
- sty.dark-tech
conflicts_with:
- sty.swiss
- sty.editorial
performance_cost: medium
a11y_risks:
- gradient động gây khó chịu → tôn trọng reduced motion
- chữ đè lên vùng sáng nhất mất contrast
checklist:
- Chữ không đè vùng sáng nhất
- Gradient tĩnh khi reduced motion
implementations:
  css: |-
    .aurora{position:relative;isolation:isolate}.aurora::before{content:"";position:absolute;inset:-20%;z-index:-1;filter:blur(90px);opacity:.55;
      background:radial-gradient(40% 40% at 30% 30%,var(--color-violet-500),transparent),radial-gradient(35% 35% at 70% 40%,var(--color-blue-500),transparent),radial-gradient(30% 30% at 50% 75%,var(--color-pink-500),transparent)}
---

# Aurora Gradient · Gradient cực quang

## Tổng quan

> **Hạn chế (COL-06, COL-07).** Không dùng làm mặc định. Phong cách này dễ làm giao diện trông "rẻ" và giống hàng loạt trang sinh tự động. Chỉ dùng khi thương hiệu thật sự sở hữu gradient đó; dùng một vùng, tĩnh, chữ không đè lên.

Gradient nhiều màu mờ làm ánh sáng nền phía sau nội dung, thường trên nền tối.

## Khi nào dùng / không dùng

**Dùng khi**

- hero AI/SaaS, launch page, waitlist

**Không dùng khi**

- app thao tác hàng ngày
- phía sau chữ nhỏ

## Giải phẫu & biến thể

**Đặc trưng thị giác:**
- color: 2–3 sắc (tím/xanh/hồng) trên nền tối
- surface: radial-gradient + blur 80–120px
- border: không
- shadow: glow
- radius: theo component
- typography: sans lớn, trắng ngà
- imagery: mockup sản phẩm phát sáng

**Token preset:** `tokens/presets/glass.tokens.json`

**Thời kỳ:** 2021–nay

**Hợp với:** `sty.glassmorphism`, `sty.dark-tech`

**Kỵ:** `sty.swiss`, `sty.editorial`

**Chi phí hiệu năng:** medium

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**css**

```css
.aurora{position:relative;isolation:isolate}.aurora::before{content:"";position:absolute;inset:-20%;z-index:-1;filter:blur(90px);opacity:.55;
  background:radial-gradient(40% 40% at 30% 30%,var(--color-violet-500),transparent),radial-gradient(35% 35% at 70% 40%,var(--color-blue-500),transparent),radial-gradient(30% 30% at 50% 75%,var(--color-pink-500),transparent)}
```

## Checklist

- [ ] Chữ không đè vùng sáng nhất
- [ ] Gradient tĩnh khi reduced motion

## Reference tiêu biểu

- `ref-000001` — Lumen — landing SaaS AI (demo tự viết)
