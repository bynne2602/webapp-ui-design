---
id: ptn.section-comparison
kind: pattern
name: Comparison Table
name_vi: Bảng so sánh
aliases:
- compare
- so sánh
summary: Comparison Table section.
summary_vi: Bảng so sánh gói/phiên bản/đối thủ theo tiêu chí.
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
- ref-000077
sources:
- title: ColorWhistle — Automotive brand websites
  url: https://colorwhistle.com/automotive-brand-websites/
  type: article
  accessed: '2026-11-28'
- title: SheCodes — Website sections gallery (29 loại section)
  url: https://www.shecodes.io/books/sections-gallery
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Khách khó chọn giữa các gói/mẫu.
solution: Bảng có cột dính, nhóm tiêu chí, ✓/— có chữ, highlight gói đề xuất.
steps:
- header cột dính khi cuộn
- nhóm tiêu chí gập được
- 'phone: chọn 2 cột để so'
components:
- cmp.data-table
- cmp.badge
variants:
- plans comparison
- vs competitor
- model comparison (ô tô)
- 'Ví dụ thật: Honda (điều hướng so sánh mẫu xe song song)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
implementations:
  html-css:
    path: examples/golden/03-law-editorial/index.html
    lang: html
---

# Comparison Table · Bảng so sánh

## Tổng quan

Bảng so sánh gói/phiên bản/đối thủ theo tiêu chí.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Khách khó chọn giữa các gói/mẫu.

**Giải pháp:** Bảng có cột dính, nhóm tiêu chí, ✓/— có chữ, highlight gói đề xuất.

**Các bước:**
1. header cột dính khi cuộn
2. nhóm tiêu chí gập được
3. phone: chọn 2 cột để so

**Component:** `cmp.data-table`, `cmp.badge`

**Biến thể:**
- plans comparison
- vs competitor
- model comparison (ô tô)
- Ví dụ thật: Honda (điều hướng so sánh mẫu xe song song)

**Viết nội dung:**
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**html-css** — xem `examples/golden/03-law-editorial/index.html`

## Checklist

- [ ] Nội dung thật, không số liệu bịa
- [ ] Ổn ở 390px

## Reference tiêu biểu

- `ref-000077` — Honda Global — điều hướng so sánh mẫu song song
