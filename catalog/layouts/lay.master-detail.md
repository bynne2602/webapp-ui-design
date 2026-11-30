---
id: lay.master-detail
kind: layout
name: Master–Detail
name_vi: Danh sách – chi tiết
aliases:
- list detail
- inbox layout
- two pane
- danh sách chi tiết
summary: 'List of items with a detail pane: stacked navigation on phones, side-by-side on large screens.'
summary_vi: 'Danh sách mục kèm khung chi tiết: phone thì push màn mới, màn lớn thì đặt cạnh nhau.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- web-app
- native-app
- desktop-app
platforms:
- any
form_factors:
- phone
- tablet
- desktop
- foldable
themes:
- light
- dark
tags:
- layout
- navigation
- adaptive
use_when:
- mail, chat, ghi chú, danh bạ, cài đặt
avoid_when:
- mục không có chi tiết riêng
related:
- cmp.split-view
- cmp.list
- lay.tablet-split
- ptn.settings
anti_patterns:
- anti.stretched-phone-layout
platform_overrides:
  ios:
    notes:
    - NavigationSplitView tự thu thành stack trên iPhone
  android:
    notes:
    - ListDetailPaneScaffold (canonical layout)
form_factor_overrides:
  phone:
    notes:
    - dùng navigation stack, nút back về list giữ vị trí cuộn
  tablet:
    notes:
    - portrait có thể overlay list
  foldable:
    notes:
    - 'mở: list một nửa, detail nửa kia, tránh bản lề'
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Microsoft Learn — List/details
  url: https://learn.microsoft.com/en-us/windows/apps/design/controls/list-details
  type: guideline
  accessed: '2026-11-28'
  note: Xếp chồng ở 320–640 epx, cạnh nhau từ 641 epx.
maintainers:
- '@bynne2602'
regions:
- list
- detail
- toolbar
grid:
  columns: minmax(280px,360px) 1fr
  areas:
  - list detail
breakpoints:
  phone: 'stack: list → push detail'
  tablet: ≥ 600 (landscape) 2 pane
  desktop: 2–3 pane
content_priority:
- list
- detail
scroll_behavior: mỗi pane cuộn độc lập; giữ mục đang chọn khi đổi kích thước
checklist:
- Giữ selection khi xoay
- Back đúng trên phone
---

# Master–Detail · Danh sách – chi tiết

## Tổng quan

Danh sách mục kèm khung chi tiết: phone thì push màn mới, màn lớn thì đặt cạnh nhau.

## Khi nào dùng / không dùng

**Dùng khi**

- mail, chat, ghi chú, danh bạ, cài đặt

**Không dùng khi**

- mục không có chi tiết riêng

## Giải phẫu & biến thể

**Vùng:** list · detail · toolbar

**Lưới:** columns: minmax(280px,360px) 1fr

**Breakpoint:** phone: stack: list → push detail; tablet: ≥ 600 (landscape) 2 pane; desktop: 2–3 pane

**Ưu tiên nội dung:** list > detail

**Cuộn:** mỗi pane cuộn độc lập; giữ mục đang chọn khi đổi kích thước

## Theo nền tảng

- **iOS / iPadOS**: NavigationSplitView tự thu thành stack trên iPhone
- **Android**: ListDetailPaneScaffold (canonical layout)
- **phone**: dùng navigation stack, nút back về list giữ vị trí cuộn
- **tablet**: portrait có thể overlay list
- **foldable**: mở: list một nửa, detail nửa kia, tránh bản lề

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Giữ selection khi xoay
- [ ] Back đúng trên phone

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs lay.master-detail --all`.
