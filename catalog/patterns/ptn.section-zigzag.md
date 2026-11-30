---
id: ptn.section-zigzag
kind: pattern
name: Alternating Rows
name_vi: Hàng xen kẽ chữ-ảnh
aliases:
- zigzag
- alternating features
summary: Alternating Rows section.
summary_vi: Các hàng chữ/ảnh đổi bên luân phiên, mỗi hàng một lợi ích.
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
- ref-000055
- ref-000074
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
problem: Danh sách tính năng khô.
solution: Mỗi hàng 1 lợi ích + ảnh thật; đổi bên tạo nhịp đọc.
steps:
- 2–4 hàng
- ảnh cùng tỉ lệ
- 'phone: ảnh dưới chữ'
components:
- cmp.image
- cmp.button
variants:
- image left/right
- with metric callout
- 'Ví dụ thật: Flexport (ảnh dashboard thật thay ảnh container stock)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
---

# Alternating Rows · Hàng xen kẽ chữ-ảnh

## Tổng quan

Các hàng chữ/ảnh đổi bên luân phiên, mỗi hàng một lợi ích.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Danh sách tính năng khô.

**Giải pháp:** Mỗi hàng 1 lợi ích + ảnh thật; đổi bên tạo nhịp đọc.

**Các bước:**
1. 2–4 hàng
2. ảnh cùng tỉ lệ
3. phone: ảnh dưới chữ

**Component:** `cmp.image`, `cmp.button`

**Biến thể:**
- image left/right
- with metric callout
- Ví dụ thật: Flexport (ảnh dashboard thật thay ảnh container stock)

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

- `ref-000055` — Hogan Lovells — hình ảnh chuyển động kèm case study
- `ref-000074` — Flexport — ảnh dashboard thật thay ảnh container stock
