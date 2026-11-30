---
id: ptn.section-cta-band
kind: pattern
name: CTA Band
name_vi: Dải kêu gọi cuối
aliases:
- final cta
- call to action
summary: CTA Band section.
summary_vi: Khối kêu gọi hành động lặp lại cuối trang với lợi ích + rủi ro thấp.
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
sources:
- title: Webflow blog — website footer examples
  url: https://webflow.com/blog/website-footer-design-examples
  type: article
  accessed: '2026-11-28'
- title: SheCodes — Website sections gallery (29 loại section)
  url: https://www.shecodes.io/books/sections-gallery
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Đọc hết trang nhưng không có bước tiếp.
solution: 1 câu lợi ích, 1 nút, 1 dòng giảm rủi ro (không cần thẻ, huỷ bất kỳ lúc nào).
steps:
- 1 tiêu đề
- 1 CTA
- 1 dòng giảm rủi ro
components:
- cmp.button
variants:
- centered band
- split with form
- big-type CTA
- 'Ví dụ thật: Bevel (CTA tải app cuối trang)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Dark theme không thành khối trắng đột ngột
---

# CTA Band · Dải kêu gọi cuối

## Tổng quan

Khối kêu gọi hành động lặp lại cuối trang với lợi ích + rủi ro thấp.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Đọc hết trang nhưng không có bước tiếp.

**Giải pháp:** 1 câu lợi ích, 1 nút, 1 dòng giảm rủi ro (không cần thẻ, huỷ bất kỳ lúc nào).

**Các bước:**
1. 1 tiêu đề
2. 1 CTA
3. 1 dòng giảm rủi ro

**Component:** `cmp.button`

**Biến thể:**
- centered band
- split with form
- big-type CTA
- Ví dụ thật: Bevel (CTA tải app cuối trang)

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

- [ ] Dark theme không thành khối trắng đột ngột

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.section-cta-band --all`.
