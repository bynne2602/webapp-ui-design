---
id: int.swipe-actions
kind: interaction
name: Swipe Actions
name_vi: Vuốt để thao tác
aliases:
- swipe to delete
- leading/trailing swipe
- vuốt xóa
summary: Horizontal swipe on a list row reveals or performs actions (archive, delete).
summary_vi: Vuốt ngang trên hàng danh sách để hiện hoặc thực hiện hành động (lưu trữ, xóa).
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
- list
use_when:
- hộp thư, danh sách việc, giao dịch
avoid_when:
- hàng có carousel ngang
- là cách duy nhất để thao tác
related:
- cmp.list
- ptn.undo
- int.long-press
anti_patterns:
- anti.gesture-only-action
platform_overrides:
  ios:
    notes:
    - .swipeActions(edge:) trên List; full swipe cho hành động đầu
  android:
    notes:
    - SwipeToDismissBox; ít phổ biến hơn iOS
a11y:
- '2.5.1: có phương án một chạm'
- 'VoiceOver: accessibilityAction tương ứng'
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 2.5.1 Pointer Gestures
  url: https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures.html
  type: spec
  accessed: '2026-11-28'
  note: Cử chỉ đa điểm/theo đường phải có cách một điểm chạm.
maintainers:
- '@bynne2602'
gesture: vuốt trái/phải trên hàng; vuốt hết để thực hiện hành động chính
affordance: 'lần đầu: hint nhẹ (hàng nhích); có menu … thay thế'
feedback:
  visual: nền màu + icon lộ ra theo ngón
  haptic: rung nhẹ khi qua ngưỡng
  sound: không
conflicts:
- vuốt từ mép trái để back (iOS) / predictive back (Android)
- carousel ngang trong hàng
discoverability: thấp — luôn có cách thay thế (long-press menu, nút trong chi tiết)
checklist:
- Có phương án thay thế
- Xóa có Hoàn tác
---

# Swipe Actions · Vuốt để thao tác

## Tổng quan

Vuốt ngang trên hàng danh sách để hiện hoặc thực hiện hành động (lưu trữ, xóa).

## Khi nào dùng / không dùng

**Dùng khi**

- hộp thư, danh sách việc, giao dịch

**Không dùng khi**

- hàng có carousel ngang
- là cách duy nhất để thao tác

## Giải phẫu & biến thể

**Thao tác:** vuốt trái/phải trên hàng; vuốt hết để thực hiện hành động chính

**Gợi ý thao tác (affordance):** lần đầu: hint nhẹ (hàng nhích); có menu … thay thế

**Phản hồi:** visual: nền màu + icon lộ ra theo ngón; haptic: rung nhẹ khi qua ngưỡng; sound: không

**Xung đột:**
- vuốt từ mép trái để back (iOS) / predictive back (Android)
- carousel ngang trong hàng

**Khả năng khám phá:** thấp — luôn có cách thay thế (long-press menu, nút trong chi tiết)

## Theo nền tảng

- **iOS / iPadOS**: .swipeActions(edge:) trên List; full swipe cho hành động đầu
- **Android**: SwipeToDismissBox; ít phổ biến hơn iOS

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- 2.5.1: có phương án một chạm
- VoiceOver: accessibilityAction tương ứng

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Có phương án thay thế
- [ ] Xóa có Hoàn tác

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs int.swipe-actions --all`.
