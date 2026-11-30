---
id: ptn.section-pricing-calculator
kind: pattern
name: Pricing Calculator
name_vi: Bảng tính giá
aliases:
- calculator
- báo giá
- tính giá
summary: Pricing Calculator section.
summary_vi: Bảng tính giá theo đầu vào (số người, khối lượng, khoản vay).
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
- SaaS, tài chính, logistics
avoid_when:
- —
related:
- lay.landing-page
anti_patterns:
- anti.ai-generic-look
references:
- ref-000075
sources:
- title: Blend — Best logistics website examples
  url: https://www.blendb2b.com/blog/best-logistics-and-transportation-website-examples
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Giá phụ thuộc nhiều biến, bảng giá tĩnh không đủ.
solution: Slider/ô nhập → giá cập nhật tức thì, giải thích công thức, CTA.
steps:
- 2–4 đầu vào
- kết quả lớn tabular
- giải thích phí
components:
- cmp.slider
- cmp.text-field
- cmp.stat-tile
variants:
- SaaS seats
- loan/insurance
- shipping quote
- 'Ví dụ thật: Uber Freight (báo giá tức thì)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
implementations:
  html-css:
    path: examples/golden/06-logistics-default/index.html
    lang: html
---

# Pricing Calculator · Bảng tính giá

## Tổng quan

Bảng tính giá theo đầu vào (số người, khối lượng, khoản vay).

## Khi nào dùng / không dùng

**Dùng khi**

- SaaS, tài chính, logistics

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Giá phụ thuộc nhiều biến, bảng giá tĩnh không đủ.

**Giải pháp:** Slider/ô nhập → giá cập nhật tức thì, giải thích công thức, CTA.

**Các bước:**
1. 2–4 đầu vào
2. kết quả lớn tabular
3. giải thích phí

**Component:** `cmp.slider`, `cmp.text-field`, `cmp.stat-tile`

**Biến thể:**
- SaaS seats
- loan/insurance
- shipping quote
- Ví dụ thật: Uber Freight (báo giá tức thì)

**Viết nội dung:**
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**html-css** — xem `examples/golden/06-logistics-default/index.html`

## Checklist

- [ ] Nội dung thật, không số liệu bịa
- [ ] Ổn ở 390px

## Reference tiêu biểu

- `ref-000075` — Uber Freight — báo giá tức thì, đơn giản như đặt xe
