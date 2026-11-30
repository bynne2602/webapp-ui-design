---
id: lay.tablet-split
kind: layout
name: Tablet Adaptive Split
name_vi: Bố cục chia tablet
aliases:
- adaptive layout
- canonical layout
- supporting pane
- tablet layout
summary: 'Window-size-class driven layout: compact → single pane, medium → rail + pane, expanded → rail + list + detail.'
summary_vi: 'Bố cục theo size class cửa sổ: compact → 1 pane, medium → rail + pane, expanded → rail + list + detail.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- native-app
- pwa
- web-app
platforms:
- ios
- android
- web
form_factors:
- tablet
- foldable
input_modes:
- touch
- pointer
- keyboard
- stylus
themes:
- light
- dark
tags:
- tablet
- adaptive
- layout
use_when:
- app mobile chạy cả tablet/foldable/multi-window
avoid_when:
- chỉ phóng to layout phone
related:
- cmp.navigation-rail
- cmp.split-view
- lay.master-detail
- plt.ipados
- plt.android-material3
anti_patterns:
- anti.stretched-phone-layout
platform_overrides:
  ios:
    notes:
    - 'iPadOS: dùng horizontalSizeClass, hỗ trợ Split View/Slide Over/Stage Manager — cửa sổ có thể hẹp như phone'
  android:
    notes:
    - WindowSizeClass + canonical layouts (list-detail, supporting pane, feed)
form_factor_overrides:
  foldable:
    notes:
    - 'tư thế tabletop: nội dung trên, điều khiển dưới bản lề'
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
regions:
- navigation-rail
- list
- detail
grid:
  compact: '< 600dp: 1 pane + tab bar'
  medium: '600–839dp: rail + 1 pane (hoặc 2 pane hẹp)'
  expanded: '≥ 840dp: rail/drawer + list + detail'
  areas:
  - navigation-rail list detail
breakpoints:
  compact: <600dp
  medium: 600–839dp
  expanded: ≥840dp
content_priority:
- nội dung chính
- điều hướng
- nội dung hỗ trợ
scroll_behavior: pane độc lập
checklist:
- Kiểm 3 size class
- Không kéo giãn layout phone
- Hỗ trợ xoay + multi-window
---

# Tablet Adaptive Split · Bố cục chia tablet

## Tổng quan

Bố cục theo size class cửa sổ: compact → 1 pane, medium → rail + pane, expanded → rail + list + detail.

## Khi nào dùng / không dùng

**Dùng khi**

- app mobile chạy cả tablet/foldable/multi-window

**Không dùng khi**

- chỉ phóng to layout phone

## Giải phẫu & biến thể

**Vùng:** navigation-rail · list · detail

**Lưới:** compact: < 600dp: 1 pane + tab bar; medium: 600–839dp: rail + 1 pane (hoặc 2 pane hẹp); expanded: ≥ 840dp: rail/drawer + list + detail

**Breakpoint:** compact: <600dp; medium: 600–839dp; expanded: ≥840dp

**Ưu tiên nội dung:** nội dung chính > điều hướng > nội dung hỗ trợ

**Cuộn:** pane độc lập

## Theo nền tảng

- **iOS / iPadOS**: iPadOS: dùng horizontalSizeClass, hỗ trợ Split View/Slide Over/Stage Manager — cửa sổ có thể hẹp như phone
- **Android**: WindowSizeClass + canonical layouts (list-detail, supporting pane, feed)
- **foldable**: tư thế tabletop: nội dung trên, điều khiển dưới bản lề

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Kiểm 3 size class
- [ ] Không kéo giãn layout phone
- [ ] Hỗ trợ xoay + multi-window

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs lay.tablet-split --all`.
