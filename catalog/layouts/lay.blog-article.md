---
id: lay.blog-article
kind: layout
name: Blog Article
name_vi: Trang bài viết
aliases:
- article
- post
- long-form
- trang tin
summary: 'Readable long-form layout: 60–75ch measure, clear heading rhythm, table of contents and related posts.'
summary_vi: 'Bố cục đọc dài dễ chịu: 60–75 ký tự mỗi dòng, nhịp tiêu đề rõ, mục lục và bài liên quan.'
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
- content
- editorial
- layout
use_when:
- blog, tài liệu, tin tức
avoid_when:
- —
related:
- fnd.type-scale
- sty.editorial
- fnd.vietnamese-typography
anti_patterns:
- anti.low-contrast-text
references:
- ref-000003
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Butterick's Practical Typography — Line length
  url: https://practicaltypography.com/line-length.html
  type: article
  accessed: '2026-11-28'
  note: Dòng trung bình 45–90 ký tự kể cả khoảng trắng.
maintainers:
- '@bynne2602'
regions:
- header
- article
- toc
- related
- footer
grid:
  columns: 1fr min(72ch,100%) 1fr (toc ở cột phải trên desktop)
  areas:
  - header header header
  - . article toc
  - . related .
breakpoints:
  phone: toc thu gọn đầu bài
  desktop: toc sticky bên phải
content_priority:
- tiêu đề + tác giả + ngày
- nội dung
- mục lục
- bài liên quan
scroll_behavior: thanh tiến độ đọc mảnh (tùy chọn); toc highlight mục đang đọc
checklist:
- 65–75ch
- line-height 1.6+ cho tiếng Việt
- Ảnh có chú thích
---

# Blog Article · Trang bài viết

## Tổng quan

Bố cục đọc dài dễ chịu: 60–75 ký tự mỗi dòng, nhịp tiêu đề rõ, mục lục và bài liên quan.

## Khi nào dùng / không dùng

**Dùng khi**

- blog, tài liệu, tin tức

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vùng:** header · article · toc · related · footer

**Lưới:** columns: 1fr min(72ch,100%) 1fr (toc ở cột phải trên desktop)

**Breakpoint:** phone: toc thu gọn đầu bài; desktop: toc sticky bên phải

**Ưu tiên nội dung:** tiêu đề + tác giả + ngày > nội dung > mục lục > bài liên quan

**Cuộn:** thanh tiến độ đọc mảnh (tùy chọn); toc highlight mục đang đọc

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] 65–75ch
- [ ] line-height 1.6+ cho tiếng Việt
- [ ] Ảnh có chú thích

## Reference tiêu biểu

- `ref-000003` — Notebook — app shell docs (sidebar + mục lục)
