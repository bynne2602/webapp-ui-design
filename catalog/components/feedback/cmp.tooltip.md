---
id: cmp.tooltip
kind: component
name: Tooltip
name_vi: Chú thích nổi
aliases:
- hint
- title tooltip
- infotip
summary: Short label shown on hover or focus to name or clarify a control.
summary_vi: Nhãn ngắn hiện khi hover hoặc focus để gọi tên hoặc giải thích một control.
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
- web
- windows
- macos
- linux
- android
form_factors:
- tablet
- desktop
input_modes:
- pointer
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- feedback
- help
- desktop
use_when:
- gọi tên icon button
- phím tắt của lệnh
avoid_when:
- thông tin cần thiết để hoàn thành việc
- touch-only (không có hover) → hiện chữ trực tiếp
related:
- cmp.icon-button
- cmp.popover
- int.hover-vs-touch
anti_patterns:
- anti.hover-only-disclosure
tokens:
- color.bg.inverse
- color.text.inverse
- font.size.xs
platform_overrides:
  android:
    notes:
    - hiện khi long-press
a11y:
- '1.4.13: hover được lên tooltip, Esc tắt, không tự biến mất'
- không chứa link/nút
references:
- ref-000009
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WAI-ARIA APG — Tooltip Pattern (bản nháp)
  url: https://www.w3.org/WAI/ARIA/apg/patterns/tooltip/
  type: spec
  accessed: '2026-11-28'
  note: role tooltip, aria-describedby, Esc đóng; pattern còn là bản nháp.
maintainers:
- '@bynne2602'
anatomy:
- anchor
- bubble
- mũi tên (tùy chọn)
variants:
- plain
- rich (có tiêu đề) → nên là popover
states:
- open
- closed
behavior:
  role: tooltip, liên kết bằng aria-describedby
  keyboard:
  - hiện khi focus
  - Esc ẩn mà không di chuột
native_equivalent:
  macos: .help()
  windows: ToolTipService
  android: PlainTooltip (long-press)
checklist:
- Delay ~500ms
- Không chứa thông tin bắt buộc
implementations:
  html-css: '<button class="ui-btn ui-btn--icon" aria-describedby="tip-del">✕<span class="sr-only">Xoá</span></button><span role="tooltip" id="tip-del" class="tip">Xoá vĩnh viễn</span>

    <style>.tip{position:absolute;padding:var(--space-1) var(--space-2);border-radius:var(--radius-sm);background:var(--color-bg-inverse);color:var(--color-text-inverse);font-size:var(--font-size-xs);opacity:0;pointer-events:none}

    button:hover+.tip,button:focus-visible+.tip{opacity:1}</style>

    <!-- Esc phải đóng tooltip; nội dung quan trọng không chỉ nằm trong tooltip -->'
---

# Tooltip · Chú thích nổi

## Tổng quan

Nhãn ngắn hiện khi hover hoặc focus để gọi tên hoặc giải thích một control.

## Khi nào dùng / không dùng

**Dùng khi**

- gọi tên icon button
- phím tắt của lệnh

**Không dùng khi**

- thông tin cần thiết để hoàn thành việc
- touch-only (không có hover) → hiện chữ trực tiếp

## Giải phẫu & biến thể

**Giải phẫu:** anchor · bubble · mũi tên (tùy chọn)

**Biến thể:**
- plain
- rich (có tiêu đề) → nên là popover

**Hành vi:** role `tooltip, liên kết bằng aria-describedby`. Bàn phím: hiện khi focus; Esc ẩn mà không di chuột

## Theo nền tảng

- **Android**: hiện khi long-press

**Tương đương native:** macos: `.help()`; windows: `ToolTipService`; android: `PlainTooltip (long-press)`

## Trạng thái

- `open`
- `closed`

## Accessibility

- 1.4.13: hover được lên tooltip, Esc tắt, không tự biến mất
- không chứa link/nút

## Code mẫu

**html-css**

```html
<button class="ui-btn ui-btn--icon" aria-describedby="tip-del">✕<span class="sr-only">Xoá</span></button><span role="tooltip" id="tip-del" class="tip">Xoá vĩnh viễn</span>
<style>.tip{position:absolute;padding:var(--space-1) var(--space-2);border-radius:var(--radius-sm);background:var(--color-bg-inverse);color:var(--color-text-inverse);font-size:var(--font-size-xs);opacity:0;pointer-events:none}
button:hover+.tip,button:focus-visible+.tip{opacity:1}</style>
<!-- Esc phải đóng tooltip; nội dung quan trọng không chỉ nằm trong tooltip -->
```

## Checklist

- [ ] Delay ~500ms
- [ ] Không chứa thông tin bắt buộc

## Reference tiêu biểu

- `ref-000009` — Overlay: context menu, command palette
