---
id: ptn.section-logo-cloud
kind: pattern
name: Logo Cloud
name_vi: Dải logo khách hàng
aliases:
- social proof logos
- logo khách hàng
- as seen on
summary: Logo Cloud section.
summary_vi: Dải logo khách hàng/đối tác/báo chí để tạo tin cậy ngay sau hero.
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
- ref-000040
- ref-000092
sources:
- title: SheCodes — Website sections gallery (29 loại section)
  url: https://www.shecodes.io/books/sections-gallery
  type: article
  accessed: '2026-11-28'
- title: TouchBistro — Best restaurant websites
  url: https://www.touchbistro.com/blog/best-restaurant-websites/
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Khách mới chưa tin; dải logo giả hoặc quá nhiều màu làm rối.
solution: Logo thật đã xin phép, đơn sắc, cùng chiều cao thị giác, kèm câu dẫn có số.
steps:
- 'Câu dẫn: “Hơn 2.000 đội ngũ dùng …”'
- 5–8 logo đơn sắc, cùng chiều cao ~24–32px
- link tới case study (tuỳ chọn)
components:
- cmp.image
variants:
- static row
- marquee chạy chậm (dừng khi hover/reduced motion)
- press strip “Được nhắc tới trên…”
- award badges
- 'Ví dụ thật: Harbinger (badge James Beard ngay màn đầu)'
- 'Ví dụ thật: Astra Security (badge G2/Capterra ở footer)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Có quyền dùng logo
- Đơn sắc
- Marquee có nút dừng/tắt khi reduced motion
---

# Logo Cloud · Dải logo khách hàng

## Tổng quan

Dải logo khách hàng/đối tác/báo chí để tạo tin cậy ngay sau hero.

## Khi nào dùng / không dùng

**Dùng khi**

- landing page, trang chủ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Khách mới chưa tin; dải logo giả hoặc quá nhiều màu làm rối.

**Giải pháp:** Logo thật đã xin phép, đơn sắc, cùng chiều cao thị giác, kèm câu dẫn có số.

**Các bước:**
1. Câu dẫn: “Hơn 2.000 đội ngũ dùng …”
2. 5–8 logo đơn sắc, cùng chiều cao ~24–32px
3. link tới case study (tuỳ chọn)

**Component:** `cmp.image`

**Biến thể:**
- static row
- marquee chạy chậm (dừng khi hover/reduced motion)
- press strip “Được nhắc tới trên…”
- award badges
- Ví dụ thật: Harbinger (badge James Beard ngay màn đầu)
- Ví dụ thật: Astra Security (badge G2/Capterra ở footer)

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

- [ ] Có quyền dùng logo
- [ ] Đơn sắc
- [ ] Marquee có nút dừng/tắt khi reduced motion

## Reference tiêu biểu

- `ref-000040` — Harbinger — badge giải thưởng James Beard trên màn đầu
- `ref-000092` — Astra Security — footer có badge đánh giá G2/Capterra
