---
id: mot.shared-element
kind: motion
subtype: transition
name: Shared Element Transition
name_vi: Chuyển cảnh phần tử chung
aliases:
- hero transition
- matched geometry
- view transition
- container transform
summary: An element morphs from its position in one view to the next (thumbnail → detail), preserving context.
summary_vi: Một phần tử biến hình từ vị trí ở màn này sang màn kế (ảnh nhỏ → chi tiết), giữ được ngữ cảnh.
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
- transition
- navigation
use_when:
- mở chi tiết từ card/ảnh trong list
avoid_when:
- chuyển giữa các khu vực không liên quan (tab)
related:
- mot.screen-push
- lay.master-detail
- cmp.card
anti_patterns:
- anti.motion-without-reduced-fallback
tokens:
- motion.duration.slow
platform_overrides:
  ios:
    notes:
    - matchedGeometryEffect / .navigationTransition(.zoom)
  android:
    notes:
    - SharedTransitionLayout (Compose) / container transform
  web:
    notes:
    - View Transitions API (view-transition-name), có fallback khi không hỗ trợ
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Android Developers — Shared element transitions in Compose
  url: https://developer.android.com/develop/ui/compose/animation/shared-elements
  type: guideline
  accessed: '2026-11-28'
  note: Bọc trong SharedTransitionLayout với AnimatedContent/NavHost; khoá chung duy nhất theo kiểu dữ liệu.
maintainers:
- '@bynne2602'
trigger: điều hướng list → detail
duration_token: motion.duration.slow
easing_token: motion.easing.emphasized-decelerate
properties:
- transform
- border-radius
- opacity
- clip-path
choreography: phần tử chung bay trước; nội dung mới fade-in sau 50–100ms; back đảo ngược
reduced_motion_fallback: Crossfade 150ms giữa hai màn, không biến hình.
checklist:
- Có fallback
- Back đảo ngược đúng
implementations:
  css: '/* View Transitions cùng trang (SPA): document.startViewTransition(() => render()) */

    .thumb{view-transition-name:var(--vt-name)}

    ::view-transition-group(*){animation-duration:var(--motion-duration-slow);animation-timing-function:var(--motion-easing-emphasized-decelerate)}

    @media (prefers-reduced-motion:reduce){::view-transition-group(*),::view-transition-old(*),::view-transition-new(*){animation:none!important}}'
---

# Shared Element Transition · Chuyển cảnh phần tử chung

## Tổng quan

Một phần tử biến hình từ vị trí ở màn này sang màn kế (ảnh nhỏ → chi tiết), giữ được ngữ cảnh.

## Khi nào dùng / không dùng

**Dùng khi**

- mở chi tiết từ card/ảnh trong list

**Không dùng khi**

- chuyển giữa các khu vực không liên quan (tab)

## Giải phẫu & biến thể

**Loại:** transition · **Kích hoạt:** điều hướng list → detail

**Thời lượng:** `motion.duration.slow` · **Easing:** `motion.easing.emphasized-decelerate`

**Thuộc tính animate:** transform, border-radius, opacity, clip-path

**Biên đạo:** phần tử chung bay trước; nội dung mới fade-in sau 50–100ms; back đảo ngược

## Theo nền tảng

- **iOS / iPadOS**: matchedGeometryEffect / .navigationTransition(.zoom)
- **Android**: SharedTransitionLayout (Compose) / container transform
- **Web**: View Transitions API (view-transition-name), có fallback khi không hỗ trợ

## Trạng thái

Bình thường: chạy theo `điều hướng list → detail`. Reduced motion: Crossfade 150ms giữa hai màn, không biến hình.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**css**

```css
/* View Transitions cùng trang (SPA): document.startViewTransition(() => render()) */
.thumb{view-transition-name:var(--vt-name)}
::view-transition-group(*){animation-duration:var(--motion-duration-slow);animation-timing-function:var(--motion-easing-emphasized-decelerate)}
@media (prefers-reduced-motion:reduce){::view-transition-group(*),::view-transition-old(*),::view-transition-new(*){animation:none!important}}
```

## Checklist

- [ ] Có fallback
- [ ] Back đảo ngược đúng

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs mot.shared-element --all`.
