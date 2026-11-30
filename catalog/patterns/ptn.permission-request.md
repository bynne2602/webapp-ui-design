---
id: ptn.permission-request
kind: pattern
name: Permission Request
name_vi: Xin quyền
aliases:
- runtime permission
- pre-permission
- xin quyền truy cập
summary: Ask for OS permissions in context, explain the benefit first, and degrade gracefully when denied.
summary_vi: Xin quyền hệ thống đúng ngữ cảnh, giải thích lợi ích trước, và vẫn dùng được khi bị từ chối.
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
- permission
- mobile
- privacy
use_when:
- camera, vị trí, thông báo, danh bạ, ảnh
avoid_when:
- xin ngay khi mở app
related:
- ptn.onboarding
- ptn.notifications
- plt.ios-hig
anti_patterns:
- anti.permission-on-launch
platform_overrides:
  ios:
    notes:
    - chuỗi mô tả mục đích (NSCameraUsageDescription…) bắt buộc, cụ thể; thiếu → bị từ chối duyệt
  android:
    notes:
    - shouldShowRequestPermissionRationale để quyết định hiện giải thích; quyền ảnh dùng Photo Picker thay vì READ_MEDIA
  web:
    notes:
    - chỉ gọi Notification.requestPermission() sau thao tác người dùng
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: web.dev — Web permissions best practices
  url: https://web.dev/articles/permissions-best-practices
  type: guideline
  accessed: '2026-11-28'
  note: Xin quyền sau tương tác và có lý do; không xin khi tải trang; có phương án thay thế.
maintainers:
- '@bynne2602'
problem: Hộp thoại hệ thống chỉ hỏi được ít lần; bị từ chối là khó xin lại.
solution: Chờ tới khi người dùng chạm tính năng cần quyền, hiện màn giải thích (pre-prompt) nêu lợi ích, rồi mới gọi hộp thoại hệ thống; bị từ chối thì đưa đường vào Cài đặt.
steps:
- Người dùng chạm tính năng
- 'Pre-prompt: lợi ích + “Tiếp tục”'
- Hộp thoại hệ thống
- Từ chối → giải thích + nút mở Cài đặt
components:
- cmp.dialog
- cmp.sheet
- cmp.button
- cmp.banner
metrics:
- tỉ lệ cấp quyền
checklist:
- Xin đúng ngữ cảnh
- Có màn giải thích
- Dùng được khi từ chối
---

# Permission Request · Xin quyền

## Tổng quan

Xin quyền hệ thống đúng ngữ cảnh, giải thích lợi ích trước, và vẫn dùng được khi bị từ chối.

## Khi nào dùng / không dùng

**Dùng khi**

- camera, vị trí, thông báo, danh bạ, ảnh

**Không dùng khi**

- xin ngay khi mở app

## Giải phẫu & biến thể

**Vấn đề:** Hộp thoại hệ thống chỉ hỏi được ít lần; bị từ chối là khó xin lại.

**Giải pháp:** Chờ tới khi người dùng chạm tính năng cần quyền, hiện màn giải thích (pre-prompt) nêu lợi ích, rồi mới gọi hộp thoại hệ thống; bị từ chối thì đưa đường vào Cài đặt.

**Các bước:**
1. Người dùng chạm tính năng
2. Pre-prompt: lợi ích + “Tiếp tục”
3. Hộp thoại hệ thống
4. Từ chối → giải thích + nút mở Cài đặt

**Component:** `cmp.dialog`, `cmp.sheet`, `cmp.button`, `cmp.banner`

**Đo hiệu quả:** tỉ lệ cấp quyền

## Theo nền tảng

- **iOS / iPadOS**: chuỗi mô tả mục đích (NSCameraUsageDescription…) bắt buộc, cụ thể; thiếu → bị từ chối duyệt
- **Android**: shouldShowRequestPermissionRationale để quyết định hiện giải thích; quyền ảnh dùng Photo Picker thay vì READ_MEDIA
- **Web**: chỉ gọi Notification.requestPermission() sau thao tác người dùng

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Xin đúng ngữ cảnh
- [ ] Có màn giải thích
- [ ] Dùng được khi từ chối

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.permission-request --all`.
