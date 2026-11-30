---
id: ptn.section-testimonials
kind: pattern
name: Testimonial Wall
name_vi: Tường đánh giá
aliases:
- reviews
- social proof
- đánh giá
summary: Testimonial Wall section.
summary_vi: Đánh giá thật có tên, vai trò, ảnh; dạng lưới masonry hoặc trích dẫn lớn.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
- web-app
- pwa
platforms:
- web
form_factors:
- phone
- tablet
- desktop
input_modes:
- touch
- pointer
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- section
- marketing
use_when:
- landing page, trang chủ
avoid_when:
- —
related:
- lay.landing-page
anti_patterns:
- anti.ai-generic-look
- anti.auto-advancing-carousel
sources:
- title: HubSpot — Fitness websites
  url: https://blog.hubspot.com/website/fitness-websites
  type: article
  accessed: '2026-11-28'
- title: SheCodes — Website sections gallery (29 loại section)
  url: https://www.shecodes.io/books/sections-gallery
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Testimonial giả/avatar ngẫu nhiên là dấu hiệu AI.
solution: Trích dẫn cụ thể (có kết quả), tên + chức danh + công ty, link nguồn (G2, Google Maps).
steps:
- 6–12 trích dẫn ngắn
- nguồn đánh giá
- nút xem thêm
components:
- cmp.card
- cmp.avatar
variants:
- masonry wall
- single big quote
- video testimonials
- rating summary + reviews
- 'Ví dụ thật: Invictus Boston (carousel đánh giá 5 sao)'
- 'Ví dụ thật: Astra Security (badge nền tảng đánh giá)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
implementations:
  html-css:
    path: examples/golden/02-hotel-luxe/index.html
    lang: html
---

# Testimonial Wall · Tường đánh giá

## Tổng quan

Đánh giá thật có tên, vai trò, ảnh; dạng lưới masonry hoặc trích dẫn lớn.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Testimonial giả/avatar ngẫu nhiên là dấu hiệu AI.

**Giải pháp:** Trích dẫn cụ thể (có kết quả), tên + chức danh + công ty, link nguồn (G2, Google Maps).

**Các bước:**
1. 6–12 trích dẫn ngắn
2. nguồn đánh giá
3. nút xem thêm

**Component:** `cmp.card`, `cmp.avatar`

**Biến thể:**
- masonry wall
- single big quote
- video testimonials
- rating summary + reviews
- Ví dụ thật: Invictus Boston (carousel đánh giá 5 sao)
- Ví dụ thật: Astra Security (badge nền tảng đánh giá)

**Viết nội dung:**
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**html-css** — xem `examples/golden/02-hotel-luxe/index.html`

## Checklist

- [ ] Nội dung thật, không số liệu bịa
- [ ] Ổn ở 390px

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.section-testimonials --all`.
