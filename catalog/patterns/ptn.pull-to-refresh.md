---
id: ptn.pull-to-refresh
kind: pattern
name: Pull to Refresh
name_vi: Kéo để làm mới
aliases:
- swipe to refresh
- kéo xuống tải lại
summary: Drag down at the top of a scrolling list to fetch new content.
summary_vi: Kéo xuống ở đầu danh sách cuộn để lấy nội dung mới.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- native-app
- pwa
platforms:
- ios
- android
- web
form_factors:
- phone
- tablet
input_modes:
- touch
themes:
- light
- dark
- high-contrast
tags:
- gesture
- mobile
- loading
use_when:
- feed, hộp thư, danh sách cập nhật theo thời gian
avoid_when:
- desktop/pointer → nút làm mới
- nội dung tự cập nhật realtime
related:
- cmp.list
- ptn.infinite-scroll
- int.swipe-actions
anti_patterns:
- anti.infinite-spinner
platform_overrides:
  ios:
    notes:
    - .refreshable {} trên List/ScrollView
  android:
    notes:
    - PullToRefreshBox (Material 3)
  web:
    notes:
    - 'PWA: tắt pull-to-refresh của trình duyệt bằng overscroll-behavior nếu tự cài'
a11y:
- có nút làm mới thay thế cho người không thực hiện được cử chỉ (2.5.1)
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
problem: Người dùng muốn chắc chắn đang xem dữ liệu mới nhất.
solution: Dùng control hệ thống; hiện thời điểm cập nhật cuối; vẫn có cách làm mới khác (nút, tự làm mới khi quay lại).
steps:
- Kéo quá ngưỡng
- Indicator quay
- Nội dung mới chèn trên cùng, giữ vị trí đọc
components:
- cmp.list
- cmp.progress
checklist:
- Có cách thay thế
- Giữ vị trí cuộn
---

# Pull to Refresh · Kéo để làm mới

## Tổng quan

Kéo xuống ở đầu danh sách cuộn để lấy nội dung mới.

## Khi nào dùng / không dùng

**Dùng khi**

- feed, hộp thư, danh sách cập nhật theo thời gian

**Không dùng khi**

- desktop/pointer → nút làm mới
- nội dung tự cập nhật realtime

## Giải phẫu & biến thể

**Vấn đề:** Người dùng muốn chắc chắn đang xem dữ liệu mới nhất.

**Giải pháp:** Dùng control hệ thống; hiện thời điểm cập nhật cuối; vẫn có cách làm mới khác (nút, tự làm mới khi quay lại).

**Các bước:**
1. Kéo quá ngưỡng
2. Indicator quay
3. Nội dung mới chèn trên cùng, giữ vị trí đọc

**Component:** `cmp.list`, `cmp.progress`

## Theo nền tảng

- **iOS / iPadOS**: .refreshable {} trên List/ScrollView
- **Android**: PullToRefreshBox (Material 3)
- **Web**: PWA: tắt pull-to-refresh của trình duyệt bằng overscroll-behavior nếu tự cài

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- có nút làm mới thay thế cho người không thực hiện được cử chỉ (2.5.1)

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Có cách thay thế
- [ ] Giữ vị trí cuộn

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.pull-to-refresh --all`.
