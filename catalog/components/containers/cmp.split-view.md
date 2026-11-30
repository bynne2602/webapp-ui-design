---
id: cmp.split-view
kind: component
name: Split View
name_vi: Chia đôi màn hình
aliases:
- split pane
- master detail view
- resizable panes
- two pane
summary: Two or three resizable columns (list → detail → inspector) shown side by side on large screens.
summary_vi: Hai hoặc ba cột co giãn (danh sách → chi tiết → thanh thuộc tính) đặt cạnh nhau trên màn lớn.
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
- tablet
- foldable
- desktop
input_modes:
- pointer
- keyboard
- touch
themes:
- light
- dark
- high-contrast
tags:
- container
- layout
- tablet
- desktop
use_when:
- mail, ghi chú, file, cài đặt trên tablet/desktop
avoid_when:
- phone → stack điều hướng
related:
- lay.master-detail
- lay.tablet-split
- cmp.sidebar
anti_patterns:
- anti.stretched-phone-layout
tokens:
- color.border.subtle
- size.sidebar.expanded
platform_overrides:
  android:
    notes:
    - 'canonical layout list-detail; foldable mở: 2 pane hai bên bản lề'
  ios:
    notes:
    - 'iPad: sidebar + content + detail; thu gọn thành stack khi Slide Over'
form_factor_overrides:
  foldable:
    notes:
    - không đặt nội dung chính đè lên bản lề
a11y:
- divider có role separator và điều khiển bằng phím
- mỗi pane là landmark có tên
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Apple HIG — Split views
  url: https://developer.apple.com/design/human-interface-guidelines/split-views
  type: guideline
  accessed: '2026-11-28'
  note: Trang hướng dẫn split view của Apple (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- primary column
- divider (kéo được)
- secondary column
- inspector (tùy chọn)
variants:
- 2 cột
- 3 cột
- collapsible sidebar
states:
- default
- dragging
- collapsed
- expanded
- focus-visible
behavior:
  role: separator (aria-valuenow) cho divider
  keyboard:
  - ←/→ trên divider để đổi kích thước
  - F6 chuyển giữa pane (desktop)
native_equivalent:
  ios: NavigationSplitView
  macos: NavigationSplitView / HSplitView
  windows: SplitView / TwoPaneView
  android: ListDetailPaneScaffold
checklist:
- Nhớ độ rộng pane
- Thu gọn đúng khi hẹp
---

# Split View · Chia đôi màn hình

## Tổng quan

Hai hoặc ba cột co giãn (danh sách → chi tiết → thanh thuộc tính) đặt cạnh nhau trên màn lớn.

## Khi nào dùng / không dùng

**Dùng khi**

- mail, ghi chú, file, cài đặt trên tablet/desktop

**Không dùng khi**

- phone → stack điều hướng

## Giải phẫu & biến thể

**Giải phẫu:** primary column · divider (kéo được) · secondary column · inspector (tùy chọn)

**Biến thể:**
- 2 cột
- 3 cột
- collapsible sidebar

**Hành vi:** role `separator (aria-valuenow) cho divider`. Bàn phím: ←/→ trên divider để đổi kích thước; F6 chuyển giữa pane (desktop)

## Theo nền tảng

- **Android**: canonical layout list-detail; foldable mở: 2 pane hai bên bản lề
- **iOS / iPadOS**: iPad: sidebar + content + detail; thu gọn thành stack khi Slide Over
- **foldable**: không đặt nội dung chính đè lên bản lề

**Tương đương native:** ios: `NavigationSplitView`; macos: `NavigationSplitView / HSplitView`; windows: `SplitView / TwoPaneView`; android: `ListDetailPaneScaffold`

## Trạng thái

- `default`
- `dragging`
- `collapsed`
- `expanded`
- `focus-visible`

## Accessibility

- divider có role separator và điều khiển bằng phím
- mỗi pane là landmark có tên

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Nhớ độ rộng pane
- [ ] Thu gọn đúng khi hẹp

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.split-view --all`.
