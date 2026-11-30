---
id: plt.windows-fluent
kind: platform
name: Windows (Fluent 2)
name_vi: Windows theo Fluent
aliases:
- fluent design
- winui
- windows 11 design
summary: 'Fluent 2 on Windows 11: Mica/Acrylic materials, NavigationView, rounded corners, Segoe UI Variable, accessible high contrast.'
summary_vi: 'Fluent 2 trên Windows 11: vật liệu Mica/Acrylic, NavigationView, bo góc, Segoe UI Variable, hỗ trợ tương phản cao.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- desktop-app
platforms:
- windows
form_factors:
- desktop
- tablet
input_modes:
- pointer
- keyboard
- touch
- stylus
tags:
- platform
- windows
- desktop
use_when:
- app desktop Windows (WinUI, Electron, Tauri)
avoid_when:
- —
related:
- cmp.window
- cmp.menu-bar
- plt.electron
- plt.tauri
- lay.desktop-editor
anti_patterns:
- anti.web-chrome-in-desktop-app
- anti.hamburger-on-desktop
sources:
- title: Fluent 2 Design System
  url: https://fluent2.microsoft.design/
  type: guideline
- title: Windows app design
  url: https://learn.microsoft.com/windows/apps/design/
  type: guideline
maintainers:
- '@bynne2602'
version_covered: Windows 10/11, WinUI 3
navigation_model: NavigationView (left/top), TabView cho tài liệu, CommandBar cho lệnh; cửa sổ hỗ trợ Snap Layouts.
system_components:
- NavigationView
- CommandBar
- TabView
- ContentDialog
- InfoBar
- TeachingTip
- ToggleSwitch
- NumberBox
- Mica/Acrylic
metrics:
  title bar: ~32px (48px khi có tab/nav tích hợp)
  vùng chạm khuyến nghị: ~40×40 epx cho touch
  bo góc: 4px control, 8px cửa sổ/flyout
typography_system: Segoe UI Variable (Caption 12 / Body 14 / Subtitle 20 / Title 28 / Display 68)
must_follow:
- nút cửa sổ bên phải, hỗ trợ Snap Layouts
- phím tắt Ctrl, phím truy cập Alt
- hỗ trợ chế độ Contrast themes của Windows
- tôn trọng theme sáng/tối và màu accent hệ thống
- DPI scaling 100–200%
review_rejection_risks:
- 'Microsoft Store: cài đặt không im lặng, thiếu chính sách quyền riêng tư'
checklist:
- Contrast themes
- DPI scaling
- Snap Layouts
---

# Windows (Fluent 2) · Windows theo Fluent

## Tổng quan

Fluent 2 trên Windows 11: vật liệu Mica/Acrylic, NavigationView, bo góc, Segoe UI Variable, hỗ trợ tương phản cao.

Tóm tắt bằng lời của repo, không trích nguyên văn; đọc bản gốc ở mục nguồn.

## Khi nào dùng / không dùng

**Dùng khi**

- app desktop Windows (WinUI, Electron, Tauri)

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Phiên bản:** Windows 10/11, WinUI 3

**Mô hình điều hướng:** NavigationView (left/top), TabView cho tài liệu, CommandBar cho lệnh; cửa sổ hỗ trợ Snap Layouts.

**Component hệ thống:** NavigationView, CommandBar, TabView, ContentDialog, InfoBar, TeachingTip, ToggleSwitch, NumberBox, Mica/Acrylic

**Số đo:**
- title bar: ~32px (48px khi có tab/nav tích hợp)
- vùng chạm khuyến nghị: ~40×40 epx cho touch
- bo góc: 4px control, 8px cửa sổ/flyout

**Typography:** Segoe UI Variable (Caption 12 / Body 14 / Subtitle 20 / Title 28 / Display 68)

**Bắt buộc tuân theo:**
- nút cửa sổ bên phải, hỗ trợ Snap Layouts
- phím tắt Ctrl, phím truy cập Alt
- hỗ trợ chế độ Contrast themes của Windows
- tôn trọng theme sáng/tối và màu accent hệ thống
- DPI scaling 100–200%

**Rủi ro bị từ chối khi duyệt store:**
- Microsoft Store: cài đặt không im lặng, thiếu chính sách quyền riêng tư

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Contrast themes
- [ ] DPI scaling
- [ ] Snap Layouts

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs plt.windows-fluent --all`.
