---
id: ptn.section-newsletter
kind: pattern
name: Newsletter
name_vi: Đăng ký nhận tin
aliases:
- subscribe
- đăng ký nhận tin
summary: Newsletter section.
summary_vi: Khối đăng ký nhận tin inline (không popup) với lợi ích và tần suất.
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
- ref-000090
sources:
- title: TouchBistro — Best restaurant websites
  url: https://www.touchbistro.com/blog/best-restaurant-websites/
  type: article
  accessed: '2026-11-28'
- title: Marketer Milk — 30 hero section examples
  url: https://marketermilk.com/blog/hero-section-examples
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Form đăng ký không nói nhận gì.
solution: Nói nội dung + tần suất + mẫu số cũ.
steps:
- 1 ô email
- tần suất
- link xem số cũ
components:
- cmp.text-field
- cmp.button
variants:
- inline
- footer newsletter
- with sample issue
- 'Ví dụ thật: Kokomo (form newsletter trên màn đầu)'
- 'Ví dụ thật: Marketer Milk (form đăng ký ngay hero)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
---

# Newsletter · Đăng ký nhận tin

## Tổng quan

Khối đăng ký nhận tin inline (không popup) với lợi ích và tần suất.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Form đăng ký không nói nhận gì.

**Giải pháp:** Nói nội dung + tần suất + mẫu số cũ.

**Các bước:**
1. 1 ô email
2. tần suất
3. link xem số cũ

**Component:** `cmp.text-field`, `cmp.button`

**Biến thể:**
- inline
- footer newsletter
- with sample issue
- Ví dụ thật: Kokomo (form newsletter trên màn đầu)
- Ví dụ thật: Marketer Milk (form đăng ký ngay hero)

**Viết nội dung:**
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Nội dung thật, không số liệu bịa
- [ ] Ổn ở 390px

## Reference tiêu biểu

- `ref-000090` — TheGoodTrade — footer nhiều phần: newsletter, Instagram, mạng xã hội
