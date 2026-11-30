---
id: ptn.section-gallery
kind: pattern
name: Gallery
name_vi: Thư viện ảnh
aliases:
- gallery
- thư viện ảnh
summary: Gallery section.
summary_vi: Lưới ảnh thật (món ăn, phòng, dự án) mở lightbox.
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
- lay.gallery-grid
- cmp.lightbox
anti_patterns:
- anti.ai-generic-look
references:
- ref-000049
sources:
- title: TouchBistro — Best restaurant websites
  url: https://www.touchbistro.com/blog/best-restaurant-websites/
  type: article
  accessed: '2026-11-28'
- title: Cvent — Best hotel website design
  url: https://www.cvent.com/en/blog/hospitality/best-hotel-website-design
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Ảnh stock hoặc carousel tự chạy.
solution: Lưới ảnh thật có tỉ lệ thống nhất, mở cmp.lightbox.
steps:
- 6–12 ảnh
- tỉ lệ đồng nhất
- lazy load
components:
- cmp.image
- cmp.lightbox
variants:
- masonry
- uniform grid
- instagram feed (cập nhật thật)
- 'Ví dụ thật: House of Small Wonder (trang gallery riêng)'
- 'Ví dụ thật: Hotel d''Angleterre (lưới ảnh khách)'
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

# Gallery · Thư viện ảnh

## Tổng quan

Lưới ảnh thật (món ăn, phòng, dự án) mở lightbox.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Ảnh stock hoặc carousel tự chạy.

**Giải pháp:** Lưới ảnh thật có tỉ lệ thống nhất, mở cmp.lightbox.

**Các bước:**
1. 6–12 ảnh
2. tỉ lệ đồng nhất
3. lazy load

**Component:** `cmp.image`, `cmp.lightbox`

**Biến thể:**
- masonry
- uniform grid
- instagram feed (cập nhật thật)
- Ví dụ thật: House of Small Wonder (trang gallery riêng)
- Ví dụ thật: Hotel d'Angleterre (lưới ảnh khách)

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

- `ref-000049` — Hotel d'Angleterre — ảnh full-width, form đặt phòng chính giữa, lưới ảnh khách
