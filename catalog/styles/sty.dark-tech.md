---
id: sty.dark-tech
kind: style
name: Dark Tech
name_vi: Công nghệ tối
aliases:
- dark ui
- tech dark
- dev tool aesthetic
summary: Near-black backgrounds, off-white text, 5–12% white surfaces/borders, one vivid accent, grotesk + mono.
summary_vi: Nền gần đen, chữ trắng ngà, bề mặt/viền trắng 5–12%, một màu nhấn chói, grotesk + mono.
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
- dark-tech
themes:
- dark
tags:
- style
- dark
- saas
- developer
use_when:
- AI, dev tool, SaaS kỹ thuật, nhạc/phim
avoid_when:
- y tế, giáo dục trẻ em, người lớn tuổi
related:
- fnd.dark-mode
- ind.saas
- lay.landing-page
anti_patterns:
- anti.low-contrast-text
references:
- ref-000001
- ref-000002
- ref-000005
- ref-000006
- ref-000007
- ref-000008
sources:
- title: webapp-ui-design — visual style research
  url: own:webflow-research/04-visual-style.md
  type: own
maintainers:
- '@bynne2602'
visual_traits:
  color: '#0b0b0b nền, #f2f2f0 chữ, accent lime/xanh'
  surface: trắng 5% trên nền
  border: trắng 8–12%
  shadow: glow nhẹ
  radius: 0–12px
  typography: Inter/Geist + Geist Mono nhãn UPPERCASE
  imagery: UI sản phẩm, grid lines, noise
token_preset: minimal
era: 2019–nay
pairs_well_with:
- sty.bento
- sty.aurora-gradient
- sty.minimal
conflicts_with:
- sty.claymorphism
- sty.warm-light
performance_cost: low
a11y_risks:
- chữ phụ trắng 40–50% thường < 4.5:1 → tối thiểu 60%
- accent chói gây lóa nếu dùng diện rộng
checklist:
- Chữ phụ ≥ 60% opacity
- Accent dùng < 10% diện tích
---

# Dark Tech · Công nghệ tối

## Tổng quan

Nền gần đen, chữ trắng ngà, bề mặt/viền trắng 5–12%, một màu nhấn chói, grotesk + mono.

## Khi nào dùng / không dùng

**Dùng khi**

- AI, dev tool, SaaS kỹ thuật, nhạc/phim

**Không dùng khi**

- y tế, giáo dục trẻ em, người lớn tuổi

## Giải phẫu & biến thể

**Đặc trưng thị giác:**
- color: #0b0b0b nền, #f2f2f0 chữ, accent lime/xanh
- surface: trắng 5% trên nền
- border: trắng 8–12%
- shadow: glow nhẹ
- radius: 0–12px
- typography: Inter/Geist + Geist Mono nhãn UPPERCASE
- imagery: UI sản phẩm, grid lines, noise

**Token preset:** `tokens/presets/minimal.tokens.json`

**Thời kỳ:** 2019–nay

**Hợp với:** `sty.bento`, `sty.aurora-gradient`, `sty.minimal`

**Kỵ:** `sty.claymorphism`, `sty.warm-light`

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

- [ ] Chữ phụ ≥ 60% opacity
- [ ] Accent dùng < 10% diện tích

## Reference tiêu biểu

- `ref-000001` — Lumen — landing SaaS AI (demo tự viết)
- `ref-000002` — Lumen — landing SaaS AI, mobile
- `ref-000005` — Nhịp — dashboard: sidebar, KPI, sparkline
- `ref-000006` — Nhịp — dashboard, mobile
- `ref-000007` — Thư viện form: floating label, input đặc biệt
- `ref-000008` — Thư viện form, mobile
