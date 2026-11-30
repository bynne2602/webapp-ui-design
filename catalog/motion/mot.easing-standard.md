---
id: mot.easing-standard
kind: motion
subtype: easing
name: Standard Easing
name_vi: Easing chuẩn
aliases:
- easing curves
- cubic-bezier
- đường cong chuyển động
summary: 'A small set of named curves: standard for on-screen changes, decelerate for entering, accelerate for exiting.'
summary_vi: 'Bộ đường cong có tên: standard cho thay đổi trong màn, decelerate khi xuất hiện, accelerate khi rời đi.'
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
- mọi animation UI
avoid_when:
- linear cho chuyển động vật thể (chỉ dùng cho progress/marquee)
related:
- mot.duration-scale
- mot.reduced-motion
- mot.screen-push
anti_patterns:
- anti.motion-without-reduced-fallback
tokens:
- motion.easing
platform_overrides:
  ios:
    notes:
    - ưu tiên spring hệ thống (.smooth, .snappy) thay vì cubic-bezier
  android:
    notes:
    - 'Material 3: emphasized / standard easing + duration tokens'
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
easing_token: motion.easing.standard
properties:
- transform
- opacity
choreography: 'vào: decelerate / emphasized-decelerate; ra: accelerate (nhanh hơn vào ~20–30%); trong màn: standard'
reduced_motion_fallback: Giữ easing nhưng bỏ dịch chuyển; chỉ còn opacity hoặc tức thì.
checklist:
- ≤ 4 easing trong cả sản phẩm
- Ra nhanh hơn vào
implementations:
  css: ':root{--ease-standard:cubic-bezier(.2,0,0,1);--ease-decelerate:cubic-bezier(0,0,.2,1);--ease-accelerate:cubic-bezier(.4,0,1,1)}

    .enter{transition:opacity var(--motion-duration-moderate) var(--ease-decelerate),transform var(--motion-duration-moderate) var(--ease-decelerate)}'
  swiftui: withAnimation(.snappy) { isOpen.toggle() }
  compose: animateFloatAsState(target, animationSpec = tween(300, easing = FastOutSlowInEasing))
---

# Standard Easing · Easing chuẩn

## Tổng quan

Bộ đường cong có tên: standard cho thay đổi trong màn, decelerate khi xuất hiện, accelerate khi rời đi.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi animation UI

**Không dùng khi**

- linear cho chuyển động vật thể (chỉ dùng cho progress/marquee)

## Giải phẫu & biến thể

**Loại:** easing · **Kích hoạt:** bất kỳ

**Thuộc tính animate:** transform, opacity

**Biên đạo:** vào: decelerate / emphasized-decelerate; ra: accelerate (nhanh hơn vào ~20–30%); trong màn: standard

## Theo nền tảng

- **iOS / iPadOS**: ưu tiên spring hệ thống (.smooth, .snappy) thay vì cubic-bezier
- **Android**: Material 3: emphasized / standard easing + duration tokens

## Trạng thái

Bình thường: chạy theo `bất kỳ`. Reduced motion: Giữ easing nhưng bỏ dịch chuyển; chỉ còn opacity hoặc tức thì.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**css**

```css
:root{--ease-standard:cubic-bezier(.2,0,0,1);--ease-decelerate:cubic-bezier(0,0,.2,1);--ease-accelerate:cubic-bezier(.4,0,1,1)}
.enter{transition:opacity var(--motion-duration-moderate) var(--ease-decelerate),transform var(--motion-duration-moderate) var(--ease-decelerate)}
```

**swiftui**

```swift
withAnimation(.snappy) { isOpen.toggle() }
```

**compose**

```kotlin
animateFloatAsState(target, animationSpec = tween(300, easing = FastOutSlowInEasing))
```

## Checklist

- [ ] ≤ 4 easing trong cả sản phẩm
- [ ] Ra nhanh hơn vào

## Reference tiêu biểu

- `ref-000030` — Material 3 — Easing and duration
