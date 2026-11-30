---
id: plt.macos
kind: platform
name: macOS
name_vi: macOS
aliases:
- mac app
- appkit
- mac design
summary: Menu bar for all commands, toolbar + sidebar windows, keyboard-first, system materials and controls.
summary_vi: Menu bar chứa mọi lệnh, cửa sổ toolbar + sidebar, ưu tiên bàn phím, dùng vật liệu và control hệ thống.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- desktop-app
platforms:
- macos
form_factors:
- desktop
input_modes:
- pointer
- keyboard
tags:
- platform
- macos
- desktop
use_when:
- app Mac native hoặc Electron/Tauri trên Mac
avoid_when:
- —
related:
- cmp.menu-bar
- cmp.window
- cmp.sidebar
- int.keyboard-shortcuts
- lay.desktop-editor
anti_patterns:
- anti.web-chrome-in-desktop-app
- anti.hamburger-on-desktop
sources:
- title: HIG — Designing for macOS
  url: https://developer.apple.com/design/human-interface-guidelines/designing-for-macos
  type: guideline
maintainers:
- '@bynne2602'
version_covered: macOS 14–26
navigation_model: Cửa sổ với sidebar (NavigationSplitView) + toolbar; mọi lệnh có trong menu bar; Settings mở bằng ⌘,; nhiều cửa sổ/tab.
system_components:
- menu bar (NSMenu / .commands)
- toolbar
- NavigationSplitView sidebar
- Inspector
- Table
- popover
- sheet gắn cửa sổ
- Settings scene
metrics:
  control: regular ~22–28pt, small/mini nhỏ hơn
  cửa sổ: có min size, nhớ vị trí
  traffic lights: góc trái trên
typography_system: SF Pro, body 13pt mặc định trên Mac
must_follow:
- mọi lệnh có trong menu bar với phím tắt ⌘
- Edit menu chuẩn (Undo, Cut, Copy, Paste, Select All)
- ⌘, mở Settings; ⌘W đóng cửa sổ; ⌘Q thoát
- dùng vật liệu/vibrancy hệ thống cho sidebar
- hỗ trợ kéo thả file
- không bắt đóng cửa sổ cuối = thoát app (trừ app một cửa sổ)
review_rejection_risks:
- 'Mac App Store: sandbox thiếu entitlement; app không native cảm giác (chỉ là web bọc)'
checklist:
- Menu bar đủ
- Phím tắt ⌘ chuẩn
---

# macOS · macOS

## Tổng quan

Menu bar chứa mọi lệnh, cửa sổ toolbar + sidebar, ưu tiên bàn phím, dùng vật liệu và control hệ thống.

Tóm tắt bằng lời của repo, không trích nguyên văn; đọc bản gốc ở mục nguồn.

## Khi nào dùng / không dùng

**Dùng khi**

- app Mac native hoặc Electron/Tauri trên Mac

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Phiên bản:** macOS 14–26

**Mô hình điều hướng:** Cửa sổ với sidebar (NavigationSplitView) + toolbar; mọi lệnh có trong menu bar; Settings mở bằng ⌘,; nhiều cửa sổ/tab.

**Component hệ thống:** menu bar (NSMenu / .commands), toolbar, NavigationSplitView sidebar, Inspector, Table, popover, sheet gắn cửa sổ, Settings scene

**Số đo:**
- control: regular ~22–28pt, small/mini nhỏ hơn
- cửa sổ: có min size, nhớ vị trí
- traffic lights: góc trái trên

**Typography:** SF Pro, body 13pt mặc định trên Mac

**Bắt buộc tuân theo:**
- mọi lệnh có trong menu bar với phím tắt ⌘
- Edit menu chuẩn (Undo, Cut, Copy, Paste, Select All)
- ⌘, mở Settings; ⌘W đóng cửa sổ; ⌘Q thoát
- dùng vật liệu/vibrancy hệ thống cho sidebar
- hỗ trợ kéo thả file
- không bắt đóng cửa sổ cuối = thoát app (trừ app một cửa sổ)

**Rủi ro bị từ chối khi duyệt store:**
- Mac App Store: sandbox thiếu entitlement; app không native cảm giác (chỉ là web bọc)

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Menu bar đủ
- [ ] Phím tắt ⌘ chuẩn

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs plt.macos --all`.
