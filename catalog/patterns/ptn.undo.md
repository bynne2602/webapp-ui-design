---
id: ptn.undo
kind: pattern
name: Undo
name_vi: Hoàn tác
aliases:
- undo redo
- soft delete
- hoàn tác
summary: Prefer reversible actions with undo over confirmation dialogs for routine destructive operations.
summary_vi: Ưu tiên hành động đảo ngược được kèm Hoàn tác thay cho hộp thoại xác nhận ở các thao tác xóa thường ngày.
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
- error-prevention
- productivity
use_when:
- xóa, lưu trữ, di chuyển mục
- editor (⌘Z)
avoid_when:
- hành động thật sự không đảo được (chuyển tiền) → xác nhận rõ
related:
- cmp.toast
- cmp.dialog
- ux.nielsen-heuristics
anti_patterns:
- anti.confirmshaming
platform_overrides:
  ios:
    notes:
    - hỗ trợ shake-to-undo / cử chỉ ba ngón qua UndoManager
  macos:
    notes:
    - ⌘Z / ⇧⌘Z trong menu Edit
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — User Control and Freedom
  url: https://www.nngroup.com/articles/user-control-and-freedom/
  type: research
  accessed: '2026-11-28'
  note: Luôn cho quay lại, huỷ, hoàn tác; Back trên overlay đóng overlay.
maintainers:
- '@bynne2602'
problem: Hộp thoại “Bạn có chắc?” bị bấm theo phản xạ nên không bảo vệ được gì.
solution: Thực hiện ngay, hiện toast có “Hoàn tác” 6–10s, xóa mềm phía server; editor có undo/redo nhiều bước.
steps:
- Thực hiện + cập nhật UI lạc quan
- Toast “Đã xóa 3 mục · Hoàn tác”
- Hết hạn → xóa thật
components:
- cmp.toast
- cmp.button
- cmp.dialog
metrics:
- '% hoàn tác (đo lỗi người dùng)'
checklist:
- Toast đủ lâu
- Hoàn tác khôi phục đúng vị trí
implementations:
  html-css: "<script>\nasync function removeItem(id){ hide(id); // xoá lạc quan\n  UIKit.toast('Đã xoá 1 sản phẩm', { action: 'Hoàn tác', onAction: () => show(id) });\n  setTimeout(() => commitDelete(id), 8000); }\n</script>"
---

# Undo · Hoàn tác

## Tổng quan

Ưu tiên hành động đảo ngược được kèm Hoàn tác thay cho hộp thoại xác nhận ở các thao tác xóa thường ngày.

## Khi nào dùng / không dùng

**Dùng khi**

- xóa, lưu trữ, di chuyển mục
- editor (⌘Z)

**Không dùng khi**

- hành động thật sự không đảo được (chuyển tiền) → xác nhận rõ

## Giải phẫu & biến thể

**Vấn đề:** Hộp thoại “Bạn có chắc?” bị bấm theo phản xạ nên không bảo vệ được gì.

**Giải pháp:** Thực hiện ngay, hiện toast có “Hoàn tác” 6–10s, xóa mềm phía server; editor có undo/redo nhiều bước.

**Các bước:**
1. Thực hiện + cập nhật UI lạc quan
2. Toast “Đã xóa 3 mục · Hoàn tác”
3. Hết hạn → xóa thật

**Component:** `cmp.toast`, `cmp.button`, `cmp.dialog`

**Đo hiệu quả:** % hoàn tác (đo lỗi người dùng)

## Theo nền tảng

- **iOS / iPadOS**: hỗ trợ shake-to-undo / cử chỉ ba ngón qua UndoManager
- **macOS**: ⌘Z / ⇧⌘Z trong menu Edit

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**html-css**

```html
<script>
async function removeItem(id){ hide(id); // xoá lạc quan
  UIKit.toast('Đã xoá 1 sản phẩm', { action: 'Hoàn tác', onAction: () => show(id) });
  setTimeout(() => commitDelete(id), 8000); }
</script>
```

## Checklist

- [ ] Toast đủ lâu
- [ ] Hoàn tác khôi phục đúng vị trí

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.undo --all`.
