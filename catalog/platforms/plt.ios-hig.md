---
id: plt.ios-hig
kind: platform
name: iOS (Human Interface Guidelines)
name_vi: iOS theo HIG
aliases:
- hig
- apple guidelines
- iphone
- ios design
summary: 'Clarity and deference to content: tab bar + navigation stacks, large titles, SF fonts/Symbols, Dynamic Type, safe areas.'
summary_vi: 'Rõ ràng và nhường chỗ cho nội dung: tab bar + navigation stack, large title, font/Symbols SF, Dynamic Type, safe area.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- native-app
platforms:
- ios
form_factors:
- phone
input_modes:
- touch
- voice
tags:
- platform
- ios
- mobile
- core
use_when:
- app iPhone native hoặc cross-platform chạy trên iOS
avoid_when:
- —
related:
- cmp.tab-bar
- plt.ipados
- mot.screen-push
- a11y.text-scaling
- ptn.permission-request
anti_patterns:
- anti.hamburger-hides-primary-nav
- anti.tiny-touch-target
- anti.permission-on-launch
sources:
- title: Apple Human Interface Guidelines
  url: https://developer.apple.com/design/human-interface-guidelines/
  type: guideline
- title: App Store Review Guidelines
  url: https://developer.apple.com/app-store/review/guidelines/
  type: guideline
maintainers:
- '@bynne2602'
version_covered: iOS 17–26 (bao gồm ngôn ngữ thiết kế Liquid Glass từ iOS 26 — kiểm bản HIG mới nhất)
navigation_model: Tab bar (3–5 khu vực) → mỗi tab một navigation stack (push/pop, vuốt mép trái để back); sheet cho tác vụ phụ; không dùng hamburger
  làm điều hướng chính.
system_components:
- TabView
- NavigationStack
- List
- Form
- sheet / presentationDetents
- alert / confirmationDialog
- Menu / contextMenu
- searchable
- Toggle
- DatePicker
- SF Symbols
metrics:
  vùng chạm: ≥ 44×44pt
  safe area: tránh notch/Dynamic Island và home indicator
  margin: ~16–20pt theo size class
  body text style: 17pt (Dynamic Type mặc định)
typography_system: San Francisco (SF Pro/Compact) qua text style (.largeTitle … .caption2), hỗ trợ Dynamic Type tới cỡ trợ năng
must_follow:
- điều hướng chính bằng tab bar, không hamburger
- giữ vuốt mép trái để back
- hỗ trợ Dynamic Type và Dark Mode
- dùng control hệ thống trước khi tự vẽ
- tôn trọng safe area
- nút phá hủy dùng role .destructive và cần xác nhận
review_rejection_risks:
- thiếu Sign in with Apple khi có đăng nhập mạng xã hội bên thứ ba
- chuỗi mô tả quyền (usage description) mơ hồ
- bán nội dung số không qua In-App Purchase
- app chỉ là webview bọc website
- yêu cầu đăng nhập mới dùng được tính năng không cần tài khoản
- thiếu cách xóa tài khoản trong app khi cho tạo tài khoản
checklist:
- Tab bar
- Dynamic Type
- Safe area
- Sign in with Apple nếu cần
---

# iOS (Human Interface Guidelines) · iOS theo HIG

## Tổng quan

Rõ ràng và nhường chỗ cho nội dung: tab bar + navigation stack, large title, font/Symbols SF, Dynamic Type, safe area.

Tóm tắt bằng lời của repo, không trích nguyên văn; đọc bản gốc ở mục nguồn.

## Khi nào dùng / không dùng

**Dùng khi**

- app iPhone native hoặc cross-platform chạy trên iOS

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Phiên bản:** iOS 17–26 (bao gồm ngôn ngữ thiết kế Liquid Glass từ iOS 26 — kiểm bản HIG mới nhất)

**Mô hình điều hướng:** Tab bar (3–5 khu vực) → mỗi tab một navigation stack (push/pop, vuốt mép trái để back); sheet cho tác vụ phụ; không dùng hamburger làm điều hướng chính.

**Component hệ thống:** TabView, NavigationStack, List, Form, sheet / presentationDetents, alert / confirmationDialog, Menu / contextMenu, searchable, Toggle, DatePicker, SF Symbols

**Số đo:**
- vùng chạm: ≥ 44×44pt
- safe area: tránh notch/Dynamic Island và home indicator
- margin: ~16–20pt theo size class
- body text style: 17pt (Dynamic Type mặc định)

**Typography:** San Francisco (SF Pro/Compact) qua text style (.largeTitle … .caption2), hỗ trợ Dynamic Type tới cỡ trợ năng

**Bắt buộc tuân theo:**
- điều hướng chính bằng tab bar, không hamburger
- giữ vuốt mép trái để back
- hỗ trợ Dynamic Type và Dark Mode
- dùng control hệ thống trước khi tự vẽ
- tôn trọng safe area
- nút phá hủy dùng role .destructive và cần xác nhận

**Rủi ro bị từ chối khi duyệt store:**
- thiếu Sign in with Apple khi có đăng nhập mạng xã hội bên thứ ba
- chuỗi mô tả quyền (usage description) mơ hồ
- bán nội dung số không qua In-App Purchase
- app chỉ là webview bọc website
- yêu cầu đăng nhập mới dùng được tính năng không cần tài khoản
- thiếu cách xóa tài khoản trong app khi cho tạo tài khoản

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Tab bar
- [ ] Dynamic Type
- [ ] Safe area
- [ ] Sign in with Apple nếu cần

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs plt.ios-hig --all`.
