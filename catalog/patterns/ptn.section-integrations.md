---
id: ptn.section-integrations
kind: pattern
name: Integrations Grid
name_vi: Lưới tích hợp
aliases:
- integrations
- tích hợp
summary: Integrations Grid section.
summary_vi: Lưới logo công cụ tích hợp được, lọc theo nhóm, link tới trang chi tiết.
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
- SaaS B2B
avoid_when:
- —
related:
- lay.landing-page
anti_patterns:
- anti.ai-generic-look
sources:
- title: SheCodes — Website sections gallery (29 loại section)
  url: https://www.shecodes.io/books/sections-gallery
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Khách B2B cần biết có hợp với hệ thống của họ.
solution: Lưới có tìm kiếm/lọc, mỗi ô tên + 1 dòng mô tả.
steps:
- tìm kiếm
- lọc theo nhóm
- link chi tiết
components:
- cmp.card
- cmp.search-field
- cmp.chip
variants:
- grid + filter
- orbit/hub diagram (tĩnh)
- 'Ví dụ thật: (SaaS B2B phổ biến)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
---

# Integrations Grid · Lưới tích hợp

## Tổng quan

Lưới logo công cụ tích hợp được, lọc theo nhóm, link tới trang chi tiết.

## Khi nào dùng / không dùng

**Dùng khi**

- SaaS B2B

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Khách B2B cần biết có hợp với hệ thống của họ.

**Giải pháp:** Lưới có tìm kiếm/lọc, mỗi ô tên + 1 dòng mô tả.

**Các bước:**
1. tìm kiếm
2. lọc theo nhóm
3. link chi tiết

**Component:** `cmp.card`, `cmp.search-field`, `cmp.chip`

**Biến thể:**
- grid + filter
- orbit/hub diagram (tĩnh)
- Ví dụ thật: (SaaS B2B phổ biến)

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

Chưa có reference đã duyệt. Thử `uid refs ptn.section-integrations --all`.
