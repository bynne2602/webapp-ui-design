---
id: cmp.sheet
kind: component
name: Sheet
name_vi: Bảng trượt
aliases:
- bottom sheet
- modal sheet
- action sheet
- side sheet
summary: Panel sliding from the bottom (or side) holding supplementary content or actions, with detents.
summary_vi: Bảng trượt từ đáy (hoặc cạnh) chứa nội dung/hành động phụ, có các mức chiều cao.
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
- foldable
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
- mobile
use_when:
- chọn lựa nhanh, chi tiết phụ, chia sẻ, bộ lọc trên mobile
avoid_when:
- luồng dài nhiều bước → màn mới
- desktop rộng → cmp.popover / cmp.dialog
related:
- cmp.dialog
- cmp.drawer
- cmp.popover
- mot.sheet-present
- int.focus-management
anti_patterns:
- anti.modal-on-modal
tokens:
- dialog.scrim
- radius.2xl
- shadow.4
platform_overrides:
  ios:
    notes:
    - detent .medium/.large, kéo grabber để đổi; vuốt xuống để đóng (trừ khi có dữ liệu chưa lưu)
  android:
    notes:
    - ModalBottomSheet; Back hệ thống đóng sheet
form_factor_overrides:
  tablet:
    notes:
    - hiển thị dạng form sheet ở giữa hoặc popover neo vào nút
a11y:
- bẫy focus khi modal
- có nút đóng bấm được (không chỉ vuốt)
references:
- ref-000020
- ref-000026
sources:
- title: NN/g — Accidental Overlay Dismissal
  url: https://www.nngroup.com/articles/accidental-overlay-dismissal/
  type: research
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- scrim (modal)
- container bo góc trên
- grabber
- header (tiêu đề + đóng)
- content cuộn
- actions dính đáy
variants:
- modal
- non-modal / persistent (bản đồ)
- 'detents: medium / large'
- action sheet (danh sách hành động)
states:
- open
- closed
- expanded
- collapsed
- dragging
behavior:
  role: dialog aria-modal (khi modal)
  keyboard:
  - Esc đóng
  - focus vào sheet khi mở, trả về khi đóng
native_equivalent:
  ios: .sheet + .presentationDetents / confirmationDialog
  android: ModalBottomSheet
checklist:
- Có nút đóng
- Không xếp chồng sheet
- Tôn trọng safe area
- Có nút đóng hiện rõ (không chỉ vuốt)
- Không chồng nhiều sheet
implementations:
  kit: <dialog class="ui-dialog ui-dialog--sheet" id="sheet" aria-labelledby="sheet-h" data-light-dismiss="" data-back-closes=""> <div class="ui-dialog__body"><h2 id="sheet-h">Lọc nhà hàng</h2> <div class="ui-chips" role="group" aria-label="Khoảng giá"><button class="ui-chip" aria-pressed="false">Dưới 200k</button><button class="ui-chip" aria-pressed="true">200–500k</button><button class="ui-chip" aria-pressed="false">Trên 500k</button></div> <div class="ui-chips" role="group" aria-label="Tiện ích"><button class="ui-chip" aria-pressed="false">Có chỗ đậu xe</button><button class="ui-chip" aria-pressed="false">Phòng riêng</button><button class="ui-chip" aria-pressed="false">Mở tới khuya</button></div> </div> <div class="ui-dialog__actions"><button class="ui-btn ui-btn--ghost" data-ui-close="">Xoá lọc</button><button class="ui-btn ui-btn--primary" data-ui-close="">Xem 48 quán</button></div> </dialog>
---

# Sheet · Bảng trượt

## Tổng quan

Bảng trượt từ đáy (hoặc cạnh) chứa nội dung/hành động phụ, có các mức chiều cao.

## Khi nào dùng / không dùng

**Dùng khi**

- chọn lựa nhanh, chi tiết phụ, chia sẻ, bộ lọc trên mobile

**Không dùng khi**

- luồng dài nhiều bước → màn mới
- desktop rộng → cmp.popover / cmp.dialog

## Giải phẫu & biến thể

**Giải phẫu:** scrim (modal) · container bo góc trên · grabber · header (tiêu đề + đóng) · content cuộn · actions dính đáy

**Biến thể:**
- modal
- non-modal / persistent (bản đồ)
- detents: medium / large
- action sheet (danh sách hành động)

**Hành vi:** role `dialog aria-modal (khi modal)`. Bàn phím: Esc đóng; focus vào sheet khi mở, trả về khi đóng

## Theo nền tảng

- **iOS / iPadOS**: detent .medium/.large, kéo grabber để đổi; vuốt xuống để đóng (trừ khi có dữ liệu chưa lưu)
- **Android**: ModalBottomSheet; Back hệ thống đóng sheet
- **tablet**: hiển thị dạng form sheet ở giữa hoặc popover neo vào nút

**Tương đương native:** ios: `.sheet + .presentationDetents / confirmationDialog`; android: `ModalBottomSheet`

## Trạng thái

- `open`
- `closed`
- `expanded`
- `collapsed`
- `dragging`

## Accessibility

- bẫy focus khi modal
- có nút đóng bấm được (không chỉ vuốt)

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<dialog class="ui-dialog ui-dialog--sheet" id="sheet" aria-labelledby="sheet-h" data-light-dismiss="" data-back-closes=""> <div class="ui-dialog__body"><h2 id="sheet-h">Lọc nhà hàng</h2> <div class="ui-chips" role="group" aria-label="Khoảng giá"><button class="ui-chip" aria-pressed="false">Dưới 200k</button><button class="ui-chip" aria-pressed="true">200–500k</button><button class="ui-chip" aria-pressed="false">Trên 500k</button></div> <div class="ui-chips" role="group" aria-label="Tiện ích"><button class="ui-chip" aria-pressed="false">Có chỗ đậu xe</button><button class="ui-chip" aria-pressed="false">Phòng riêng</button><button class="ui-chip" aria-pressed="false">Mở tới khuya</button></div> </div> <div class="ui-dialog__actions"><button class="ui-btn ui-btn--ghost" data-ui-close="">Xoá lọc</button><button class="ui-btn ui-btn--primary" data-ui-close="">Xem 48 quán</button></div> </dialog>
```

## Checklist

- [ ] Có nút đóng
- [ ] Không xếp chồng sheet
- [ ] Tôn trọng safe area
- [ ] Có nút đóng hiện rõ (không chỉ vuốt)
- [ ] Không chồng nhiều sheet

## Reference tiêu biểu

- `ref-000020` — Apple HIG — Sheets
- `ref-000026` — Material 3 — Bottom sheets
