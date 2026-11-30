---
id: cmp.progress
kind: component
name: Progress Indicator
name_vi: Chỉ báo tiến trình
aliases:
- progress bar
- spinner
- loader
- activity indicator
- thanh tiến trình
summary: Communicates that work is happening, determinate (percent) or indeterminate.
summary_vi: Cho biết hệ thống đang xử lý, có phần trăm (xác định) hoặc không xác định.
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
- status
use_when:
- tác vụ > 1s; > 10s thì phải có % hoặc ước lượng thời gian
avoid_when:
- tải nội dung có cấu trúc biết trước → cmp.skeleton
- < 300ms → không hiện gì
related:
- cmp.skeleton
- ptn.loading-state
- mot.reduced-motion
anti_patterns:
- anti.infinite-spinner
tokens:
- color.action.primary
- motion.duration.slow
a11y:
- aria-busy trên vùng đang tải
- thông báo hoàn tất qua aria-live
- animation dừng/đơn giản khi reduced motion
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Progress indicators
  url: https://m3.material.io/components/progress-indicators/overview
  type: guideline
  accessed: '2026-11-28'
  note: Trang component progress của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- track
- indicator
- label/percent
- nút hủy (tác vụ dài)
variants:
- linear determinate
- linear indeterminate
- circular
- stepper (nhiều bước)
states:
- loading
- success
- error
- indeterminate
behavior:
  role: progressbar aria-valuenow (determinate)
native_equivalent:
  ios: ProgressView
  android: LinearProgressIndicator / CircularProgressIndicator
  windows: ProgressBar / ProgressRing
checklist:
- Chỉ hiện sau 300ms
- '> 10s có % hoặc thời gian'
- Có hủy cho tác vụ dài
implementations:
  html-css: '<label for="up">Đang tải lên 2/5 ảnh</label><progress id="up" max="5" value="2">2/5</progress>

    <style>progress{inline-size:100%;block-size:var(--space-2);accent-color:var(--color-action-primary)}

    @media (prefers-reduced-motion:reduce){progress:indeterminate{animation:none}}</style>'
---

# Progress Indicator · Chỉ báo tiến trình

## Tổng quan

Cho biết hệ thống đang xử lý, có phần trăm (xác định) hoặc không xác định.

## Khi nào dùng / không dùng

**Dùng khi**

- tác vụ > 1s; > 10s thì phải có % hoặc ước lượng thời gian

**Không dùng khi**

- tải nội dung có cấu trúc biết trước → cmp.skeleton
- < 300ms → không hiện gì

## Giải phẫu & biến thể

**Giải phẫu:** track · indicator · label/percent · nút hủy (tác vụ dài)

**Biến thể:**
- linear determinate
- linear indeterminate
- circular
- stepper (nhiều bước)

**Hành vi:** role `progressbar aria-valuenow (determinate)`

## Theo nền tảng


**Tương đương native:** ios: `ProgressView`; android: `LinearProgressIndicator / CircularProgressIndicator`; windows: `ProgressBar / ProgressRing`

## Trạng thái

- `loading`
- `success`
- `error`
- `indeterminate`

## Accessibility

- aria-busy trên vùng đang tải
- thông báo hoàn tất qua aria-live
- animation dừng/đơn giản khi reduced motion

## Code mẫu

**html-css**

```html
<label for="up">Đang tải lên 2/5 ảnh</label><progress id="up" max="5" value="2">2/5</progress>
<style>progress{inline-size:100%;block-size:var(--space-2);accent-color:var(--color-action-primary)}
@media (prefers-reduced-motion:reduce){progress:indeterminate{animation:none}}</style>
```

## Checklist

- [ ] Chỉ hiện sau 300ms
- [ ] > 10s có % hoặc thời gian
- [ ] Có hủy cho tác vụ dài

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.progress --all`.
