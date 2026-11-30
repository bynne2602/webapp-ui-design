---
id: ptn.section-locations
kind: pattern
name: Locations
name_vi: Chi nhánh / bản đồ
aliases:
- store locator
- chi nhánh
summary: Locations section.
summary_vi: Danh sách chi nhánh với bản đồ, giờ mở cửa, chỉ đường, gọi.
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
- chuỗi F&B, phòng khám, gym, bán lẻ
avoid_when:
- —
related:
- lay.landing-page
anti_patterns:
- anti.ai-generic-look
references:
- ref-000042
sources:
- title: Owner.com — Best restaurant websites
  url: https://www.owner.com/blog/best-restaurant-websites
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Nhiều chi nhánh lẫn lộn trên trang chủ.
solution: Mỗi chi nhánh một trang; trang chủ chỉ có bộ chọn chi nhánh gần nhất.
steps:
- tìm theo vị trí
- giờ mở cửa hôm nay
- Gọi / Chỉ đường
components:
- cmp.list
- cmp.search-field
variants:
- list + map
- nearest location
- per-location page
- 'Ví dụ thật: The General Muir (mỗi chi nhánh một trang)'
- 'Ví dụ thật: Que Vida Tacos (chi nhánh không chen vào trang chủ)'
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

# Locations · Chi nhánh / bản đồ

## Tổng quan

Danh sách chi nhánh với bản đồ, giờ mở cửa, chỉ đường, gọi.

## Khi nào dùng / không dùng

**Dùng khi**

- chuỗi F&B, phòng khám, gym, bán lẻ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Nhiều chi nhánh lẫn lộn trên trang chủ.

**Giải pháp:** Mỗi chi nhánh một trang; trang chủ chỉ có bộ chọn chi nhánh gần nhất.

**Các bước:**
1. tìm theo vị trí
2. giờ mở cửa hôm nay
3. Gọi / Chỉ đường

**Component:** `cmp.list`, `cmp.search-field`

**Biến thể:**
- list + map
- nearest location
- per-location page
- Ví dụ thật: The General Muir (mỗi chi nhánh một trang)
- Ví dụ thật: Que Vida Tacos (chi nhánh không chen vào trang chủ)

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

- `ref-000042` — The General Muir — mỗi chi nhánh một trang riêng
