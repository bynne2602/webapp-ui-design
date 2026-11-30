---
id: lay.portfolio
kind: layout
name: Portfolio
name_vi: Trang portfolio
aliases:
- showcase
- case studies
- agency site
- hồ sơ năng lực
summary: 'Work-first layout: big visuals in a masonry/asymmetric grid, case study pages with process and outcome.'
summary_vi: 'Bố cục đặt tác phẩm lên đầu: ảnh lớn trên lưới masonry/bất đối xứng, trang case study nêu quy trình và kết quả.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
platforms:
- web
form_factors:
- phone
- tablet
- desktop
themes:
- light
- dark
tags:
- marketing
- creative
- layout
use_when:
- agency, freelancer, studio, kiến trúc
avoid_when:
- —
related:
- sty.editorial
- sty.swiss
- cmp.image
- mot.scroll-reveal
anti_patterns:
- anti.scroll-jacking
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
regions:
- header
- intro
- work-grid
- case-study
- about
- contact
- footer
grid:
  columns: 12 cột, item chiếm 4/6/8 cột xen kẽ
  areas:
  - header
  - intro
  - work-grid
  - about
  - contact
  - footer
breakpoints:
  phone: 1 cột
  desktop: lưới bất đối xứng
content_priority:
- tác phẩm
- vai trò + kết quả
- liên hệ
sections:
- Intro 1 câu + tên
- Lưới dự án (ảnh, tên, ngành, năm)
- 'Case study: bối cảnh → vai trò → quy trình → kết quả có số'
- Khách hàng / giải thưởng
- Liên hệ
checklist:
- Ảnh tối ưu
- Case study có kết quả đo được
---

# Portfolio · Trang portfolio

## Tổng quan

Bố cục đặt tác phẩm lên đầu: ảnh lớn trên lưới masonry/bất đối xứng, trang case study nêu quy trình và kết quả.

## Khi nào dùng / không dùng

**Dùng khi**

- agency, freelancer, studio, kiến trúc

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vùng:** header · intro · work-grid · case-study · about · contact · footer

**Lưới:** columns: 12 cột, item chiếm 4/6/8 cột xen kẽ

**Breakpoint:** phone: 1 cột; desktop: lưới bất đối xứng

**Thứ tự section:**
1. Intro 1 câu + tên
2. Lưới dự án (ảnh, tên, ngành, năm)
3. Case study: bối cảnh → vai trò → quy trình → kết quả có số
4. Khách hàng / giải thưởng
5. Liên hệ

**Ưu tiên nội dung:** tác phẩm > vai trò + kết quả > liên hệ

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Ảnh tối ưu
- [ ] Case study có kết quả đo được

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs lay.portfolio --all`.
