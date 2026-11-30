---
id: ptn.section-how-it-works
kind: pattern
name: How It Works
name_vi: Cách hoạt động
aliases:
- process
- steps
- quy trình
summary: How It Works section.
summary_vi: 3–4 bước có số thứ tự giải thích quy trình dùng dịch vụ.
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
- ref-000075
sources:
- title: SheCodes — Website sections gallery (29 loại section)
  url: https://www.shecodes.io/books/sections-gallery
  type: article
  accessed: '2026-11-28'
- title: Blend — Best logistics website examples
  url: https://www.blendb2b.com/blog/best-logistics-and-transportation-website-examples
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Khách không hình dung quy trình (đặt lịch, vận chuyển, vay).
solution: Bước đánh số, động từ, thời gian mỗi bước.
steps:
- 3–4 bước
- 'mỗi bước: số · động từ · 1 câu · thời gian'
- CTA sau bước cuối
components:
- cmp.timeline
- cmp.stepper
variants:
- horizontal steps
- vertical timeline
- with screenshots
- 'Ví dụ thật: Uber Freight (báo giá → khớp tải đơn giản như đặt xe)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
---

# How It Works · Cách hoạt động

## Tổng quan

3–4 bước có số thứ tự giải thích quy trình dùng dịch vụ.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Khách không hình dung quy trình (đặt lịch, vận chuyển, vay).

**Giải pháp:** Bước đánh số, động từ, thời gian mỗi bước.

**Các bước:**
1. 3–4 bước
2. mỗi bước: số · động từ · 1 câu · thời gian
3. CTA sau bước cuối

**Component:** `cmp.timeline`, `cmp.stepper`

**Biến thể:**
- horizontal steps
- vertical timeline
- with screenshots
- Ví dụ thật: Uber Freight (báo giá → khớp tải đơn giản như đặt xe)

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

- `ref-000075` — Uber Freight — báo giá tức thì, đơn giản như đặt xe
