---
id: ptn.loading-state
kind: pattern
name: Loading State
name_vi: Trạng thái đang tải
aliases:
- loading
- spinner
- skeleton loading
- đang tải
summary: 'Pick the right loading feedback by duration and structure: nothing, skeleton, spinner, progress, background.'
summary_vi: 'Chọn kiểu phản hồi tải theo thời lượng và cấu trúc: không gì, skeleton, spinner, tiến trình, chạy nền.'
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
- state
- loading
- performance
- core
use_when:
- mọi thao tác chờ mạng/xử lý
avoid_when:
- —
related:
- cmp.skeleton
- cmp.progress
- ptn.error-state
- mot.skeleton-shimmer
anti_patterns:
- anti.infinite-spinner
- anti.layout-shift-on-load
a11y:
- aria-busy + thông báo xong qua aria-live
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Progress Indicators
  url: https://www.nngroup.com/articles/progress-indicators/
  type: research
  accessed: '2026-11-28'
  note: Spinner cho 2–10 giây, thanh % cho > 10 giây; tránh chỉ báo tĩnh.
maintainers:
- '@bynne2602'
problem: Màn hình đứng im hoặc spinner vô tận khiến người dùng bấm lại hoặc bỏ đi.
solution: '< 300ms: không hiện; 300ms–2s: skeleton (có bố cục) hoặc spinner trong nút; 2–10s: skeleton + thông điệp; > 10s: progress có % / chạy nền + thông báo khi xong. Dùng optimistic UI cho thao tác hay thành công.'
steps:
- Đo thời lượng điển hình
- Chọn kiểu phản hồi theo bảng
- Giữ layout ổn định
- Xử lý timeout → ptn.error-state
components:
- cmp.skeleton
- cmp.progress
- cmp.button
- cmp.toast
variants:
- optimistic update
- skeleton
- inline spinner
- progress + hủy
- background job + notification
copy_guidelines:
- 'thông điệp cụ thể: “Đang tạo báo cáo (khoảng 20 giây)…”'
metrics:
- tỉ lệ bấm lặp
- bỏ trang khi đang tải
checklist:
- Không hiện loader < 300ms
- Có timeout
- Không nhảy layout
implementations:
  html-css: '<div aria-live="polite" aria-busy="true"><span class="ui-spin" aria-hidden="true"></span> Đang tải… <span class="hint">Nếu quá 10 giây: hiện nút Thử lại và lý do</span></div>

    <!-- < 1s: không hiện gì; 1–10s: spinner/skeleton; > 10s: thanh tiến độ có % hoặc thời gian còn lại (NN/g) -->'
---

# Loading State · Trạng thái đang tải

## Tổng quan

Chọn kiểu phản hồi tải theo thời lượng và cấu trúc: không gì, skeleton, spinner, tiến trình, chạy nền.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi thao tác chờ mạng/xử lý

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Màn hình đứng im hoặc spinner vô tận khiến người dùng bấm lại hoặc bỏ đi.

**Giải pháp:** < 300ms: không hiện; 300ms–2s: skeleton (có bố cục) hoặc spinner trong nút; 2–10s: skeleton + thông điệp; > 10s: progress có % / chạy nền + thông báo khi xong. Dùng optimistic UI cho thao tác hay thành công.

**Các bước:**
1. Đo thời lượng điển hình
2. Chọn kiểu phản hồi theo bảng
3. Giữ layout ổn định
4. Xử lý timeout → ptn.error-state

**Component:** `cmp.skeleton`, `cmp.progress`, `cmp.button`, `cmp.toast`

**Biến thể:**
- optimistic update
- skeleton
- inline spinner
- progress + hủy
- background job + notification

**Viết nội dung:**
- thông điệp cụ thể: “Đang tạo báo cáo (khoảng 20 giây)…”

**Đo hiệu quả:** tỉ lệ bấm lặp; bỏ trang khi đang tải

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- aria-busy + thông báo xong qua aria-live

## Code mẫu

**html-css**

```html
<div aria-live="polite" aria-busy="true"><span class="ui-spin" aria-hidden="true"></span> Đang tải… <span class="hint">Nếu quá 10 giây: hiện nút Thử lại và lý do</span></div>
<!-- < 1s: không hiện gì; 1–10s: spinner/skeleton; > 10s: thanh tiến độ có % hoặc thời gian còn lại (NN/g) -->
```

## Checklist

- [ ] Không hiện loader < 300ms
- [ ] Có timeout
- [ ] Không nhảy layout

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.loading-state --all`.
