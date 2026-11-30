---
id: ptn.section-booking-widget
kind: pattern
name: Booking Widget
name_vi: Khối đặt chỗ
aliases:
- booking
- reservation
- đặt chỗ
- đặt lịch
summary: Booking Widget section.
summary_vi: Khối chọn ngày/giờ/số người đặt phòng, bàn, lớp học, lịch khám.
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
- booking
use_when:
- khách sạn, nhà hàng, phòng khám, fitness, spa
avoid_when:
- —
related:
- lay.landing-page
- ind.fitness
- ind.travel
- ind.food-beverage
anti_patterns:
- anti.ai-generic-look
references:
- ref-000036
- ref-000046
- ref-000049
- ref-000050
- ref-000062
- ref-000063
sources:
- title: Cvent — Best hotel website design
  url: https://www.cvent.com/en/blog/hospitality/best-hotel-website-design
  type: article
  accessed: '2026-11-28'
- title: HubSpot — Fitness websites
  url: https://blog.hubspot.com/website/fitness-websites
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Đặt chỗ bị giấu sau nhiều trang.
solution: Đặt khối đặt chỗ ngay hero và dính khi cuộn; giá/còn chỗ trực tiếp.
steps:
- ngày → khách/giờ → kiểm tra còn chỗ
- giá thật
- xác nhận tức thì
components:
- cmp.date-picker
- cmp.select
- cmp.button
variants:
- hero inline
- sticky bar
- class schedule filter
- interactive map (studio)
- 'Ví dụ thật: Refinery Hotel NYC (form đặt phòng dính)'
- 'Ví dụ thật: Boombox Boxing (lịch lọc theo ngày/HLV/phòng)'
- 'Ví dụ thật: SoulCycle (bản đồ chỗ ngồi để đặt)'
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

# Booking Widget · Khối đặt chỗ

## Tổng quan

Khối chọn ngày/giờ/số người đặt phòng, bàn, lớp học, lịch khám.

## Khi nào dùng / không dùng

**Dùng khi**

- khách sạn, nhà hàng, phòng khám, fitness, spa

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Đặt chỗ bị giấu sau nhiều trang.

**Giải pháp:** Đặt khối đặt chỗ ngay hero và dính khi cuộn; giá/còn chỗ trực tiếp.

**Các bước:**
1. ngày → khách/giờ → kiểm tra còn chỗ
2. giá thật
3. xác nhận tức thì

**Component:** `cmp.date-picker`, `cmp.select`, `cmp.button`

**Biến thể:**
- hero inline
- sticky bar
- class schedule filter
- interactive map (studio)
- Ví dụ thật: Refinery Hotel NYC (form đặt phòng dính)
- Ví dụ thật: Boombox Boxing (lịch lọc theo ngày/HLV/phòng)
- Ví dụ thật: SoulCycle (bản đồ chỗ ngồi để đặt)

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

- `ref-000036` — Talat Market — đặt bàn (qua Resy) là CTA chính thay vì đặt món
- `ref-000046` — Kimpton (IHG) — tìm khách sạn theo trải nghiệm thay vì theo địa danh; nút kiểm tra phò
- `ref-000049` — Hotel d'Angleterre — ảnh full-width, form đặt phòng chính giữa, lưới ảnh khách
- `ref-000050` — Refinery Hotel NYC — video tắt tiếng sau form đặt phòng dính khi cuộn
- `ref-000062` — Boombox Boxing — lịch lớp lọc theo ngày, HLV, phòng, loại
- `ref-000063` — SoulCycle — bản đồ studio/chỗ ngồi tương tác để đặt lớp
