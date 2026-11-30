---
id: cmp.coachmark
kind: component
name: Coachmark / Product Tour
name_vi: Gợi ý hướng dẫn
aliases:
- product tour
- onboarding tooltip
- hotspot
- walkthrough
- tour
summary: Anchored hint pointing at a UI element to teach one feature in context; optional multi-step tour.
summary_vi: Gợi ý neo vào một phần tử để dạy một tính năng đúng ngữ cảnh; có thể thành tour nhiều bước.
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
- onboarding
- help
use_when:
- tính năng mới thay đổi chỗ quen thuộc
- 1 gợi ý đúng lúc người dùng cần
avoid_when:
- tour 6+ bước ngay khi mở app
- giải thích UI kém → sửa UI
related:
- ptn.onboarding
- cmp.popover
- cmp.tooltip
anti_patterns:
- anti.popup-on-load
tokens:
- color.bg.inverse
- shadow.3
a11y:
- không khoá trang
- beacon nhấp nháy tắt khi reduced motion
sources:
- title: Hidde de Vries — Dialogs, modals and popovers
  url: https://hidde.blog/dialog-modal-popover-differences/
  type: article
  accessed: '2026-11-28'
- title: webapp-ui-design — ghi chú nghiên cứu popup
  url: own:docs/research/popups-overlays.md
  type: own
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- vòng sáng/hotspot quanh đích
- 'bubble: tiêu đề, 1–2 câu, “Đã hiểu”'
- đếm bước 1/3
- Bỏ qua
variants:
- single hint
- sequential tour (≤ 3)
- beacon chấm nhấp nháy (bấm mới mở)
states:
- hidden
- visible
- dismissed
behavior:
  role: dialog không modal (popover=manual)
  keyboard:
  - Esc đóng
  - focus vào bubble khi mở; trả về đích khi đóng
checklist:
- ≤ 3 bước
- Bỏ qua được
- Không hiện lại khi đã đóng
implementations:
  kit: <div class="ui-coach" id="coach-1" popover="" role="dialog" aria-label="Tính năng mới"> <p><strong>Mới:</strong> lưu bộ lọc yêu thích để dùng lại chỉ với một chạm.</p> <footer><span>1/1</span><button class="ui-btn ui-btn--sm" popovertarget="coach-1" popovertargetaction="hide">Đã hiểu</button></footer> </div>
native_equivalent:
  android: (tự dựng) Popup / TooltipBox
  ios: TipKit (.popoverTip)
  html-css: div[popover]
---

# Coachmark / Product Tour · Gợi ý hướng dẫn

## Tổng quan

Gợi ý neo vào một phần tử để dạy một tính năng đúng ngữ cảnh; có thể thành tour nhiều bước.

## Khi nào dùng / không dùng

**Dùng khi**

- tính năng mới thay đổi chỗ quen thuộc
- 1 gợi ý đúng lúc người dùng cần

**Không dùng khi**

- tour 6+ bước ngay khi mở app
- giải thích UI kém → sửa UI

## Giải phẫu & biến thể

**Giải phẫu:** vòng sáng/hotspot quanh đích · bubble: tiêu đề, 1–2 câu, “Đã hiểu” · đếm bước 1/3 · Bỏ qua

**Biến thể:**
- single hint
- sequential tour (≤ 3)
- beacon chấm nhấp nháy (bấm mới mở)

**Hành vi:** role `dialog không modal (popover=manual)`. Bàn phím: Esc đóng; focus vào bubble khi mở; trả về đích khi đóng

## Theo nền tảng

**Tương đương native:** android: `(tự dựng) Popup / TooltipBox`; ios: `TipKit (.popoverTip)`; html-css: `div[popover]`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `hidden`
- `visible`
- `dismissed`

## Accessibility

- không khoá trang
- beacon nhấp nháy tắt khi reduced motion

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<div class="ui-coach" id="coach-1" popover="" role="dialog" aria-label="Tính năng mới"> <p><strong>Mới:</strong> lưu bộ lọc yêu thích để dùng lại chỉ với một chạm.</p> <footer><span>1/1</span><button class="ui-btn ui-btn--sm" popovertarget="coach-1" popovertargetaction="hide">Đã hiểu</button></footer> </div>
```

## Checklist

- [ ] ≤ 3 bước
- [ ] Bỏ qua được
- [ ] Không hiện lại khi đã đóng

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.coachmark --all`.
