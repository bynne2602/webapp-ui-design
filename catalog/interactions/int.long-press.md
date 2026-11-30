---
id: int.long-press
kind: interaction
name: Long Press
name_vi: Nhấn giữ
aliases:
- press and hold
- context menu touch
- nhấn lâu
summary: Press and hold (~500ms) to open a context menu or enter selection mode.
summary_vi: Nhấn giữ (~500ms) để mở menu ngữ cảnh hoặc vào chế độ chọn nhiều.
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
input_modes:
- touch
tags:
- gesture
- mobile
- menu
use_when:
- menu phụ của mục, chọn nhiều
avoid_when:
- hành động chính
related:
- cmp.popover
- int.swipe-actions
- int.hover-vs-touch
anti_patterns:
- anti.gesture-only-action
platform_overrides:
  ios:
    notes:
    - .contextMenu có preview
  android:
    notes:
    - vào chế độ chọn (contextual action bar)
a11y:
- menu cũng mở được bằng nút …
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Gestures
  url: https://m3.material.io/foundations/interaction/gestures
  type: guideline
  accessed: '2026-11-28'
  note: Trang cử chỉ của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
gesture: nhấn giữ 400–600ms
affordance: không có — chỉ cho thao tác phụ
feedback:
  visual: phần tử nổi lên/thu nhỏ, menu mở
  haptic: rung khi kích hoạt
conflicts:
- chọn văn bản
- kéo thả
discoverability: thấp; dùng cho thao tác tắt của người thành thạo
checklist:
- Có cách thay thế
---

# Long Press · Nhấn giữ

## Tổng quan

Nhấn giữ (~500ms) để mở menu ngữ cảnh hoặc vào chế độ chọn nhiều.

## Khi nào dùng / không dùng

**Dùng khi**

- menu phụ của mục, chọn nhiều

**Không dùng khi**

- hành động chính

## Giải phẫu & biến thể

**Thao tác:** nhấn giữ 400–600ms

**Gợi ý thao tác (affordance):** không có — chỉ cho thao tác phụ

**Phản hồi:** visual: phần tử nổi lên/thu nhỏ, menu mở; haptic: rung khi kích hoạt

**Xung đột:**
- chọn văn bản
- kéo thả

**Khả năng khám phá:** thấp; dùng cho thao tác tắt của người thành thạo

## Theo nền tảng

- **iOS / iPadOS**: .contextMenu có preview
- **Android**: vào chế độ chọn (contextual action bar)

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- menu cũng mở được bằng nút …

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Có cách thay thế

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs int.long-press --all`.
