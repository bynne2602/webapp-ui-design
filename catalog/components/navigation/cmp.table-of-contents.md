---
id: cmp.table-of-contents
kind: component
name: Table of Contents
name_vi: Mục lục trong trang
aliases:
- toc
- on this page
- scrollspy
- mục lục
summary: In-page list of section links, often sticky on desktop with the current section highlighted.
summary_vi: Danh sách link tới các mục trong trang, thường dính bên cạnh trên desktop và đánh dấu mục đang đọc.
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
- any
input_modes:
- touch
- pointer
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- navigation
- content
- sticky
use_when:
- bài dài, tài liệu, trang chính sách, trang so sánh dài
avoid_when:
- trang < 3 mục
related:
- ptn.sticky-header
- lay.blog-article
anti_patterns:
- anti.scroll-jacking
tokens:
- color.text.muted
- color.action.primary
a11y:
- link nhảy có scroll-margin-top bằng header
- không chiếm thanh cuộn riêng (sidebar dài → không dính)
sources:
- title: 'Smashing Magazine — Designing Sticky Menus: UX Guidelines'
  url: https://www.smashingmagazine.com/2023/05/sticky-menus-ux-guidelines/
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- tiêu đề “Trong trang này”
- link h2 (h3 thụt vào)
- chỉ báo mục hiện tại
variants:
- sticky sidebar (desktop)
- inline đầu bài (phone)
- dropdown dính dưới header (phone)
states:
- default
- current
- focus-visible
behavior:
  role: nav[aria-label=Mục lục]; mục hiện tại aria-current=true
checklist:
- Dính chỉ khi ngắn hơn viewport
- Đánh dấu mục hiện tại
native_equivalent:
  html-css: nav > ol
  note: web/tài liệu; app desktop dùng sidebar
---

# Table of Contents · Mục lục trong trang

## Tổng quan

Danh sách link tới các mục trong trang, thường dính bên cạnh trên desktop và đánh dấu mục đang đọc.

## Khi nào dùng / không dùng

**Dùng khi**

- bài dài, tài liệu, trang chính sách, trang so sánh dài

**Không dùng khi**

- trang < 3 mục

## Giải phẫu & biến thể

**Giải phẫu:** tiêu đề “Trong trang này” · link h2 (h3 thụt vào) · chỉ báo mục hiện tại

**Biến thể:**
- sticky sidebar (desktop)
- inline đầu bài (phone)
- dropdown dính dưới header (phone)

**Hành vi:** role `nav[aria-label=Mục lục]; mục hiện tại aria-current=true`

## Theo nền tảng

**Tương đương native:** html-css: `nav > ol`; note: `web/tài liệu; app desktop dùng sidebar`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `default`
- `current`
- `focus-visible`

## Accessibility

- link nhảy có scroll-margin-top bằng header
- không chiếm thanh cuộn riêng (sidebar dài → không dính)

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Dính chỉ khi ngắn hơn viewport
- [ ] Đánh dấu mục hiện tại

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.table-of-contents --all`.
