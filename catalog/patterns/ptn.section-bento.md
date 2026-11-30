---
id: ptn.section-bento
kind: pattern
name: Bento Grid
name_vi: Lưới bento tính năng
aliases:
- bento
- features grid
summary: Bento Grid section.
summary_vi: Lưới ô kích thước khác nhau, mỗi ô một năng lực có minh hoạ thật.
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
- anti.nested-cards
references:
- ref-000052
- ref-000108
sources:
- title: One Page Love — Bento grid sections (97 mẫu)
  url: https://onepagelove.com/section/bento-grid
  type: article
  accessed: '2026-11-28'
- title: SheCodes — Website sections gallery (29 loại section)
  url: https://www.shecodes.io/books/sections-gallery
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: 3 card icon giống hệt nhau là dấu hiệu UI do AI tạo; không cho thấy sản phẩm.
solution: Ô to cho năng lực chính, ô nhỏ cho phụ; mỗi ô có ảnh UI thật/số liệu/vi tương tác.
steps:
- grid-template-areas 4–6 ô, 1–2 ô lớn
- 'mỗi ô: tiêu đề ngắn + 1 câu + visual thật'
- 'phone: 1 cột theo thứ tự quan trọng'
components:
- cmp.card
- cmp.image
- cmp.stat-tile
variants:
- features bento
- portfolio bento
- stats bento
- 'Ví dụ thật: One Page Love: 97 mẫu bento thật (Muesli, Fonting, Clips, Resurf, Pairio)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
---

# Bento Grid · Lưới bento tính năng

## Tổng quan

Lưới ô kích thước khác nhau, mỗi ô một năng lực có minh hoạ thật.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** 3 card icon giống hệt nhau là dấu hiệu UI do AI tạo; không cho thấy sản phẩm.

**Giải pháp:** Ô to cho năng lực chính, ô nhỏ cho phụ; mỗi ô có ảnh UI thật/số liệu/vi tương tác.

**Các bước:**
1. grid-template-areas 4–6 ô, 1–2 ô lớn
2. mỗi ô: tiêu đề ngắn + 1 câu + visual thật
3. phone: 1 cột theo thứ tự quan trọng

**Component:** `cmp.card`, `cmp.image`, `cmp.stat-tile`

**Biến thể:**
- features bento
- portfolio bento
- stats bento
- Ví dụ thật: One Page Love: 97 mẫu bento thật (Muesli, Fonting, Clips, Resurf, Pairio)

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

- `ref-000052` — Macfarlanes — bài phân tích chuyên môn đặt ngay trang chủ
- `ref-000108` — Muesli (One Page Love) — bộ sưu tập 97 bento grid thật để học tỉ lệ ô
