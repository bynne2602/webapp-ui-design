---
id: fnd.imagery
kind: foundation
name: Imagery
name_vi: Hình ảnh
aliases:
- photography
- images
- art direction
- ảnh
summary: Real, relevant photography with consistent treatment; performance and alt text are part of the design.
summary_vi: Ảnh thật, liên quan, xử lý nhất quán; hiệu năng và alt là một phần của thiết kế.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
themes:
- light
- dark
- high-contrast
tags:
- image
- visual
- performance
use_when:
- marketing, sản phẩm, con người
avoid_when:
- ảnh stock chung chung không liên quan
related:
- cmp.image
- fnd.illustration
- cmp.video-player
anti_patterns:
- anti.missing-alt-text
- anti.layout-shift-on-load
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: W3C WAI — Images Tutorial
  url: https://www.w3.org/WAI/tutorials/images/
  type: spec
  accessed: '2026-11-28'
  note: 'alt theo mục đích: trang trí để rỗng, chức năng mô tả hành động.'
maintainers:
- '@bynne2602'
scale:
  tỉ lệ: 16:9 hero, 4:3 card, 1:1 avatar/sản phẩm, 3:4 chân dung
  định dạng: AVIF/WebP + srcset
  lớp phủ chữ: 45–70% để chữ đọc được
rules:
- một kiểu xử lý màu cho cả site
- không dùng ảnh có logo/thương hiệu bên thứ ba khi không có quyền
- 'LCP image: fetchpriority=high, không lazy'
token_group: radius
checklist:
- Có quyền dùng ảnh
- Có alt
- Tối ưu dung lượng
---

# Imagery · Hình ảnh

## Tổng quan

Ảnh thật, liên quan, xử lý nhất quán; hiệu năng và alt là một phần của thiết kế.

## Khi nào dùng / không dùng

**Dùng khi**

- marketing, sản phẩm, con người

**Không dùng khi**

- ảnh stock chung chung không liên quan

## Giải phẫu & biến thể

- tỉ lệ: 16:9 hero, 4:3 card, 1:1 avatar/sản phẩm, 3:4 chân dung
- định dạng: AVIF/WebP + srcset
- lớp phủ chữ: 45–70% để chữ đọc được

**Luật:**
- một kiểu xử lý màu cho cả site
- không dùng ảnh có logo/thương hiệu bên thứ ba khi không có quyền
- LCP image: fetchpriority=high, không lazy

**Nhóm token:** `radius`

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Có quyền dùng ảnh
- [ ] Có alt
- [ ] Tối ưu dung lượng

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.imagery --all`.
