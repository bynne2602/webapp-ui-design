---
id: cmp.date-picker
kind: component
name: Date Picker
name_vi: Chọn ngày
aliases:
- calendar picker
- datepicker
- lịch chọn ngày
- date range picker
summary: Choose a date or range via calendar grid, with typed entry as an alternative.
summary_vi: Chọn ngày hoặc khoảng ngày bằng lưới lịch, có thể gõ trực tiếp.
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
- input
- form
- date
use_when:
- đặt lịch, chọn ngày đi/về, lọc theo khoảng ngày
avoid_when:
- ngày sinh → 3 ô hoặc gõ trực tiếp (cuộn lịch về 1990 rất mệt)
related:
- cmp.text-field
- cmp.popover
- cmp.sheet
- fnd.vietnamese-typography
anti_patterns:
- anti.placeholder-as-label
tokens:
- color.action.primary
- radius.md
- shadow.3
platform_overrides:
  ios:
    notes:
    - dùng DatePicker compact trong form; graphical cho màn chọn lịch riêng
  web:
    notes:
    - <input type=date> chấp nhận được cho form đơn giản; custom khi cần range/giá theo ngày
form_factor_overrides:
  phone:
    notes:
    - mở dạng bottom sheet toàn chiều ngang; range hiển thị cuộn dọc nhiều tháng
  desktop:
    notes:
    - popover 2 tháng cạnh nhau cho range
a11y:
- mỗi ô ngày có tên đầy đủ (“Thứ Hai, 1 tháng 12 năm 2026”)
- cho phép gõ tay
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Date pickers
  url: https://m3.material.io/components/date-pickers/overview
  type: guideline
  accessed: '2026-11-28'
  note: Trang component date picker của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- input + icon lịch
- popover/sheet
- header tháng + nút trước/sau
- lưới ngày
- ngày hôm nay
- khoảng đã chọn
- nút Áp dụng (range)
variants:
- single date
- range
- date + time
- inline calendar
states:
- default
- focus-visible
- open
- selected
- disabled
- error
behavior:
  role: dialog chứa grid
  keyboard:
  - mũi tên di chuyển ngày
  - PageUp/PageDown đổi tháng
  - Enter chọn
  - Esc đóng
content_rules:
- 'định dạng theo locale: vi-VN dd/MM/yyyy, tuần bắt đầu thứ Hai'
- 'hiển thị thứ: T2…CN'
native_equivalent:
  ios: DatePicker (.graphical/.compact)
  android: DatePicker / DateRangePicker (Material 3)
  windows: CalendarDatePicker
  macos: DatePicker
checklist:
- Đúng định dạng locale
- Gõ tay được
- Ngày không hợp lệ bị vô hiệu và có lý do
---

# Date Picker · Chọn ngày

## Tổng quan

Chọn ngày hoặc khoảng ngày bằng lưới lịch, có thể gõ trực tiếp.

## Khi nào dùng / không dùng

**Dùng khi**

- đặt lịch, chọn ngày đi/về, lọc theo khoảng ngày

**Không dùng khi**

- ngày sinh → 3 ô hoặc gõ trực tiếp (cuộn lịch về 1990 rất mệt)

## Giải phẫu & biến thể

**Giải phẫu:** input + icon lịch · popover/sheet · header tháng + nút trước/sau · lưới ngày · ngày hôm nay · khoảng đã chọn · nút Áp dụng (range)

**Biến thể:**
- single date
- range
- date + time
- inline calendar

**Nội dung:**
- định dạng theo locale: vi-VN dd/MM/yyyy, tuần bắt đầu thứ Hai
- hiển thị thứ: T2…CN

**Hành vi:** role `dialog chứa grid`. Bàn phím: mũi tên di chuyển ngày; PageUp/PageDown đổi tháng; Enter chọn; Esc đóng

## Theo nền tảng

- **iOS / iPadOS**: dùng DatePicker compact trong form; graphical cho màn chọn lịch riêng
- **Web**: <input type=date> chấp nhận được cho form đơn giản; custom khi cần range/giá theo ngày
- **phone**: mở dạng bottom sheet toàn chiều ngang; range hiển thị cuộn dọc nhiều tháng
- **desktop**: popover 2 tháng cạnh nhau cho range

**Tương đương native:** ios: `DatePicker (.graphical/.compact)`; android: `DatePicker / DateRangePicker (Material 3)`; windows: `CalendarDatePicker`; macos: `DatePicker`

## Trạng thái

- `default`
- `focus-visible`
- `open`
- `selected`
- `disabled`
- `error`

## Accessibility

- mỗi ô ngày có tên đầy đủ (“Thứ Hai, 1 tháng 12 năm 2026”)
- cho phép gõ tay

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Đúng định dạng locale
- [ ] Gõ tay được
- [ ] Ngày không hợp lệ bị vô hiệu và có lý do

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.date-picker --all`.
