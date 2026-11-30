---
id: ptn.section-tracking
kind: pattern
name: Tracking Lookup
name_vi: Tra cứu vận đơn
aliases:
- track
- tra cứu
summary: Tracking Lookup section.
summary_vi: Ô tra mã vận đơn/đơn hàng/hồ sơ ngay trang chủ.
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
- logistics
use_when:
- logistics, giao hàng, dịch vụ công, bảo hành
avoid_when:
- —
related:
- lay.landing-page
- ind.logistics
anti_patterns:
- anti.ai-generic-look
references:
- ref-000069
- ref-000073
sources:
- title: Blend — Best logistics website examples
  url: https://www.blendb2b.com/blog/best-logistics-and-transportation-website-examples
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Việc phổ biến nhất (tra đơn) bị giấu trong menu.
solution: Ô tra cứu lớn ở hero, nhận nhiều mã, kết quả có timeline.
steps:
- 1 ô + nút “Tra cứu”
- ví dụ định dạng mã
- 'kết quả: trạng thái + mốc'
components:
- cmp.search-field
- cmp.timeline
variants:
- hero lookup
- multi-ID
- result timeline
- 'Ví dụ thật: Maersk (tra container ngay trang chủ)'
- 'Ví dụ thật: ArcBest (3 nút: tra cứu, báo giá, sales)'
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

# Tracking Lookup · Tra cứu vận đơn

## Tổng quan

Ô tra mã vận đơn/đơn hàng/hồ sơ ngay trang chủ.

## Khi nào dùng / không dùng

**Dùng khi**

- logistics, giao hàng, dịch vụ công, bảo hành

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Việc phổ biến nhất (tra đơn) bị giấu trong menu.

**Giải pháp:** Ô tra cứu lớn ở hero, nhận nhiều mã, kết quả có timeline.

**Các bước:**
1. 1 ô + nút “Tra cứu”
2. ví dụ định dạng mã
3. kết quả: trạng thái + mốc

**Component:** `cmp.search-field`, `cmp.timeline`

**Biến thể:**
- hero lookup
- multi-ID
- result timeline
- Ví dụ thật: Maersk (tra container ngay trang chủ)
- Ví dụ thật: ArcBest (3 nút: tra cứu, báo giá, sales)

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

- `ref-000069` — Maersk — tra container trực tiếp ở trang chủ; màu xanh dịu dẫn mắt tới ô tra cứ
- `ref-000073` — ArcBest — 3 nút ngang hàng (tra cứu, báo giá, sales) + thanh công cụ dính trái
