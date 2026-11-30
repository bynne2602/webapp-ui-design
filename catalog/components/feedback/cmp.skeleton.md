---
id: cmp.skeleton
kind: component
name: Skeleton
name_vi: Khung chờ
aliases:
- skeleton screen
- placeholder loading
- shimmer
summary: Gray placeholder shapes mirroring the incoming layout while content loads.
summary_vi: Khối xám mô phỏng bố cục sắp hiện trong lúc tải nội dung.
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
input_modes:
- touch
- pointer
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- feedback
- loading
use_when:
- tải danh sách, card, profile có bố cục biết trước
avoid_when:
- tác vụ không có bố cục (upload) → cmp.progress
- tải > 10s mà không có tiến độ
related:
- cmp.progress
- ptn.loading-state
- mot.skeleton-shimmer
- cmp.card
anti_patterns:
- anti.layout-shift-on-load
tokens:
- color.surface.sunken
- radius.sm
a11y:
- screen reader đọc “Đang tải…” một lần, không đọc từng khối
- shimmer tắt khi reduced motion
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
anatomy:
- khối chữ
- khối ảnh/avatar
- khối nút
variants:
- static
- pulse
- shimmer (mot.skeleton-shimmer)
states:
- loading
- default
behavior:
  role: aria-hidden cho khối; vùng cha aria-busy=true
checklist:
- Cùng kích thước với nội dung thật (không nhảy layout)
- Không quá 3 giây mà không đổi
implementations:
  html-css: '<div class="sk" aria-busy="true" aria-label="Đang tải danh sách"><div class="sk__line"></div><div class="sk__line sk__line--short"></div></div>

    <style>.sk__line{block-size:var(--space-4);margin-block:var(--space-2);border-radius:var(--radius-sm);background:var(--color-surface-sunken);animation:sk 1.4s ease-in-out infinite}.sk__line--short{inline-size:60%}

    @keyframes sk{50%{opacity:.5}}@media (prefers-reduced-motion:reduce){.sk__line{animation:none}}</style>'
native_equivalent:
  android: (tự dựng) Box + shimmer
  ios: '.redacted(reason: .placeholder)'
  html-css: div[aria-busy]
---

# Skeleton · Khung chờ

## Tổng quan

Khối xám mô phỏng bố cục sắp hiện trong lúc tải nội dung.

## Khi nào dùng / không dùng

**Dùng khi**

- tải danh sách, card, profile có bố cục biết trước

**Không dùng khi**

- tác vụ không có bố cục (upload) → cmp.progress
- tải > 10s mà không có tiến độ

## Giải phẫu & biến thể

**Giải phẫu:** khối chữ · khối ảnh/avatar · khối nút

**Biến thể:**
- static
- pulse
- shimmer (mot.skeleton-shimmer)

**Hành vi:** role `aria-hidden cho khối; vùng cha aria-busy=true`

## Theo nền tảng

**Tương đương native:** android: `(tự dựng) Box + shimmer`; ios: `.redacted(reason: .placeholder)`; html-css: `div[aria-busy]`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `loading`
- `default`

## Accessibility

- screen reader đọc “Đang tải…” một lần, không đọc từng khối
- shimmer tắt khi reduced motion

## Code mẫu

**html-css**

```html
<div class="sk" aria-busy="true" aria-label="Đang tải danh sách"><div class="sk__line"></div><div class="sk__line sk__line--short"></div></div>
<style>.sk__line{block-size:var(--space-4);margin-block:var(--space-2);border-radius:var(--radius-sm);background:var(--color-surface-sunken);animation:sk 1.4s ease-in-out infinite}.sk__line--short{inline-size:60%}
@keyframes sk{50%{opacity:.5}}@media (prefers-reduced-motion:reduce){.sk__line{animation:none}}</style>
```

## Checklist

- [ ] Cùng kích thước với nội dung thật (không nhảy layout)
- [ ] Không quá 3 giây mà không đổi

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.skeleton --all`.
