---
id: mot.sheet-present
kind: motion
subtype: transition
name: Sheet Presentation
name_vi: Hiện bảng trượt
aliases:
- modal presentation
- bottom sheet animation
- dialog enter
summary: Sheets rise from the bottom with deceleration and scrim fade; dismiss follows the finger.
summary_vi: Sheet trồi từ đáy với giảm tốc và lớp phủ mờ dần; khi đóng đi theo ngón tay.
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
- overlay
use_when:
- mở sheet, dialog, drawer
avoid_when:
- —
related:
- cmp.sheet
- cmp.dialog
- cmp.drawer
anti_patterns:
- anti.motion-without-reduced-fallback
tokens:
- motion.duration.moderate
- motion.easing.emphasized-decelerate
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Apple HIG — Sheets
  url: https://developer.apple.com/design/human-interface-guidelines/sheets
  type: guideline
  accessed: '2026-11-28'
  note: Trang hướng dẫn sheet của Apple (render bằng JS).
maintainers:
- '@bynne2602'
trigger: mở/đóng overlay
duration_token: motion.duration.moderate
easing_token: motion.easing.emphasized-decelerate
properties:
- transform
- opacity
choreography: 'scrim fade 0→1 cùng lúc; sheet translateY(100%)→0; đóng: accelerate, nhanh hơn ~25%; kéo: theo vận tốc ngón tay'
reduced_motion_fallback: Sheet xuất hiện bằng fade 150ms, không trượt.
checklist:
- Kéo đóng theo ngón tay
- Scrim đồng bộ
---

# Sheet Presentation · Hiện bảng trượt

## Tổng quan

Sheet trồi từ đáy với giảm tốc và lớp phủ mờ dần; khi đóng đi theo ngón tay.

## Khi nào dùng / không dùng

**Dùng khi**

- mở sheet, dialog, drawer

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Loại:** transition · **Kích hoạt:** mở/đóng overlay

**Thời lượng:** `motion.duration.moderate` · **Easing:** `motion.easing.emphasized-decelerate`

**Thuộc tính animate:** transform, opacity

**Biên đạo:** scrim fade 0→1 cùng lúc; sheet translateY(100%)→0; đóng: accelerate, nhanh hơn ~25%; kéo: theo vận tốc ngón tay

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Bình thường: chạy theo `mở/đóng overlay`. Reduced motion: Sheet xuất hiện bằng fade 150ms, không trượt.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Kéo đóng theo ngón tay
- [ ] Scrim đồng bộ

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs mot.sheet-present --all`.
