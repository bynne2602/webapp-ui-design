---
id: cmp.carousel
kind: component
name: Carousel
name_vi: Băng chuyền
aliases:
- slider
- slideshow
- gallery slider
- swiper
summary: Horizontally scrolling set of items; use sparingly and always with manual control.
summary_vi: Dãy mục cuộn ngang; dùng tiết chế và luôn cho người dùng tự điều khiển.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
- web-app
- pwa
- native-app
- desktop-app
platforms:
- any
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
- media
- content
use_when:
- ảnh sản phẩm (thumbnail + ảnh lớn)
- danh mục ngang trên mobile (peek mục sau)
avoid_when:
- thông điệp quan trọng ở hero (người dùng hiếm khi xem slide 2+)
related:
- cmp.image
- int.swipe-actions
- mot.scroll-reveal
anti_patterns:
- anti.auto-advancing-carousel
- anti.scroll-jacking
tokens:
- space.4
- motion.easing.standard
a11y:
- không tự chuyển; nếu có thì có nút dừng và dừng khi hover/focus
- mỗi slide có nhãn “2 / 5”
references:
- ref-000011
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WAI-ARIA APG — Carousel Pattern
  url: https://www.w3.org/WAI/ARIA/apg/patterns/carousel/
  type: spec
  accessed: '2026-11-28'
  note: Tự xoay phải có nút dừng/tiếp và dừng khi focus/hover.
maintainers:
- '@bynne2602'
anatomy:
- viewport (scroll-snap)
- slide
- nút trước/sau
- indicator / số trang
- nút dừng (khi tự chạy)
variants:
- scroll-snap tự do
- paged
- thumbnail strip
- marquee (logo)
states:
- default
- hover
- focus-visible
- dragging
behavior:
  role: region aria-roledescription=carousel
  keyboard:
  - nút trước/sau tab được
  - ←/→ khi focus
checklist:
- Không tự chạy
- Peek mục kế trên mobile
- Dùng scroll-snap native
native_equivalent:
  android: HorizontalMultiBrowseCarousel / HorizontalPager
  ios: TabView + .tabViewStyle(.page) hoặc ScrollView + .scrollTargetBehavior(.paging)
  html-css: section[aria-roledescription=carousel]
---

# Carousel · Băng chuyền

## Tổng quan

Dãy mục cuộn ngang; dùng tiết chế và luôn cho người dùng tự điều khiển.

## Khi nào dùng / không dùng

**Dùng khi**

- ảnh sản phẩm (thumbnail + ảnh lớn)
- danh mục ngang trên mobile (peek mục sau)

**Không dùng khi**

- thông điệp quan trọng ở hero (người dùng hiếm khi xem slide 2+)

## Giải phẫu & biến thể

**Giải phẫu:** viewport (scroll-snap) · slide · nút trước/sau · indicator / số trang · nút dừng (khi tự chạy)

**Biến thể:**
- scroll-snap tự do
- paged
- thumbnail strip
- marquee (logo)

**Hành vi:** role `region aria-roledescription=carousel`. Bàn phím: nút trước/sau tab được; ←/→ khi focus

## Theo nền tảng

**Tương đương native:** android: `HorizontalMultiBrowseCarousel / HorizontalPager`; ios: `TabView + .tabViewStyle(.page) hoặc ScrollView + .scrollTargetBehavior(.paging)`; html-css: `section[aria-roledescription=carousel]`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `dragging`

## Accessibility

- không tự chuyển; nếu có thì có nút dừng và dừng khi hover/focus
- mỗi slide có nhãn “2 / 5”

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Không tự chạy
- [ ] Peek mục kế trên mobile
- [ ] Dùng scroll-snap native

## Reference tiêu biểu

- `ref-000011` — Card sản phẩm, gallery, carousel
