---
id: mot.parallax
kind: motion
subtype: effect
name: Parallax
name_vi: Thị sai
aliases:
- parallax scroll
- depth scroll
summary: Background layers move slower than foreground on scroll to add depth; keep subtle.
summary_vi: Lớp nền di chuyển chậm hơn lớp trước khi cuộn để tạo chiều sâu; giữ ở mức nhẹ.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
platforms:
- web
form_factors:
- tablet
- desktop
tags:
- motion
- marketing
- effect
- scroll
use_when:
- hero ảnh lớn, storytelling
avoid_when:
- mobile (giật, tốn pin)
- nội dung chữ dày
related:
- mot.scroll-reveal
- sty.aurora-gradient
- lay.landing-page
anti_patterns:
- anti.scroll-jacking
- anti.motion-without-reduced-fallback
tokens:
- motion.easing.linear
references:
- ref-000016
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 2.3.3 Animation from Interactions
  url: https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html
  type: spec
  accessed: '2026-11-28'
  note: Cho tắt animation không thiết yếu; tôn trọng giảm chuyển động.
maintainers:
- '@bynne2602'
trigger: scroll (scroll-driven animation hoặc rAF)
easing_token: motion.easing.linear
properties:
- transform
choreography: hệ số 0.1–0.3; chỉ transform, không đổi top/background-position
reduced_motion_fallback: Ảnh tĩnh, không dịch chuyển theo cuộn.
checklist:
- Tắt trên reduced motion
- Hệ số nhỏ
- Không trên mobile
implementations:
  css: '@media (prefers-reduced-motion:no-preference){@supports (animation-timeline:scroll()){

    .parallax{animation:px linear both;animation-timeline:view();animation-range:entry 0% exit 100%}

    @keyframes px{from{transform:translateY(-8%)}to{transform:translateY(8%)}}}}'
---

# Parallax · Thị sai

## Tổng quan

Lớp nền di chuyển chậm hơn lớp trước khi cuộn để tạo chiều sâu; giữ ở mức nhẹ.

## Khi nào dùng / không dùng

**Dùng khi**

- hero ảnh lớn, storytelling

**Không dùng khi**

- mobile (giật, tốn pin)
- nội dung chữ dày

## Giải phẫu & biến thể

**Loại:** effect · **Kích hoạt:** scroll (scroll-driven animation hoặc rAF)

**Thuộc tính animate:** transform

**Biên đạo:** hệ số 0.1–0.3; chỉ transform, không đổi top/background-position

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Bình thường: chạy theo `scroll (scroll-driven animation hoặc rAF)`. Reduced motion: Ảnh tĩnh, không dịch chuyển theo cuộn.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**css**

```css
@media (prefers-reduced-motion:no-preference){@supports (animation-timeline:scroll()){
.parallax{animation:px linear both;animation-timeline:view();animation-range:entry 0% exit 100%}
@keyframes px{from{transform:translateY(-8%)}to{transform:translateY(8%)}}}}
```

## Checklist

- [ ] Tắt trên reduced motion
- [ ] Hệ số nhỏ
- [ ] Không trên mobile

## Reference tiêu biểu

- `ref-000016` — Scroll: reveal + stagger, parallax
