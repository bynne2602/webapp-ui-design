---
id: ptn.section-stats
kind: pattern
name: Stats Band
name_vi: Dải số liệu
aliases:
- metrics
- numbers
- số liệu
summary: Stats Band section.
summary_vi: Dải 3–4 con số có nguồn chứng minh quy mô/tác động.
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
references:
- ref-000058
sources:
- title: Donorbox — Best nonprofit websites
  url: https://donorbox.org/nonprofit-blog/great-nonprofit-websites
  type: article
  accessed: '2026-11-28'
- title: SheCodes — Website sections gallery (29 loại section)
  url: https://www.shecodes.io/books/sections-gallery
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Số tròn bịa (10x, 99%) làm mất tin cậy.
solution: Số thật, có đơn vị, mốc thời gian và nguồn.
steps:
- 3–4 số
- số tabular, đơn vị rõ
- chú thích nguồn/thời điểm
components:
- cmp.stat-tile
variants:
- plain numbers
- numbers + mini chart
- impact stats (nonprofit)
- 'Ví dụ thật: Dogs on Deployment (số tác động ở trang chủ)'
- 'Ví dụ thật: Underdog International (mục tiêu quyên góp)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Mỗi số có nguồn/thời điểm
- Không đếm số chạy khi reduced motion
implementations:
  html-css:
    path: examples/golden/04-nonprofit-playful/index.html
    lang: html
---

# Stats Band · Dải số liệu

## Tổng quan

Dải 3–4 con số có nguồn chứng minh quy mô/tác động.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Số tròn bịa (10x, 99%) làm mất tin cậy.

**Giải pháp:** Số thật, có đơn vị, mốc thời gian và nguồn.

**Các bước:**
1. 3–4 số
2. số tabular, đơn vị rõ
3. chú thích nguồn/thời điểm

**Component:** `cmp.stat-tile`

**Biến thể:**
- plain numbers
- numbers + mini chart
- impact stats (nonprofit)
- Ví dụ thật: Dogs on Deployment (số tác động ở trang chủ)
- Ví dụ thật: Underdog International (mục tiêu quyên góp)

**Viết nội dung:**
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**html-css** — xem `examples/golden/04-nonprofit-playful/index.html`

## Checklist

- [ ] Mỗi số có nguồn/thời điểm
- [ ] Không đếm số chạy khi reduced motion

## Reference tiêu biểu

- `ref-000058` — Dogs on Deployment — số liệu tác động ở trang chủ, CTA minh hoạ sáng màu
