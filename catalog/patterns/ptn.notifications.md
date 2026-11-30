---
id: ptn.notifications
kind: pattern
name: Notifications
name_vi: Thông báo
aliases:
- notification center
- inbox
- push notifications
- thông báo đẩy
summary: In-app notification center plus push, with grouping, read state and per-type controls.
summary_vi: Trung tâm thông báo trong app kèm push, có nhóm, trạng thái đã đọc và tùy chỉnh theo loại.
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
- any
input_modes:
- touch
- pointer
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- notification
- engagement
use_when:
- có sự kiện người dùng cần biết khi không mở app
avoid_when:
- push marketing không xin phép
related:
- ptn.permission-request
- ptn.settings
- cmp.toast
anti_patterns:
- anti.permission-on-launch
platform_overrides:
  ios:
    notes:
    - xin quyền push sau khi có ngữ cảnh; hỗ trợ provisional authorization
  android:
    notes:
    - 'Android 13+: xin POST_NOTIFICATIONS runtime; tạo notification channel theo loại'
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Apple HIG — Notifications
  url: https://developer.apple.com/design/human-interface-guidelines/notifications
  type: guideline
  accessed: '2026-11-28'
  note: Trang hướng dẫn thông báo của Apple (render bằng JS).
maintainers:
- '@bynne2602'
problem: Quá nhiều thông báo → người dùng tắt hết; quá ít → bỏ lỡ việc quan trọng.
solution: Phân loại (giao dịch, nhắc việc, xã hội, khuyến mãi), cho bật/tắt từng loại, gộp theo thời gian, đánh dấu đã đọc, deep link tới đúng nơi.
steps:
- Badge trên icon chuông/tab
- Danh sách nhóm theo ngày
- Bấm → deep link + đánh dấu đã đọc
- Cài đặt theo loại
components:
- cmp.badge
- cmp.list
- cmp.toast
- cmp.switch
- cmp.tabs
metrics:
- tỉ lệ tắt push
- CTR thông báo
checklist:
- Có cài đặt theo loại
- Deep link đúng
- Đánh dấu đã đọc tất cả
---

# Notifications · Thông báo

## Tổng quan

Trung tâm thông báo trong app kèm push, có nhóm, trạng thái đã đọc và tùy chỉnh theo loại.

## Khi nào dùng / không dùng

**Dùng khi**

- có sự kiện người dùng cần biết khi không mở app

**Không dùng khi**

- push marketing không xin phép

## Giải phẫu & biến thể

**Vấn đề:** Quá nhiều thông báo → người dùng tắt hết; quá ít → bỏ lỡ việc quan trọng.

**Giải pháp:** Phân loại (giao dịch, nhắc việc, xã hội, khuyến mãi), cho bật/tắt từng loại, gộp theo thời gian, đánh dấu đã đọc, deep link tới đúng nơi.

**Các bước:**
1. Badge trên icon chuông/tab
2. Danh sách nhóm theo ngày
3. Bấm → deep link + đánh dấu đã đọc
4. Cài đặt theo loại

**Component:** `cmp.badge`, `cmp.list`, `cmp.toast`, `cmp.switch`, `cmp.tabs`

**Đo hiệu quả:** tỉ lệ tắt push; CTR thông báo

## Theo nền tảng

- **iOS / iPadOS**: xin quyền push sau khi có ngữ cảnh; hỗ trợ provisional authorization
- **Android**: Android 13+: xin POST_NOTIFICATIONS runtime; tạo notification channel theo loại

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Có cài đặt theo loại
- [ ] Deep link đúng
- [ ] Đánh dấu đã đọc tất cả

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.notifications --all`.
