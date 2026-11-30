---
id: lay.ide-like
kind: layout
name: IDE-like Workbench
name_vi: Bố cục kiểu IDE
aliases:
- workbench
- code editor layout
- activity bar
- vs code layout
summary: Activity bar + side bar + tabbed editors (split) + bottom panel (terminal/logs) + status bar.
summary_vi: Activity bar + side bar + editor dạng tab (chia được) + panel dưới (terminal/log) + thanh trạng thái.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- desktop-app
- web-app
platforms:
- windows
- macos
- linux
- web
form_factors:
- desktop
input_modes:
- keyboard
- pointer
industries:
- developer-tools
- productivity
themes:
- light
- dark
density:
- compact
tags:
- desktop
- developer
- layout
use_when:
- công cụ cho dev, data, dashboard vận hành nhiều panel
avoid_when:
- người dùng phổ thông
related:
- ptn.command-palette
- int.keyboard-shortcuts
- cmp.tabs
- cmp.split-view
anti_patterns:
- anti.hover-only-disclosure
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
regions:
- navigation-rail
- sidebar
- main
- panel
- status-bar
grid:
  columns: 48px 260px 1fr
  rows: 1fr 240px 22px
  areas:
  - navigation-rail sidebar main
  - navigation-rail sidebar panel
  - status-bar status-bar status-bar
breakpoints:
  desktop: panel và sidebar ẩn/hiện bằng phím tắt
content_priority:
- editor
- explorer
- output
scroll_behavior: mỗi vùng cuộn riêng; layout nhớ theo workspace
checklist:
- Command palette
- Mọi panel có phím tắt
- Nhớ layout
---

# IDE-like Workbench · Bố cục kiểu IDE

## Tổng quan

Activity bar + side bar + editor dạng tab (chia được) + panel dưới (terminal/log) + thanh trạng thái.

## Khi nào dùng / không dùng

**Dùng khi**

- công cụ cho dev, data, dashboard vận hành nhiều panel

**Không dùng khi**

- người dùng phổ thông

## Giải phẫu & biến thể

**Vùng:** navigation-rail · sidebar · main · panel · status-bar

**Lưới:** columns: 48px 260px 1fr; rows: 1fr 240px 22px

**Breakpoint:** desktop: panel và sidebar ẩn/hiện bằng phím tắt

**Ưu tiên nội dung:** editor > explorer > output

**Cuộn:** mỗi vùng cuộn riêng; layout nhớ theo workspace

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Command palette
- [ ] Mọi panel có phím tắt
- [ ] Nhớ layout

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs lay.ide-like --all`.
