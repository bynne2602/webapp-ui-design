---
id: mot.button-press
kind: motion
subtype: micro-interaction
name: Button Press
name_vi: Phản hồi nhấn nút
aliases:
- tap feedback
- press state
- ripple
- haptic
summary: 'Immediate (<100ms) press feedback: slight scale/darken, ripple on Android, haptic on key actions.'
summary_vi: 'Phản hồi nhấn tức thì (< 100ms): thu nhỏ/tối nhẹ, ripple trên Android, rung nhẹ cho hành động quan trọng.'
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
- micro-interaction
- feedback
use_when:
- mọi control bấm được
avoid_when:
- —
related:
- cmp.button
- int.long-press
- mot.duration-scale
anti_patterns:
- anti.motion-without-reduced-fallback
tokens:
- motion.duration.fast
platform_overrides:
  android:
    notes:
    - ripple của hệ thống (indication)
  ios:
    notes:
    - highlight tối/mờ; UIImpactFeedbackGenerator cho hành động quan trọng
references:
- ref-000014
- ref-000015
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: 'NN/g — Executing UX Animations: Duration'
  url: https://www.nngroup.com/articles/animation-duration/
  type: research
  accessed: '2026-11-28'
  note: Thường 100–500 ms, ngắn hơn cho phần tử hay xuất hiện; tôn trọng giảm chuyển động.
maintainers:
- '@bynne2602'
trigger: :active / pointerdown
duration_token: motion.duration.fast
easing_token: motion.easing.standard
properties:
- transform
- background-color
choreography: 'xuống: scale .97–.98 trong 80–120ms; lên: về 1 trong 150ms'
reduced_motion_fallback: Chỉ đổi màu nền, không scale.
checklist:
- Phản hồi < 100ms
implementations:
  css: '.btn{transition:transform var(--motion-duration-fast) var(--motion-easing-standard),background-color var(--motion-duration-fast)}

    .btn:active{transform:scale(.97)}

    @media (prefers-reduced-motion:reduce){.btn:active{transform:none}}'
---

# Button Press · Phản hồi nhấn nút

## Tổng quan

Phản hồi nhấn tức thì (< 100ms): thu nhỏ/tối nhẹ, ripple trên Android, rung nhẹ cho hành động quan trọng.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi control bấm được

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Loại:** micro-interaction · **Kích hoạt:** :active / pointerdown

**Thời lượng:** `motion.duration.fast` · **Easing:** `motion.easing.standard`

**Thuộc tính animate:** transform, background-color

**Biên đạo:** xuống: scale .97–.98 trong 80–120ms; lên: về 1 trong 150ms

## Theo nền tảng

- **Android**: ripple của hệ thống (indication)
- **iOS / iPadOS**: highlight tối/mờ; UIImpactFeedbackGenerator cho hành động quan trọng

## Trạng thái

Bình thường: chạy theo `:active / pointerdown`. Reduced motion: Chỉ đổi màu nền, không scale.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**css**

```css
.btn{transition:transform var(--motion-duration-fast) var(--motion-easing-standard),background-color var(--motion-duration-fast)}
.btn:active{transform:scale(.97)}
@media (prefers-reduced-motion:reduce){.btn:active{transform:none}}
```

## Checklist

- [ ] Phản hồi < 100ms

## Reference tiêu biểu

- `ref-000014` — Thư viện hiệu ứng chữ & chuyển động
- `ref-000015` — Hover & cursor: nút letter-roll, magnetic
