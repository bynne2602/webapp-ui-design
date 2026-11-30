---
id: ind.real-estate
kind: industry
name: Real Estate
name_vi: Bất động sản
aliases:
- property
- listing
- nhà đất
- căn hộ
summary: 'Visual search: map + list, rich galleries, precise specs and price, fast contact.'
summary_vi: 'Tìm kiếm bằng hình: bản đồ + danh sách, gallery phong phú, thông số và giá chính xác, liên hệ nhanh.'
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
industries:
- real-estate
tags:
- industry
- real-estate
- search
use_when:
- sàn BĐS, dự án, cho thuê
avoid_when:
- —
related:
- lay.product-detail
- cmp.carousel
- cmp.image
anti_patterns:
- anti.hidden-costs
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
user_expectations:
- lọc theo khu vực, giá, diện tích, số phòng
- bản đồ + list đồng bộ
- ảnh/video/tour 360 thật
- pháp lý rõ (sổ hồng, tiến độ)
trust_signals:
- ảnh thật, ngày đăng, xác minh tin
- thông tin chủ đầu tư/môi giới
- pháp lý dự án
regulations:
- 'Luật Kinh doanh BĐS (VN): thông tin dự án phải công khai'
data_density: comfortable
color_semantics:
  giá: nổi bật, đơn vị tỷ/triệu rõ
must_have_patterns:
- ptn.search-filter
- ptn.empty-state
forbidden:
- ảnh minh họa phối cảnh không ghi chú là phối cảnh
- giá “từ …” không nêu điều kiện
checklist:
- Bản đồ + list
- Pháp lý hiển thị
---

# Real Estate · Bất động sản

## Tổng quan

Tìm kiếm bằng hình: bản đồ + danh sách, gallery phong phú, thông số và giá chính xác, liên hệ nhanh.

## Khi nào dùng / không dùng

**Dùng khi**

- sàn BĐS, dự án, cho thuê

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- lọc theo khu vực, giá, diện tích, số phòng
- bản đồ + list đồng bộ
- ảnh/video/tour 360 thật
- pháp lý rõ (sổ hồng, tiến độ)

**Tín hiệu tin cậy:**
- ảnh thật, ngày đăng, xác minh tin
- thông tin chủ đầu tư/môi giới
- pháp lý dự án

**Quy định cần biết:**
- Luật Kinh doanh BĐS (VN): thông tin dự án phải công khai

**Mật độ dữ liệu:** comfortable

**Ngữ nghĩa màu:** giá: nổi bật, đơn vị tỷ/triệu rõ

**Pattern bắt buộc:** `ptn.search-filter`, `ptn.empty-state`

**Cấm:**
- ảnh minh họa phối cảnh không ghi chú là phối cảnh
- giá “từ …” không nêu điều kiện

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Bản đồ + list
- [ ] Pháp lý hiển thị

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.real-estate --all`.
