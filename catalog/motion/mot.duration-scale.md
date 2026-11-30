---
id: mot.duration-scale
kind: motion
subtype: duration
name: Duration Scale
name_vi: Thang thời lượng
aliases:
- animation duration
- timing
- thời lượng
summary: 'Durations scale with distance and size: 100–200ms micro, 200–300ms component, 300–500ms screen; marketing reveals up to 800ms.'
summary_vi: 'Thời lượng tăng theo quãng đường và kích thước: 100–200ms micro, 200–300ms component, 300–500ms chuyển màn; reveal marketing tới 800ms.'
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
tags:
- motion
- tokens
- core
use_when:
- đặt thời lượng cho mọi chuyển động
avoid_when:
- —
related:
- mot.easing-standard
- mot.reduced-motion
- ux.cognitive-load
anti_patterns:
- anti.motion-without-reduced-fallback
tokens:
- motion.duration
form_factor_overrides:
  phone:
    notes:
    - quãng đường ngắn hơn → thời lượng ngắn hơn ~20% so với tablet
  desktop:
    notes:
    - UI desktop nên nhanh hơn mobile (150–250ms)
  watch:
    notes:
    - rất ngắn, ≤ 200ms
references:
- ref-000030
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Easing and duration
  url: https://m3.material.io/styles/motion/easing-and-duration/tokens-specs
  type: guideline
  accessed: '2026-11-28'
  note: Token easing/duration của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
trigger: bất kỳ
duration_token: motion.duration.base
properties:
- transition-duration
choreography: micro (hover, press) fast 120ms · toggle/tooltip base 200ms · dialog/sheet moderate 300ms · màn hình slow 450ms · reveal marketing 800ms
reduced_motion_fallback: Đặt mọi duration về 0ms (tokens.css đã làm trong @media prefers-reduced-motion) trừ crossfade ngắn.
checklist:
- Phản hồi UI ≤ 300ms
- Không chặn thao tác khi đang animate
---

# Duration Scale · Thang thời lượng

## Tổng quan

Thời lượng tăng theo quãng đường và kích thước: 100–200ms micro, 200–300ms component, 300–500ms chuyển màn; reveal marketing tới 800ms.

## Khi nào dùng / không dùng

**Dùng khi**

- đặt thời lượng cho mọi chuyển động

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Loại:** duration · **Kích hoạt:** bất kỳ

**Thời lượng:** `motion.duration.base`

**Thuộc tính animate:** transition-duration

**Biên đạo:** micro (hover, press) fast 120ms · toggle/tooltip base 200ms · dialog/sheet moderate 300ms · màn hình slow 450ms · reveal marketing 800ms

## Theo nền tảng

- **phone**: quãng đường ngắn hơn → thời lượng ngắn hơn ~20% so với tablet
- **desktop**: UI desktop nên nhanh hơn mobile (150–250ms)
- **watch**: rất ngắn, ≤ 200ms

## Trạng thái

Bình thường: chạy theo `bất kỳ`. Reduced motion: Đặt mọi duration về 0ms (tokens.css đã làm trong @media prefers-reduced-motion) trừ crossfade ngắn.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Phản hồi UI ≤ 300ms
- [ ] Không chặn thao tác khi đang animate

## Reference tiêu biểu

- `ref-000030` — Material 3 — Easing and duration
