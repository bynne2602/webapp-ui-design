---
id: ptn.section-story-timeline
kind: pattern
name: Story Timeline
name_vi: Câu chuyện / mốc thời gian
aliases:
- our story
- history
- câu chuyện
summary: Story Timeline section.
summary_vi: Câu chuyện thương hiệu theo mốc thời gian có ảnh tư liệu.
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
- title: TouchBistro — Best restaurant websites
  url: https://www.touchbistro.com/blog/best-restaurant-websites/
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Trang “Về chúng tôi” chung chung.
solution: Mốc cụ thể (năm, sự kiện, ảnh thật), người sáng lập nói bằng giọng thật.
steps:
- 4–8 mốc
- ảnh tư liệu
- trích lời người sáng lập
components:
- cmp.timeline
- cmp.image
variants:
- vertical timeline
- founder letter
- heritage section (ô tô, thời trang)
- 'Ví dụ thật: Two Locals Brewing (câu chuyện nhà sáng lập ở trang chủ)'
- 'Ví dụ thật: Porsche (mục di sản đua xe)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
---

# Story Timeline · Câu chuyện / mốc thời gian

## Tổng quan

Câu chuyện thương hiệu theo mốc thời gian có ảnh tư liệu.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Trang “Về chúng tôi” chung chung.

**Giải pháp:** Mốc cụ thể (năm, sự kiện, ảnh thật), người sáng lập nói bằng giọng thật.

**Các bước:**
1. 4–8 mốc
2. ảnh tư liệu
3. trích lời người sáng lập

**Component:** `cmp.timeline`, `cmp.image`

**Biến thể:**
- vertical timeline
- founder letter
- heritage section (ô tô, thời trang)
- Ví dụ thật: Two Locals Brewing (câu chuyện nhà sáng lập ở trang chủ)
- Ví dụ thật: Porsche (mục di sản đua xe)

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

Chưa có reference đã duyệt. Thử `uid refs ptn.section-story-timeline --all`.
