---
id: plt.android-material3
kind: platform
name: Android (Material 3)
name_vi: Android theo Material 3
aliases:
- material design
- material you
- m3
- android design
summary: 'Material 3: dynamic color, navigation bar/rail/drawer by window size, predictive back, edge-to-edge.'
summary_vi: 'Material 3: màu động, navigation bar/rail/drawer theo kích thước cửa sổ, predictive back, hiển thị tràn viền.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- native-app
platforms:
- android
form_factors:
- phone
- foldable
- tablet
input_modes:
- touch
- keyboard
- pointer
- stylus
tags:
- platform
- android
- mobile
- material
- core
use_when:
- app Android native hoặc cross-platform
avoid_when:
- —
related:
- cmp.tab-bar
- cmp.navigation-rail
- cmp.fab
- lay.tablet-split
- mot.screen-push
anti_patterns:
- anti.tiny-touch-target
- anti.permission-on-launch
sources:
- title: Material Design 3
  url: https://m3.material.io/
  type: guideline
- title: Android — Adaptive layouts
  url: https://developer.android.com/develop/ui/compose/layouts/adaptive
  type: guideline
maintainers:
- '@bynne2602'
version_covered: Android 14–16, Material 3 (bao gồm Material 3 Expressive — kiểm tài liệu mới nhất)
navigation_model: Navigation bar (compact) → navigation rail (medium) → drawer cố định (expanded); Back hệ thống luôn hoạt động (predictive back);
  FAB cho hành động tạo chính.
system_components:
- NavigationBar
- NavigationRail
- ModalNavigationDrawer
- TopAppBar
- FloatingActionButton
- ModalBottomSheet
- Snackbar
- SearchBar
- SegmentedButton
- DatePicker
metrics:
  vùng chạm: ≥ 48×48dp
  navigation bar: 80dp
  top app bar: 64dp (small)
  window size class: compact < 600dp, medium 600–839, expanded ≥ 840
typography_system: Material type scale (display/headline/title/body/label), đơn vị sp theo cỡ chữ hệ thống
must_follow:
- 'edge-to-edge: vẽ dưới system bar, xử lý insets'
- Back hệ thống luôn đúng, hỗ trợ predictive back
- điều hướng theo window size class
- vùng chạm 48dp
- hỗ trợ dynamic color hoặc theme riêng có dark
- notification channel theo loại
review_rejection_risks:
- xin quyền không cần thiết / không giải thích (chính sách Play)
- target API level cũ
- bán hàng số ngoài Play Billing khi bị yêu cầu
checklist:
- Edge-to-edge
- Predictive back
- Window size class
---

# Android (Material 3) · Android theo Material 3

## Tổng quan

Material 3: màu động, navigation bar/rail/drawer theo kích thước cửa sổ, predictive back, hiển thị tràn viền.

Tóm tắt bằng lời của repo, không trích nguyên văn; đọc bản gốc ở mục nguồn.

## Khi nào dùng / không dùng

**Dùng khi**

- app Android native hoặc cross-platform

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Phiên bản:** Android 14–16, Material 3 (bao gồm Material 3 Expressive — kiểm tài liệu mới nhất)

**Mô hình điều hướng:** Navigation bar (compact) → navigation rail (medium) → drawer cố định (expanded); Back hệ thống luôn hoạt động (predictive back); FAB cho hành động tạo chính.

**Component hệ thống:** NavigationBar, NavigationRail, ModalNavigationDrawer, TopAppBar, FloatingActionButton, ModalBottomSheet, Snackbar, SearchBar, SegmentedButton, DatePicker

**Số đo:**
- vùng chạm: ≥ 48×48dp
- navigation bar: 80dp
- top app bar: 64dp (small)
- window size class: compact < 600dp, medium 600–839, expanded ≥ 840

**Typography:** Material type scale (display/headline/title/body/label), đơn vị sp theo cỡ chữ hệ thống

**Bắt buộc tuân theo:**
- edge-to-edge: vẽ dưới system bar, xử lý insets
- Back hệ thống luôn đúng, hỗ trợ predictive back
- điều hướng theo window size class
- vùng chạm 48dp
- hỗ trợ dynamic color hoặc theme riêng có dark
- notification channel theo loại

**Rủi ro bị từ chối khi duyệt store:**
- xin quyền không cần thiết / không giải thích (chính sách Play)
- target API level cũ
- bán hàng số ngoài Play Billing khi bị yêu cầu

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Edge-to-edge
- [ ] Predictive back
- [ ] Window size class

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs plt.android-material3 --all`.
