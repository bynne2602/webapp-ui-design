---
id: cmp.toast
kind: component
name: Toast
name_vi: Thông báo nhanh
aliases:
- snackbar
- notification toast
- flash message
summary: Brief, non-blocking message confirming an outcome; may offer one action such as Undo.
summary_vi: Thông báo ngắn không chặn thao tác, xác nhận kết quả; có thể kèm một hành động như Hoàn tác.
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
- notification
- core
use_when:
- xác nhận đã lưu/đã gửi
- kèm Hoàn tác sau khi xóa
avoid_when:
- lỗi cần người dùng sửa → lỗi inline
- thông tin quan trọng phải đọc → cmp.banner/dialog
related:
- ptn.undo
- cmp.banner
- ptn.notifications
anti_patterns:
- anti.toast-for-errors
tokens:
- color.bg.inverse
- color.text.inverse
- shadow.3
platform_overrides:
  android:
    notes:
    - Snackbar ở đáy, trên FAB/bottom bar; một cái một lúc
  ios:
    notes:
    - không phải control hệ thống; dùng thông báo nhẹ ở đầu màn hoặc cập nhật inline
form_factor_overrides:
  desktop:
    notes:
    - góc dưới phải hoặc giữa dưới, xếp chồng tối đa 3
a11y:
- aria-live=polite; lỗi dùng role=alert
- thời gian đủ đọc, không mất khi đang focus
- không chứa thông tin duy nhất chỉ hiện ở toast
references:
- ref-000009
sources:
- title: Chrome for Developers — Dialog guide
  url: https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/dialog
  type: spec
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- container
- icon trạng thái
- message
- action (≤ 1)
- nút đóng
variants:
- neutral
- success
- error
- with action
states:
- open
- closed
- success
- error
behavior:
  role: status (polite) / alert (lỗi)
  keyboard:
  - phím tắt tới action (F6 hoặc Alt+T) nếu có hành động
content_rules:
- '≤ 2 dòng: “Đã lưu thay đổi”'
- 'action là động từ: “Hoàn tác”'
native_equivalent:
  android: Snackbar
  windows: InfoBar / toast notification
  ios: (không có sẵn) — dùng banner trong app hoặc HUD
checklist:
- Tự ẩn có dừng khi hover
- Một action tối đa
- Không dùng cho lỗi form
implementations:
  html-css: '<div class="ui-toasts" role="status" aria-live="polite"></div>

    <script>UIKit.toast(''Đã lưu thay đổi'', { action: ''Hoàn tác'', onAction: () => undo() })</script>

    <!-- Lỗi cần sửa thì không dùng toast (anti.toast-for-errors); toast có hành động không tự tắt dưới 6 giây -->'
---

# Toast · Thông báo nhanh

## Tổng quan

Thông báo ngắn không chặn thao tác, xác nhận kết quả; có thể kèm một hành động như Hoàn tác.

## Khi nào dùng / không dùng

**Dùng khi**

- xác nhận đã lưu/đã gửi
- kèm Hoàn tác sau khi xóa

**Không dùng khi**

- lỗi cần người dùng sửa → lỗi inline
- thông tin quan trọng phải đọc → cmp.banner/dialog

## Giải phẫu & biến thể

**Giải phẫu:** container · icon trạng thái · message · action (≤ 1) · nút đóng

**Biến thể:**
- neutral
- success
- error
- with action

**Nội dung:**
- ≤ 2 dòng: “Đã lưu thay đổi”
- action là động từ: “Hoàn tác”

**Hành vi:** role `status (polite) / alert (lỗi)`. Bàn phím: phím tắt tới action (F6 hoặc Alt+T) nếu có hành động

## Theo nền tảng

- **Android**: Snackbar ở đáy, trên FAB/bottom bar; một cái một lúc
- **iOS / iPadOS**: không phải control hệ thống; dùng thông báo nhẹ ở đầu màn hoặc cập nhật inline
- **desktop**: góc dưới phải hoặc giữa dưới, xếp chồng tối đa 3

**Tương đương native:** android: `Snackbar`; windows: `InfoBar / toast notification`; ios: `(không có sẵn) — dùng banner trong app hoặc HUD`

## Trạng thái

- `open` — tự ẩn sau 4–6s (≥ 10s nếu có action); dừng đếm khi hover/focus
- `closed`
- `success`
- `error`

## Accessibility

- aria-live=polite; lỗi dùng role=alert
- thời gian đủ đọc, không mất khi đang focus
- không chứa thông tin duy nhất chỉ hiện ở toast

## Code mẫu

**html-css**

```html
<div class="ui-toasts" role="status" aria-live="polite"></div>
<script>UIKit.toast('Đã lưu thay đổi', { action: 'Hoàn tác', onAction: () => undo() })</script>
<!-- Lỗi cần sửa thì không dùng toast (anti.toast-for-errors); toast có hành động không tự tắt dưới 6 giây -->
```

## Checklist

- [ ] Tự ẩn có dừng khi hover
- [ ] Một action tối đa
- [ ] Không dùng cho lỗi form

## Reference tiêu biểu

- `ref-000009` — Overlay: context menu, command palette
