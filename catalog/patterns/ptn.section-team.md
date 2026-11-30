---
id: ptn.section-team
kind: pattern
name: Team
name_vi: Đội ngũ
aliases:
- team
- about us
- đội ngũ
summary: Team section.
summary_vi: Ảnh thật đội ngũ/chuyên gia kèm vai trò và chuyên môn.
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
- ind.legal
anti_patterns:
- anti.ai-generic-look
sources:
- title: Clio — Best law firm websites
  url: https://www.clio.com/en-gb/blog/best-law-firm-websites/
  type: article
  accessed: '2026-11-28'
- title: HubSpot — Fitness websites
  url: https://blog.hubspot.com/website/fitness-websites
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Dịch vụ chuyên môn (luật, y tế) cần tin vào con người.
solution: Ảnh thật cùng phong cách, chức danh, chuyên môn, link hồ sơ.
steps:
- ảnh cùng tỉ lệ/ánh sáng
- chức danh + chuyên môn
- CTA đặt lịch với người này
components:
- cmp.card
- cmp.avatar
variants:
- grid
- founder story
- doctor/lawyer profiles with booking
- 'Ví dụ thật: Azorra (ảnh đội ngũ ở trang chủ)'
- 'Ví dụ thật: Harlem Cycle (huấn luyện viên nổi bật)'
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

# Team · Đội ngũ

## Tổng quan

Ảnh thật đội ngũ/chuyên gia kèm vai trò và chuyên môn.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Dịch vụ chuyên môn (luật, y tế) cần tin vào con người.

**Giải pháp:** Ảnh thật cùng phong cách, chức danh, chuyên môn, link hồ sơ.

**Các bước:**
1. ảnh cùng tỉ lệ/ánh sáng
2. chức danh + chuyên môn
3. CTA đặt lịch với người này

**Component:** `cmp.card`, `cmp.avatar`

**Biến thể:**
- grid
- founder story
- doctor/lawyer profiles with booking
- Ví dụ thật: Azorra (ảnh đội ngũ ở trang chủ)
- Ví dụ thật: Harlem Cycle (huấn luyện viên nổi bật)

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

Chưa có reference đã duyệt. Thử `uid refs ptn.section-team --all`.
