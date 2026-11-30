---
id: mot.screen-push
kind: motion
subtype: transition
name: Screen Push
name_vi: Chuyển màn đẩy
aliases:
- push navigation
- slide transition
- page transition
summary: 'Hierarchical forward/back transition: new screen slides in from the trailing edge, back reverses.'
summary_vi: 'Chuyển màn theo cấp: màn mới trượt vào từ cạnh cuối, quay lại thì đảo chiều.'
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
- ios
- android
- web
form_factors:
- phone
- tablet
tags:
- motion
- transition
- navigation
- mobile
use_when:
- điều hướng sâu trong stack
avoid_when:
- đổi tab ngang hàng (dùng crossfade/không animate)
related:
- mot.shared-element
- int.swipe-actions
- cmp.top-app-bar
anti_patterns:
- anti.motion-without-reduced-fallback
tokens:
- motion.duration.slow
platform_overrides:
  ios:
    notes:
    - NavigationStack tự xử lý; vuốt từ mép trái để back (đừng chặn)
  android:
    notes:
    - 'predictive back animation (Android 14+): hỗ trợ xem trước khi vuốt back'
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Apple HIG — Motion
  url: https://developer.apple.com/design/human-interface-guidelines/motion
  type: guideline
  accessed: '2026-11-28'
  note: Trang hướng dẫn chuyển động của Apple (render bằng JS).
maintainers:
- '@bynne2602'
trigger: push / pop trong navigation stack
duration_token: motion.duration.slow
easing_token: motion.easing.standard
properties:
- transform
- opacity
choreography: màn cũ dịch nhẹ 30% + tối đi; màn mới trượt 100%; RTL đảo hướng
reduced_motion_fallback: Crossfade 150ms hoặc chuyển tức thì.
checklist:
- Không chặn back gesture
- Hỗ trợ RTL
---

# Screen Push · Chuyển màn đẩy

## Tổng quan

Chuyển màn theo cấp: màn mới trượt vào từ cạnh cuối, quay lại thì đảo chiều.

## Khi nào dùng / không dùng

**Dùng khi**

- điều hướng sâu trong stack

**Không dùng khi**

- đổi tab ngang hàng (dùng crossfade/không animate)

## Giải phẫu & biến thể

**Loại:** transition · **Kích hoạt:** push / pop trong navigation stack

**Thời lượng:** `motion.duration.slow` · **Easing:** `motion.easing.standard`

**Thuộc tính animate:** transform, opacity

**Biên đạo:** màn cũ dịch nhẹ 30% + tối đi; màn mới trượt 100%; RTL đảo hướng

## Theo nền tảng

- **iOS / iPadOS**: NavigationStack tự xử lý; vuốt từ mép trái để back (đừng chặn)
- **Android**: predictive back animation (Android 14+): hỗ trợ xem trước khi vuốt back

## Trạng thái

Bình thường: chạy theo `push / pop trong navigation stack`. Reduced motion: Crossfade 150ms hoặc chuyển tức thì.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Không chặn back gesture
- [ ] Hỗ trợ RTL

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs mot.screen-push --all`.
