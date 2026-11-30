---
id: mot.reduced-motion
kind: motion
subtype: principle
name: Reduced Motion
name_vi: Giảm chuyển động
aliases:
- prefers-reduced-motion
- accessibility motion
- vestibular
summary: Every motion has a reduced alternative honoring OS settings; essential motion becomes fades or instant changes.
summary_vi: Mọi chuyển động có phương án giảm theo thiết lập hệ điều hành; chuyển động cần thiết đổi thành fade hoặc đổi tức thì.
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
- accessibility
- core
use_when:
- luôn luôn
avoid_when:
- —
related:
- a11y.wcag-22-aa
- mot.duration-scale
- mot.parallax
- mot.scroll-reveal
anti_patterns:
- anti.motion-without-reduced-fallback
- anti.auto-advancing-carousel
tokens:
- motion.duration
platform_overrides:
  ios:
    notes:
    - '@Environment(\.accessibilityReduceMotion)'
  android:
    notes:
    - Settings.Global.ANIMATOR_DURATION_SCALE = 0 khi Remove animations
  web:
    notes:
    - '@media (prefers-reduced-motion: reduce) và matchMedia trong JS'
references:
- ref-000031
sources:
- title: Understanding SC 2.3.3 Animation from Interactions
  url: https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html
  type: guideline
maintainers:
- '@bynne2602'
trigger: 'prefers-reduced-motion: reduce / Reduce Motion (iOS) / Remove animations (Android)'
properties:
- mọi thuộc tính
choreography: 'giữ: crossfade ngắn, đổi màu, progress; bỏ: parallax, zoom, slide xa, autoplay, scroll-linked'
reduced_motion_fallback: Thay bằng crossfade ≤ 150ms hoặc đổi trạng thái tức thì; không dịch chuyển, không scale.
checklist:
- uid check motion pass
- Nội dung tự chạy > 5s có nút dừng
implementations:
  css: |-
    @media (prefers-reduced-motion: reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}
  swiftui: |-
    @Environment(\.accessibilityReduceMotion) var reduceMotion
    .animation(reduceMotion ? nil : .snappy, value: isOpen)
---

# Reduced Motion · Giảm chuyển động

## Tổng quan

Mọi chuyển động có phương án giảm theo thiết lập hệ điều hành; chuyển động cần thiết đổi thành fade hoặc đổi tức thì.

## Khi nào dùng / không dùng

**Dùng khi**

- luôn luôn

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Loại:** principle · **Kích hoạt:** prefers-reduced-motion: reduce / Reduce Motion (iOS) / Remove animations (Android)

**Thuộc tính animate:** mọi thuộc tính

**Biên đạo:** giữ: crossfade ngắn, đổi màu, progress; bỏ: parallax, zoom, slide xa, autoplay, scroll-linked

## Theo nền tảng

- **iOS / iPadOS**: @Environment(\.accessibilityReduceMotion)
- **Android**: Settings.Global.ANIMATOR_DURATION_SCALE = 0 khi Remove animations
- **Web**: @media (prefers-reduced-motion: reduce) và matchMedia trong JS

## Trạng thái

Bình thường: chạy theo `prefers-reduced-motion: reduce / Reduce Motion (iOS) / Remove animations (Android)`. Reduced motion: Thay bằng crossfade ≤ 150ms hoặc đổi trạng thái tức thì; không dịch chuyển, không scale.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**css**

```css
@media (prefers-reduced-motion: reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}
```

**swiftui**

```swift
@Environment(\.accessibilityReduceMotion) var reduceMotion
.animation(reduceMotion ? nil : .snappy, value: isOpen)
```

## Checklist

- [ ] uid check motion pass
- [ ] Nội dung tự chạy > 5s có nút dừng

## Reference tiêu biểu

- `ref-000031` — W3C — Understanding Animation from Interactions
