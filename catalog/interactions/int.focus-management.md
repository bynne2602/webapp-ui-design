---
id: int.focus-management
kind: interaction
name: Focus Management
name_vi: Quản lý focus
aliases:
- focus trap
- focus order
- roving tabindex
- skip link
summary: Logical focus order, visible focus, moving focus on route/overlay changes and restoring it afterwards.
summary_vi: Thứ tự focus hợp lý, focus nhìn thấy được, chuyển focus khi đổi trang/mở overlay và trả lại sau đó.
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
- keyboard
- accessibility
- core
use_when:
- mọi giao diện dùng được bằng bàn phím / screen reader
avoid_when:
- —
related:
- a11y.focus-visible
- cmp.dialog
- cmp.sheet
- int.keyboard-shortcuts
anti_patterns:
- anti.removed-focus-outline
- anti.div-as-button
platform_overrides:
  web:
    notes:
    - SPA đổi route → focus h1 của trang mới hoặc thông báo qua aria-live
    - 'dialog: showModal() tự xử lý inert'
  ios:
    notes:
    - '@AccessibilityFocusState để chuyển VoiceOver focus'
  android:
    notes:
    - FocusRequester; TalkBack traversal order
a11y:
- 2.4.3 Focus Order
- 2.4.7 Focus Visible
- 2.4.11 Focus Not Obscured (AA)
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WAI-ARIA APG — Developing a Keyboard Interface
  url: https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/
  type: spec
  accessed: '2026-11-28'
  note: Mọi thứ dùng được bằng bàn phím; roving tabindex hoặc aria-activedescendant.
maintainers:
- '@bynne2602'
gesture: Tab / Shift+Tab, mũi tên trong widget
affordance: focus ring 2px rõ trên mọi nền
feedback:
  visual: focus ring; screen reader đọc tên + vai trò
conflicts:
- tabindex dương làm loạn thứ tự
discoverability: skip link hiện khi focus
checklist:
- Tab đi đúng thứ tự đọc
- Focus không bị header sticky che
- Trả focus khi đóng overlay
---

# Focus Management · Quản lý focus

## Tổng quan

Thứ tự focus hợp lý, focus nhìn thấy được, chuyển focus khi đổi trang/mở overlay và trả lại sau đó.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi giao diện dùng được bằng bàn phím / screen reader

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Thao tác:** Tab / Shift+Tab, mũi tên trong widget

**Gợi ý thao tác (affordance):** focus ring 2px rõ trên mọi nền

**Phản hồi:** visual: focus ring; screen reader đọc tên + vai trò

**Xung đột:**
- tabindex dương làm loạn thứ tự

**Khả năng khám phá:** skip link hiện khi focus

## Theo nền tảng

- **Web**: SPA đổi route → focus h1 của trang mới hoặc thông báo qua aria-live; dialog: showModal() tự xử lý inert
- **iOS / iPadOS**: @AccessibilityFocusState để chuyển VoiceOver focus
- **Android**: FocusRequester; TalkBack traversal order

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- 2.4.3 Focus Order
- 2.4.7 Focus Visible
- 2.4.11 Focus Not Obscured (AA)

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Tab đi đúng thứ tự đọc
- [ ] Focus không bị header sticky che
- [ ] Trả focus khi đóng overlay

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs int.focus-management --all`.
