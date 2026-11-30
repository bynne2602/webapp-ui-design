---
id: mot.skeleton-shimmer
kind: motion
subtype: effect
name: Skeleton Shimmer
name_vi: Hiệu ứng ánh chạy khung chờ
aliases:
- shimmer
- loading shimmer
- pulse
summary: Subtle moving highlight across skeleton blocks to signal activity.
summary_vi: Vệt sáng nhẹ chạy qua khối skeleton để báo hệ thống đang hoạt động.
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
- loading
- effect
use_when:
- cmp.skeleton
avoid_when:
- tải < 300ms
related:
- cmp.skeleton
- ptn.loading-state
anti_patterns:
- anti.motion-without-reduced-fallback
tokens:
- color.surface.sunken
references:
- ref-000014
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Skeleton Screens 101
  url: https://www.nngroup.com/articles/skeleton-screens/
  type: research
  accessed: '2026-11-28'
  note: Skeleton cho tải toàn trang < 10 giây và phải giống bố cục thật.
maintainers:
- '@bynne2602'
trigger: trạng thái loading
duration_token: motion.duration.slower
easing_token: motion.easing.linear
properties:
- background-position
choreography: 1 vệt, 1.2–1.6s mỗi vòng, đồng bộ cho mọi khối (một gradient phủ chung)
reduced_motion_fallback: Khối tĩnh hoặc pulse opacity rất chậm (2s) giữa 0.6–1.
checklist:
- Tắt khi reduced motion
implementations:
  css: '.sk{background:linear-gradient(90deg,var(--color-surface-sunken) 25%,var(--color-bg-subtle) 50%,var(--color-surface-sunken) 75%) 0 0/200% 100%;border-radius:var(--radius-sm)}

    @media (prefers-reduced-motion:no-preference){.sk{animation:sk 1.4s linear infinite}}@keyframes sk{to{background-position:-200% 0}}'
---

# Skeleton Shimmer · Hiệu ứng ánh chạy khung chờ

## Tổng quan

Vệt sáng nhẹ chạy qua khối skeleton để báo hệ thống đang hoạt động.

## Khi nào dùng / không dùng

**Dùng khi**

- cmp.skeleton

**Không dùng khi**

- tải < 300ms

## Giải phẫu & biến thể

**Loại:** effect · **Kích hoạt:** trạng thái loading

**Thời lượng:** `motion.duration.slower` · **Easing:** `motion.easing.linear`

**Thuộc tính animate:** background-position

**Biên đạo:** 1 vệt, 1.2–1.6s mỗi vòng, đồng bộ cho mọi khối (một gradient phủ chung)

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Bình thường: chạy theo `trạng thái loading`. Reduced motion: Khối tĩnh hoặc pulse opacity rất chậm (2s) giữa 0.6–1.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**css**

```css
.sk{background:linear-gradient(90deg,var(--color-surface-sunken) 25%,var(--color-bg-subtle) 50%,var(--color-surface-sunken) 75%) 0 0/200% 100%;border-radius:var(--radius-sm)}
@media (prefers-reduced-motion:no-preference){.sk{animation:sk 1.4s linear infinite}}@keyframes sk{to{background-position:-200% 0}}
```

## Checklist

- [ ] Tắt khi reduced motion

## Reference tiêu biểu

- `ref-000014` — Thư viện hiệu ứng chữ & chuyển động
