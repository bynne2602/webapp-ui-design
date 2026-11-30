---
id: plt.ipados
kind: platform
name: iPadOS
name_vi: iPadOS
aliases:
- ipad
- ipad app
- stage manager
summary: iOS conventions plus sidebars, split views, multitasking windows, pointer and keyboard support, Pencil.
summary_vi: Quy ước iOS cộng thêm sidebar, split view, đa cửa sổ, hỗ trợ con trỏ, bàn phím và Pencil.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- native-app
platforms:
- ios
form_factors:
- tablet
input_modes:
- touch
- pointer
- keyboard
- stylus
tags:
- platform
- ios
- tablet
use_when:
- app chạy trên iPad
avoid_when:
- phóng to giao diện iPhone
related:
- plt.ios-hig
- lay.tablet-split
- cmp.split-view
- cmp.sidebar
anti_patterns:
- anti.stretched-phone-layout
sources:
- title: HIG — Designing for iPadOS
  url: https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados
  type: guideline
maintainers:
- '@bynne2602'
version_covered: iPadOS 17–26
navigation_model: NavigationSplitView (sidebar → content → detail); tab bar có thể chuyển thành sidebar; cửa sổ có thể thu hẹp như iPhone (Slide
  Over, Stage Manager) nên phải thích ứng theo size class.
system_components:
- NavigationSplitView
- TabView(.sidebarAdaptable)
- Inspector
- popover
- keyboard shortcuts (commands)
- hover effect (pointer)
- PencilKit
metrics:
  vùng chạm: ≥ 44pt (pointer vẫn dùng vùng này)
  size class: regular/compact thay đổi theo cửa sổ
  sidebar: ~320pt
typography_system: như iOS, Dynamic Type
must_follow:
- thích ứng theo horizontalSizeClass, không theo thiết bị
- hỗ trợ xoay và đa cửa sổ
- phím tắt cho lệnh chính (giữ ⌘ để xem)
- hover effect cho pointer
- popover thay vì sheet toàn màn khi phù hợp
review_rejection_risks:
- app iPhone chạy chế độ phóng to trên iPad khi khai báo hỗ trợ iPad
- layout vỡ ở Split View
checklist:
- Size class
- Đa cửa sổ
- Phím tắt
---

# iPadOS · iPadOS

## Tổng quan

Quy ước iOS cộng thêm sidebar, split view, đa cửa sổ, hỗ trợ con trỏ, bàn phím và Pencil.

Tóm tắt bằng lời của repo, không trích nguyên văn; đọc bản gốc ở mục nguồn.

## Khi nào dùng / không dùng

**Dùng khi**

- app chạy trên iPad

**Không dùng khi**

- phóng to giao diện iPhone

## Giải phẫu & biến thể

**Phiên bản:** iPadOS 17–26

**Mô hình điều hướng:** NavigationSplitView (sidebar → content → detail); tab bar có thể chuyển thành sidebar; cửa sổ có thể thu hẹp như iPhone (Slide Over, Stage Manager) nên phải thích ứng theo size class.

**Component hệ thống:** NavigationSplitView, TabView(.sidebarAdaptable), Inspector, popover, keyboard shortcuts (commands), hover effect (pointer), PencilKit

**Số đo:**
- vùng chạm: ≥ 44pt (pointer vẫn dùng vùng này)
- size class: regular/compact thay đổi theo cửa sổ
- sidebar: ~320pt

**Typography:** như iOS, Dynamic Type

**Bắt buộc tuân theo:**
- thích ứng theo horizontalSizeClass, không theo thiết bị
- hỗ trợ xoay và đa cửa sổ
- phím tắt cho lệnh chính (giữ ⌘ để xem)
- hover effect cho pointer
- popover thay vì sheet toàn màn khi phù hợp

**Rủi ro bị từ chối khi duyệt store:**
- app iPhone chạy chế độ phóng to trên iPad khi khai báo hỗ trợ iPad
- layout vỡ ở Split View

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Size class
- [ ] Đa cửa sổ
- [ ] Phím tắt

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs plt.ipados --all`.
