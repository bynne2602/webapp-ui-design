---
id: ptn.section-hero
kind: pattern
name: Hero
name_vi: Hero (màn đầu)
aliases:
- above the fold
- màn đầu
- banner chính
summary: Hero section.
summary_vi: 'Màn đầu trang: nói rõ bạn là ai, cho ai, làm được gì, và bước tiếp theo.'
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
- hero
- core
use_when:
- landing page, trang chủ
avoid_when:
- —
related:
- lay.landing-page
anti_patterns:
- anti.ai-generic-look
references:
- ref-000041
- ref-000050
- ref-000056
- ref-000064
- ref-000067
- ref-000069
sources:
- title: Marketer Milk — 30 hero section examples
  url: https://marketermilk.com/blog/hero-section-examples
  type: article
  accessed: '2026-11-28'
- title: Blend — Best logistics website examples
  url: https://www.blendb2b.com/blog/best-logistics-and-transportation-website-examples
  type: article
  accessed: '2026-11-28'
- title: Cvent — Best hotel website design
  url: https://www.cvent.com/en/blog/hospitality/best-hotel-website-design
  type: article
  accessed: '2026-11-28'
- title: Donorbox — Best nonprofit websites
  url: https://donorbox.org/nonprofit-blog/great-nonprofit-websites
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Hero chung chung (tiêu đề sáo rỗng + ảnh stock + 2 nút ngang nhau) không giúp khách hiểu gì.
solution: Chọn MỘT kỹ thuật hero theo ngành và đưa sản phẩm/dịch vụ thật lên màn đầu.
steps:
- H1 ≤ 10 từ nói kết quả
- 1 câu mô tả cụ thể
- CTA chính + (tuỳ chọn) 1 CTA phụ dạng link
- 'bằng chứng nhỏ ngay dưới: rating, số khách, logo'
- ảnh/sản phẩm thật
components:
- cmp.navbar
- cmp.button
- cmp.image
- cmp.search-field
variants:
- product screenshot (SaaS)
- interactive demo nhúng
- video full-bleed
- 'split: chữ trái + form phải'
- search-first (đặt phòng, tra vận đơn, tìm nhà)
- booking widget dính (khách sạn, nhà hàng)
- big-type editorial
- scroll-morph (tiêu đề biến thành ảnh thiết bị khi cuộn)
- news ticker trên tiêu đề
- 'Ví dụ thật: Arcade (demo tương tác ngay hero)'
- 'Ví dụ thật: Stripe Checkout (mẫu checkout + walkthrough)'
- 'Ví dụ thật: Umbrel (tiêu đề hoá ảnh thiết bị khi cuộn)'
- 'Ví dụ thật: Maersk (ô tra container ở trang chủ)'
- 'Ví dụ thật: Refinery Hotel NYC (form đặt phòng dính trên video)'
- 'Ví dụ thật: Charity: water (form quyên góp ở trang chủ)'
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

# Hero · Hero (màn đầu)

## Tổng quan

Màn đầu trang: nói rõ bạn là ai, cho ai, làm được gì, và bước tiếp theo.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Hero chung chung (tiêu đề sáo rỗng + ảnh stock + 2 nút ngang nhau) không giúp khách hiểu gì.

**Giải pháp:** Chọn MỘT kỹ thuật hero theo ngành và đưa sản phẩm/dịch vụ thật lên màn đầu.

**Các bước:**
1. H1 ≤ 10 từ nói kết quả
2. 1 câu mô tả cụ thể
3. CTA chính + (tuỳ chọn) 1 CTA phụ dạng link
4. bằng chứng nhỏ ngay dưới: rating, số khách, logo
5. ảnh/sản phẩm thật

**Component:** `cmp.navbar`, `cmp.button`, `cmp.image`, `cmp.search-field`

**Biến thể:**
- product screenshot (SaaS)
- interactive demo nhúng
- video full-bleed
- split: chữ trái + form phải
- search-first (đặt phòng, tra vận đơn, tìm nhà)
- booking widget dính (khách sạn, nhà hàng)
- big-type editorial
- scroll-morph (tiêu đề biến thành ảnh thiết bị khi cuộn)
- news ticker trên tiêu đề
- Ví dụ thật: Arcade (demo tương tác ngay hero)
- Ví dụ thật: Stripe Checkout (mẫu checkout + walkthrough)
- Ví dụ thật: Umbrel (tiêu đề hoá ảnh thiết bị khi cuộn)
- Ví dụ thật: Maersk (ô tra container ở trang chủ)
- Ví dụ thật: Refinery Hotel NYC (form đặt phòng dính trên video)
- Ví dụ thật: Charity: water (form quyên góp ở trang chủ)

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

- `ref-000041` — Pirate's Bone Burgers — hero rẽ 3 lối: menu đồ ăn, đồ uống, thông tin ăn tại chỗ; giờ mở cửa n
- `ref-000050` — Refinery Hotel NYC — video tắt tiếng sau form đặt phòng dính khi cuộn
- `ref-000056` — charity: water — form quyên góp ngay trang chủ, kèm video
- `ref-000064` — Barre3 — hai CTA lớp miễn phí ở đầu trang
- `ref-000067` — Equinox — video full-width cho thấy cơ sở và con người
- `ref-000069` — Maersk — tra container trực tiếp ở trang chủ; màu xanh dịu dẫn mắt tới ô tra cứ
