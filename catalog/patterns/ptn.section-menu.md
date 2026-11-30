---
id: ptn.section-menu
kind: pattern
name: Restaurant Menu
name_vi: Thực đơn
aliases:
- menu
- thực đơn
summary: Restaurant Menu section.
summary_vi: Thực đơn HTML có nhóm, giá, ghi chú dị ứng, lọc, đặt món.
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
- food
use_when:
- nhà hàng, cà phê, bar
avoid_when:
- —
related:
- lay.landing-page
- ind.food-beverage
anti_patterns:
- anti.ai-generic-look
references:
- ref-000034
- ref-000035
- ref-000045
sources:
- title: Owner.com — Best restaurant websites
  url: https://www.owner.com/blog/best-restaurant-websites
  type: article
  accessed: '2026-11-28'
- title: TouchBistro — Best restaurant websites
  url: https://www.touchbistro.com/blog/best-restaurant-websites/
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Menu PDF khó đọc trên phone, không SEO.
solution: Menu HTML theo nhóm, giá rõ, icon ăn chay/cay có chữ, nút đặt món.
steps:
- nav nhóm dính
- 'món: tên · mô tả ngắn · giá · nhãn'
- nút đặt món dính
components:
- cmp.tabs
- cmp.list
- cmp.chip
- cmp.sticky-cta-bar
variants:
- tabbed by meal
- single long list + sticky category nav
- visual menu with photos
- filter by diet
- 'Ví dụ thật: Rebel Cheese (lọc theo kết cấu/hương vị)'
- 'Ví dụ thật: Verjus (chuyển ngôn ngữ menu)'
- 'Ví dụ thật: Elizabeth''s (menu ngày thường/cuối tuần tách CTA)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
implementations:
  html-css:
    path: examples/golden/01-restaurant-warm/index.html
    lang: html
---

# Restaurant Menu · Thực đơn

## Tổng quan

Thực đơn HTML có nhóm, giá, ghi chú dị ứng, lọc, đặt món.

## Khi nào dùng / không dùng

**Dùng khi**

- nhà hàng, cà phê, bar

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Menu PDF khó đọc trên phone, không SEO.

**Giải pháp:** Menu HTML theo nhóm, giá rõ, icon ăn chay/cay có chữ, nút đặt món.

**Các bước:**
1. nav nhóm dính
2. món: tên · mô tả ngắn · giá · nhãn
3. nút đặt món dính

**Component:** `cmp.tabs`, `cmp.list`, `cmp.chip`, `cmp.sticky-cta-bar`

**Biến thể:**
- tabbed by meal
- single long list + sticky category nav
- visual menu with photos
- filter by diet
- Ví dụ thật: Rebel Cheese (lọc theo kết cấu/hương vị)
- Ví dụ thật: Verjus (chuyển ngôn ngữ menu)
- Ví dụ thật: Elizabeth's (menu ngày thường/cuối tuần tách CTA)

**Viết nội dung:**
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**html-css** — xem `examples/golden/01-restaurant-warm/index.html`

## Checklist

- [ ] Nội dung thật, không số liệu bịa
- [ ] Ổn ở 390px

## Reference tiêu biểu

- `ref-000034` — Ottavio's — 3 lối vào theo mô hình (Bakery/Deli/Café); trang riêng cho từng món để
- `ref-000035` — Rebel Cheese — lọc sản phẩm theo kết cấu và hương vị
- `ref-000045` — Elizabeth's — CTA menu ngày thường và cuối tuần tách riêng
