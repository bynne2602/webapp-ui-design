---
id: cmp.dialog
kind: component
name: Dialog
name_vi: Hộp thoại
aliases:
- modal
- alert dialog
- popup
- cửa sổ bật lên
summary: Interrupting window that requires a decision or focused input before returning.
summary_vi: Cửa sổ ngắt quãng, yêu cầu quyết định hoặc nhập tập trung trước khi quay lại.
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
- container
- overlay
- core
use_when:
- xác nhận hành động phá hủy
- nhập ngắn cần tập trung (đổi tên)
avoid_when:
- thông báo không cần quyết định → cmp.toast / cmp.banner
- nội dung dài → trang riêng
- mở ngay khi tải trang (popup quảng cáo)
related:
- cmp.sheet
- cmp.popover
- int.focus-management
- ptn.undo
anti_patterns:
- anti.modal-on-modal
- anti.confirmshaming
tokens:
- dialog.bg
- dialog.radius
- dialog.scrim
- shadow.4
platform_overrides:
  ios:
    notes:
    - alert tối đa 2–3 nút; nút phá hủy dùng role .destructive
  windows:
    notes:
    - 'ContentDialog: nút chính bên trái theo Fluent, Enter = nút mặc định'
  macos:
    notes:
    - nút mặc định bên phải, Esc = Hủy
form_factor_overrides:
  phone:
    notes:
    - form dài → full-screen dialog hoặc cmp.sheet
a11y:
- <dialog> showModal() xử lý inert + Esc
- aria-labelledby trỏ tiêu đề
- trả focus khi đóng
- 'dùng <dialog>.showModal(): tự inert nền, Esc, trả focus — không tự viết focus trap'
- 'hành động phá huỷ: autofocus nút Huỷ'
- 'không khoá cuộn bằng overflow:hidden trên body; dùng overscroll-behavior: contain'
references:
- ref-000009
- ref-000021
- ref-000043
sources:
- title: Chrome for Developers — Dialog guide
  url: https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/dialog
  type: spec
  accessed: '2026-11-28'
- title: Hidde de Vries — Dialogs, modals and popovers
  url: https://hidde.blog/dialog-modal-popover-differences/
  type: article
  accessed: '2026-11-28'
- title: NN/g — Accidental Overlay Dismissal
  url: https://www.nngroup.com/articles/accidental-overlay-dismissal/
  type: research
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- scrim
- container
- icon (tùy chọn)
- title
- body
- actions (xác nhận bên phải trên web/iOS)
- nút đóng
variants:
- alert (2 lựa chọn)
- form dialog
- full-screen dialog (mobile)
- non-modal (desktop tool window)
states:
- open
- closed
- loading
- error
behavior:
  role: dialog / alertdialog + aria-modal=true
  keyboard:
  - focus vào phần tử đầu (hoặc nút an toàn)
  - Tab bị giữ trong dialog
  - Esc đóng (trừ alert bắt buộc)
  focus: trả focus về nút mở khi đóng
content_rules:
- 'tiêu đề là câu hỏi: “Xóa 3 tệp?”'
- 'nút nêu hành động: “Xóa” / “Hủy”, không “Có/Không”'
native_equivalent:
  ios: .alert / .confirmationDialog
  android: AlertDialog
  windows: ContentDialog
  macos: .alert / NSAlert
  html-css: <dialog> + showModal()
checklist:
- Có Esc
- Bẫy focus
- Nút nêu hành động
- Không mở dialog chồng dialog
implementations:
  html-css: |-
    <button type="button" onclick="dlg.showModal()">Xóa dự án</button>
    <dialog id="dlg" aria-labelledby="dlg-t">
      <h2 id="dlg-t">Xóa dự án “Phòng khám”?</h2>
      <p>Toàn bộ trang và dữ liệu form sẽ bị xóa vĩnh viễn.</p>
      <form method="dialog" class="actions"><button value="cancel">Hủy</button><button value="ok" class="btn btn--danger">Xóa</button></form>
    </dialog>
    <style>dialog{border:0;border-radius:var(--dialog-radius);background:var(--dialog-bg);padding:var(--space-6);max-inline-size:min(480px,92vw);box-shadow:var(--shadow-4)}
    dialog::backdrop{background:var(--dialog-scrim)}.actions{display:flex;justify-content:flex-end;gap:var(--space-3)}
    @media (prefers-reduced-motion:no-preference){dialog[open]{animation:pop var(--motion-duration-base) var(--motion-easing-emphasized-decelerate)}@keyframes pop{from{opacity:0;transform:scale(.96)}}}</style>
---

# Dialog · Hộp thoại

## Tổng quan

Cửa sổ ngắt quãng, yêu cầu quyết định hoặc nhập tập trung trước khi quay lại.

## Khi nào dùng / không dùng

**Dùng khi**

- xác nhận hành động phá hủy
- nhập ngắn cần tập trung (đổi tên)

**Không dùng khi**

- thông báo không cần quyết định → cmp.toast / cmp.banner
- nội dung dài → trang riêng
- mở ngay khi tải trang (popup quảng cáo)

## Giải phẫu & biến thể

**Giải phẫu:** scrim · container · icon (tùy chọn) · title · body · actions (xác nhận bên phải trên web/iOS) · nút đóng

**Biến thể:**
- alert (2 lựa chọn)
- form dialog
- full-screen dialog (mobile)
- non-modal (desktop tool window)

**Nội dung:**
- tiêu đề là câu hỏi: “Xóa 3 tệp?”
- nút nêu hành động: “Xóa” / “Hủy”, không “Có/Không”

**Hành vi:** role `dialog / alertdialog + aria-modal=true`. Bàn phím: focus vào phần tử đầu (hoặc nút an toàn); Tab bị giữ trong dialog; Esc đóng (trừ alert bắt buộc). Focus: trả focus về nút mở khi đóng

## Theo nền tảng

- **iOS / iPadOS**: alert tối đa 2–3 nút; nút phá hủy dùng role .destructive
- **Windows**: ContentDialog: nút chính bên trái theo Fluent, Enter = nút mặc định
- **macOS**: nút mặc định bên phải, Esc = Hủy
- **phone**: form dài → full-screen dialog hoặc cmp.sheet

**Tương đương native:** ios: `.alert / .confirmationDialog`; android: `AlertDialog`; windows: `ContentDialog`; macos: `.alert / NSAlert`; html-css: `<dialog> + showModal()`

## Trạng thái

- `open`
- `closed`
- `loading`
- `error`

## Accessibility

- <dialog> showModal() xử lý inert + Esc
- aria-labelledby trỏ tiêu đề
- trả focus khi đóng
- dùng <dialog>.showModal(): tự inert nền, Esc, trả focus — không tự viết focus trap
- hành động phá huỷ: autofocus nút Huỷ
- không khoá cuộn bằng overflow:hidden trên body; dùng overscroll-behavior: contain

## Code mẫu

**html-css**

```html
<button type="button" onclick="dlg.showModal()">Xóa dự án</button>
<dialog id="dlg" aria-labelledby="dlg-t">
  <h2 id="dlg-t">Xóa dự án “Phòng khám”?</h2>
  <p>Toàn bộ trang và dữ liệu form sẽ bị xóa vĩnh viễn.</p>
  <form method="dialog" class="actions"><button value="cancel">Hủy</button><button value="ok" class="btn btn--danger">Xóa</button></form>
</dialog>
<style>dialog{border:0;border-radius:var(--dialog-radius);background:var(--dialog-bg);padding:var(--space-6);max-inline-size:min(480px,92vw);box-shadow:var(--shadow-4)}
dialog::backdrop{background:var(--dialog-scrim)}.actions{display:flex;justify-content:flex-end;gap:var(--space-3)}
@media (prefers-reduced-motion:no-preference){dialog[open]{animation:pop var(--motion-duration-base) var(--motion-easing-emphasized-decelerate)}@keyframes pop{from{opacity:0;transform:scale(.96)}}}</style>
```

## Checklist

- [ ] Có Esc
- [ ] Bẫy focus
- [ ] Nút nêu hành động
- [ ] Không mở dialog chồng dialog

## Reference tiêu biểu

- `ref-000009` — Overlay: context menu, command palette
- `ref-000021` — Apple HIG — Alerts
- `ref-000043` — Hai Hai — popup hỏi ăn tại chỗ hay mang đi khi vào trang (cân nhắc: popup-on-loa
