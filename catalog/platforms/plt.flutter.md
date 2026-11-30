---
id: plt.flutter
kind: platform
name: Flutter
name_vi: Flutter
aliases:
- dart ui
- flutter app
summary: 'Self-rendered UI across platforms: Material 3 by default, Cupertino or adaptive widgets where iOS users expect them.'
summary_vi: 'UI tự vẽ trên mọi nền tảng: mặc định Material 3, dùng Cupertino hoặc widget thích ứng nơi người dùng iOS kỳ vọng.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- native-app
- desktop-app
- web-app
platforms:
- ios
- android
- web
- windows
- macos
- linux
form_factors:
- phone
- tablet
- desktop
input_modes:
- touch
- pointer
- keyboard
tags:
- platform
- cross-platform
use_when:
- một codebase cho nhiều nền tảng
avoid_when:
- —
related:
- plt.android-material3
- plt.ios-hig
- lay.tablet-split
anti_patterns:
- anti.stretched-phone-layout
sources:
- title: Flutter — Adaptive and responsive design
  url: https://docs.flutter.dev/ui/adaptive-responsive
  type: guideline
maintainers:
- '@bynne2602'
version_covered: Flutter 3.x, Material 3 mặc định
navigation_model: go_router / Navigator 2; NavigationBar/Rail theo breakpoint; CupertinoPageRoute trên iOS để có vuốt back.
system_components:
- MaterialApp + ThemeData(useMaterial3)
- NavigationBar / NavigationRail
- Switch.adaptive
- showAdaptiveDialog
- CupertinoPageScaffold
- Semantics
metrics:
  vùng chạm: kMinInteractiveDimension 48
  breakpoint: LayoutBuilder / MediaQuery theo window size class
must_follow:
- widget .adaptive cho control khác biệt iOS/Android
- page transition theo platform
- Semantics cho widget tự vẽ
- MediaQuery.textScaler không bị khóa
- 'web: bật semantics để screen reader đọc được'
checklist:
- Adaptive widgets
- Semantics
---

# Flutter · Flutter

## Tổng quan

UI tự vẽ trên mọi nền tảng: mặc định Material 3, dùng Cupertino hoặc widget thích ứng nơi người dùng iOS kỳ vọng.

Tóm tắt bằng lời của repo, không trích nguyên văn; đọc bản gốc ở mục nguồn.

## Khi nào dùng / không dùng

**Dùng khi**

- một codebase cho nhiều nền tảng

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Phiên bản:** Flutter 3.x, Material 3 mặc định

**Mô hình điều hướng:** go_router / Navigator 2; NavigationBar/Rail theo breakpoint; CupertinoPageRoute trên iOS để có vuốt back.

**Component hệ thống:** MaterialApp + ThemeData(useMaterial3), NavigationBar / NavigationRail, Switch.adaptive, showAdaptiveDialog, CupertinoPageScaffold, Semantics

**Số đo:**
- vùng chạm: kMinInteractiveDimension 48
- breakpoint: LayoutBuilder / MediaQuery theo window size class

**Bắt buộc tuân theo:**
- widget .adaptive cho control khác biệt iOS/Android
- page transition theo platform
- Semantics cho widget tự vẽ
- MediaQuery.textScaler không bị khóa
- web: bật semantics để screen reader đọc được

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Adaptive widgets
- [ ] Semantics

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs plt.flutter --all`.
