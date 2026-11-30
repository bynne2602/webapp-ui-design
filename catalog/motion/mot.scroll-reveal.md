---
id: mot.scroll-reveal
kind: motion
subtype: effect
name: Scroll Reveal
name_vi: Hiện dần khi cuộn
aliases:
- reveal on scroll
- fade up
- scroll animation
- data-reveal
summary: Content fades/rises slightly as it enters the viewport, once, with small stagger.
summary_vi: Nội dung mờ dần và nhích lên nhẹ khi vào khung nhìn, chỉ một lần, có stagger nhỏ.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
platforms:
- web
form_factors:
- any
tags:
- motion
- marketing
- effect
- scroll
use_when:
- landing, portfolio
avoid_when:
- app/dashboard (người dùng cần nội dung ngay)
- nội dung trên màn đầu (LCP)
related:
- lay.landing-page
- mot.parallax
- mot.duration-scale
anti_patterns:
- anti.motion-without-reduced-fallback
- anti.scroll-jacking
tokens:
- motion.duration.reveal
- motion.easing.expo-out
- motion.distance.md
references:
- ref-000001
- ref-000014
- ref-000016
- ref-000096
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
trigger: IntersectionObserver ≥ 15% hiển thị
duration_token: motion.duration.reveal
easing_token: motion.easing.expo-out
properties:
- opacity
- transform
choreography: translateY 24px → 0, opacity 0 → 1; stagger 60–80ms giữa phần tử con; chạy 1 lần
reduced_motion_fallback: Hiện ngay (không ẩn ban đầu). Nội dung không bao giờ bị ẩn nếu JS lỗi.
checklist:
- Không ẩn nội dung khi không có JS
- Chạy một lần
- Không áp cho màn đầu
implementations:
  html-css: '<section data-reveal>…</section>

    <style>@media (prefers-reduced-motion:no-preference){.js [data-reveal]{opacity:0;transform:translateY(var(--motion-distance-md));transition:opacity var(--motion-duration-reveal) var(--motion-easing-expo-out),transform var(--motion-duration-reveal) var(--motion-easing-expo-out)}

    .js [data-reveal].is-in{opacity:1;transform:none}}</style>

    <script>document.documentElement.classList.add(''js'');

    const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add(''is-in'');io.unobserve(e.target)}}),{threshold:.15});

    document.querySelectorAll(''[data-reveal]'').forEach(el=>io.observe(el));</script>'
---

# Scroll Reveal · Hiện dần khi cuộn

## Tổng quan

Nội dung mờ dần và nhích lên nhẹ khi vào khung nhìn, chỉ một lần, có stagger nhỏ.

## Khi nào dùng / không dùng

**Dùng khi**

- landing, portfolio

**Không dùng khi**

- app/dashboard (người dùng cần nội dung ngay)
- nội dung trên màn đầu (LCP)

## Giải phẫu & biến thể

**Loại:** effect · **Kích hoạt:** IntersectionObserver ≥ 15% hiển thị

**Thời lượng:** `motion.duration.reveal` · **Easing:** `motion.easing.expo-out`

**Thuộc tính animate:** opacity, transform

**Biên đạo:** translateY 24px → 0, opacity 0 → 1; stagger 60–80ms giữa phần tử con; chạy 1 lần

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Bình thường: chạy theo `IntersectionObserver ≥ 15% hiển thị`. Reduced motion: Hiện ngay (không ẩn ban đầu). Nội dung không bao giờ bị ẩn nếu JS lỗi.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**html-css**

```html
<section data-reveal>…</section>
<style>@media (prefers-reduced-motion:no-preference){.js [data-reveal]{opacity:0;transform:translateY(var(--motion-distance-md));transition:opacity var(--motion-duration-reveal) var(--motion-easing-expo-out),transform var(--motion-duration-reveal) var(--motion-easing-expo-out)}
.js [data-reveal].is-in{opacity:1;transform:none}}</style>
<script>document.documentElement.classList.add('js');
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target)}}),{threshold:.15});
document.querySelectorAll('[data-reveal]').forEach(el=>io.observe(el));</script>
```

## Checklist

- [ ] Không ẩn nội dung khi không có JS
- [ ] Chạy một lần
- [ ] Không áp cho màn đầu

## Reference tiêu biểu

- `ref-000001` — Lumen — landing SaaS AI (demo tự viết)
- `ref-000014` — Thư viện hiệu ứng chữ & chuyển động
- `ref-000016` — Scroll: reveal + stagger, parallax
- `ref-000096` — Umbrel — tiêu đề chuyển thành ảnh thiết bị khi cuộn
