---
id: ptn.section-faq
kind: pattern
name: FAQ
name_vi: Hỏi đáp
aliases:
- faq
- hỏi đáp
summary: FAQ section.
summary_vi: Câu hỏi thường gặp xử lý băn khoăn trước khi mua/đăng ký.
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
- ref-000068
sources:
- title: HubSpot — Fitness websites
  url: https://blog.hubspot.com/website/fitness-websites
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Băn khoăn chưa được trả lời làm khách rời đi.
solution: 5–10 câu thật từ CSKH, accordion, link liên hệ.
steps:
- 5–10 câu
- câu hỏi bằng lời khách
- link “Vẫn còn thắc mắc?”
components:
- cmp.accordion
variants:
- accordion 1 cột
- 2 cột
- grouped by topic
- 'Ví dụ thật: Community Rowing, The Spot (FAQ cho người mới)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
implementations:
  html-css:
    path: examples/golden/05-fitness-darktech/index.html
    lang: html
---

# FAQ · Hỏi đáp

## Tổng quan

Câu hỏi thường gặp xử lý băn khoăn trước khi mua/đăng ký.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Băn khoăn chưa được trả lời làm khách rời đi.

**Giải pháp:** 5–10 câu thật từ CSKH, accordion, link liên hệ.

**Các bước:**
1. 5–10 câu
2. câu hỏi bằng lời khách
3. link “Vẫn còn thắc mắc?”

**Component:** `cmp.accordion`

**Biến thể:**
- accordion 1 cột
- 2 cột
- grouped by topic
- Ví dụ thật: Community Rowing, The Spot (FAQ cho người mới)

**Viết nội dung:**
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**html-css** — xem `examples/golden/05-fitness-darktech/index.html`

## Checklist

- [ ] Nội dung thật, không số liệu bịa
- [ ] Ổn ở 390px

## Reference tiêu biểu

- `ref-000068` — Community Rowing — FAQ cho người mới
