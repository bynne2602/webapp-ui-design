---
id: ptn.section-feature-tabs
kind: pattern
name: Feature Tabs
name_vi: Tính năng dạng tab
aliases:
- tabbed features
summary: Feature Tabs section.
summary_vi: Tab/accordion đổi ảnh minh hoạ lớn theo từng tính năng.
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
- anti.auto-advancing-carousel
sources:
- title: SheCodes — Website sections gallery (29 loại section)
  url: https://www.shecodes.io/books/sections-gallery
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Quá nhiều tính năng làm trang dài.
solution: Gom 3–6 tính năng vào tab; ảnh lớn đổi theo tab; phone thành accordion.
steps:
- 3–6 tab, nhãn động từ
- ảnh/visual chiếm ≥ 50% chiều ngang
- không tự chuyển tab
components:
- cmp.tabs
- cmp.accordion
- cmp.image
variants:
- tabs ngang
- list dọc bên trái + ảnh phải
- accordion (phone)
- 'Ví dụ thật: Stripe (đa sản phẩm theo tab)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
---

# Feature Tabs · Tính năng dạng tab

## Tổng quan

Tab/accordion đổi ảnh minh hoạ lớn theo từng tính năng.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Quá nhiều tính năng làm trang dài.

**Giải pháp:** Gom 3–6 tính năng vào tab; ảnh lớn đổi theo tab; phone thành accordion.

**Các bước:**
1. 3–6 tab, nhãn động từ
2. ảnh/visual chiếm ≥ 50% chiều ngang
3. không tự chuyển tab

**Component:** `cmp.tabs`, `cmp.accordion`, `cmp.image`

**Biến thể:**
- tabs ngang
- list dọc bên trái + ảnh phải
- accordion (phone)
- Ví dụ thật: Stripe (đa sản phẩm theo tab)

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

Chưa có reference đã duyệt. Thử `uid refs ptn.section-feature-tabs --all`.
