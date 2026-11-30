---
id: plt.react-native
kind: platform
name: React Native
name_vi: React Native
aliases:
- rn
- expo
summary: 'One codebase, two platforms: use native navigation patterns per OS, platform-specific components where conventions differ.'
summary_vi: 'Một codebase, hai nền tảng: dùng điều hướng native theo từng OS và component riêng nơi quy ước khác nhau.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- native-app
platforms:
- ios
- android
form_factors:
- phone
- tablet
input_modes:
- touch
tags:
- platform
- cross-platform
- mobile
use_when:
- team React làm app mobile
avoid_when:
- —
related:
- plt.ios-hig
- plt.android-material3
- cmp.tab-bar
anti_patterns:
- anti.tiny-touch-target
sources:
- title: React Native Docs
  url: https://reactnative.dev/docs/getting-started
  type: guideline
maintainers:
- '@bynne2602'
version_covered: React Native New Architecture / Expo SDK hiện hành
navigation_model: React Navigation (native-stack + bottom-tabs) để có transition và back gesture native.
system_components:
- '@react-navigation/native-stack'
- bottom-tabs
- Pressable
- Switch
- Modal / bottom sheet lib
- Platform.select
- useColorScheme
- AccessibilityInfo
metrics:
  vùng chạm: hitSlop để đạt 44pt / 48dp
  font: allowFontScaling bật (mặc định)
must_follow:
- native-stack thay vì JS stack để giữ back gesture
- Platform.select cho khác biệt iOS/Android (date picker, alert, nút back)
- không tắt allowFontScaling
- accessibilityLabel/Role trên Pressable
- SafeAreaView / react-native-safe-area-context
checklist:
- native-stack
- Safe area
- Font scaling
---

# React Native · React Native

## Tổng quan

Một codebase, hai nền tảng: dùng điều hướng native theo từng OS và component riêng nơi quy ước khác nhau.

Tóm tắt bằng lời của repo, không trích nguyên văn; đọc bản gốc ở mục nguồn.

## Khi nào dùng / không dùng

**Dùng khi**

- team React làm app mobile

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Phiên bản:** React Native New Architecture / Expo SDK hiện hành

**Mô hình điều hướng:** React Navigation (native-stack + bottom-tabs) để có transition và back gesture native.

**Component hệ thống:** @react-navigation/native-stack, bottom-tabs, Pressable, Switch, Modal / bottom sheet lib, Platform.select, useColorScheme, AccessibilityInfo

**Số đo:**
- vùng chạm: hitSlop để đạt 44pt / 48dp
- font: allowFontScaling bật (mặc định)

**Bắt buộc tuân theo:**
- native-stack thay vì JS stack để giữ back gesture
- Platform.select cho khác biệt iOS/Android (date picker, alert, nút back)
- không tắt allowFontScaling
- accessibilityLabel/Role trên Pressable
- SafeAreaView / react-native-safe-area-context

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] native-stack
- [ ] Safe area
- [ ] Font scaling

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs plt.react-native --all`.
