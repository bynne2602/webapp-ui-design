---
id: ptn.settings
kind: pattern
name: Settings
name_vi: Cài đặt
aliases:
- preferences
- account settings
- cài đặt
- tùy chọn
summary: Grouped, searchable preferences with immediate or explicit save, following platform conventions.
summary_vi: Thiết lập được nhóm, tìm được, lưu ngay hoặc lưu rõ ràng, theo quy ước nền tảng.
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
- settings
- productivity
use_when:
- app có > 5 tùy chọn
avoid_when:
- thiết lập nên là mặc định thông minh thay vì hỏi
related:
- cmp.switch
- lay.master-detail
- ptn.notifications
anti_patterns:
- anti.color-only-status
platform_overrides:
  macos:
    notes:
    - cửa sổ Settings mở bằng ⌘, ; tab toolbar hoặc sidebar
  ios:
    notes:
    - List insetGrouped; cài đặt hệ thống của app nằm trong app Settings
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Apple HIG — Settings
  url: https://developer.apple.com/design/human-interface-guidelines/settings
  type: guideline
  accessed: '2026-11-28'
  note: Trang hướng dẫn màn cài đặt của Apple (render bằng JS).
maintainers:
- '@bynne2602'
problem: Cài đặt rải rác, không biết đã lưu chưa, không tìm được tùy chọn.
solution: Nhóm theo nhiệm vụ, dùng switch cho hiệu lực ngay và nút Lưu cho form; có tìm kiếm khi nhiều; vùng nguy hiểm (xóa tài khoản) tách riêng.
steps:
- Danh mục nhóm
- 'Trang nhóm: hàng list + control'
- Lưu (ngay hoặc nút)
- Vùng nguy hiểm cuối trang
components:
- cmp.list
- cmp.switch
- cmp.select
- cmp.split-view
- cmp.dialog
- cmp.search-field
variants:
- mobile list drill-down
- desktop sidebar + panel
- settings window (macOS)
metrics:
- tìm được cài đặt (task success)
checklist:
- Biết đã lưu chưa
- Vùng nguy hiểm tách riêng
---

# Settings · Cài đặt

## Tổng quan

Thiết lập được nhóm, tìm được, lưu ngay hoặc lưu rõ ràng, theo quy ước nền tảng.

## Khi nào dùng / không dùng

**Dùng khi**

- app có > 5 tùy chọn

**Không dùng khi**

- thiết lập nên là mặc định thông minh thay vì hỏi

## Giải phẫu & biến thể

**Vấn đề:** Cài đặt rải rác, không biết đã lưu chưa, không tìm được tùy chọn.

**Giải pháp:** Nhóm theo nhiệm vụ, dùng switch cho hiệu lực ngay và nút Lưu cho form; có tìm kiếm khi nhiều; vùng nguy hiểm (xóa tài khoản) tách riêng.

**Các bước:**
1. Danh mục nhóm
2. Trang nhóm: hàng list + control
3. Lưu (ngay hoặc nút)
4. Vùng nguy hiểm cuối trang

**Component:** `cmp.list`, `cmp.switch`, `cmp.select`, `cmp.split-view`, `cmp.dialog`, `cmp.search-field`

**Biến thể:**
- mobile list drill-down
- desktop sidebar + panel
- settings window (macOS)

**Đo hiệu quả:** tìm được cài đặt (task success)

## Theo nền tảng

- **macOS**: cửa sổ Settings mở bằng ⌘, ; tab toolbar hoặc sidebar
- **iOS / iPadOS**: List insetGrouped; cài đặt hệ thống của app nằm trong app Settings

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Biết đã lưu chưa
- [ ] Vùng nguy hiểm tách riêng

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.settings --all`.
