---
id: cmp.card
kind: component
name: Card
name_vi: Thẻ
aliases:
- tile
- panel
- thẻ nội dung
summary: Groups related content and actions about one subject into a scannable surface.
summary_vi: Gom nội dung và hành động về một đối tượng thành một bề mặt dễ lướt.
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
- container
- content
- core
use_when:
- lưới đối tượng ngang hàng (sản phẩm, dự án, bài viết)
- bento/dashboard tiles
avoid_when:
- danh sách dày cần so sánh cột → cmp.data-table / cmp.list
- bọc mọi thứ trong card (card lồng card)
related:
- fnd.elevation
- fnd.radius
- sty.bento
- cmp.skeleton
- cmp.list
anti_patterns:
- anti.nested-cards
- anti.multiple-primary-cta
tokens:
- card.bg
- card.border
- card.radius
- card.padding
- card.shadow
a11y:
- 'card bấm được: chỉ một tab stop chính'
- ảnh có alt hoặc alt rỗng nếu trang trí
references:
- ref-000011
- ref-000012
- ref-000048
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Cards
  url: https://m3.material.io/components/cards/overview
  type: guideline
  accessed: '2026-11-28'
  note: Trang component card của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- container
- media (tùy chọn)
- eyebrow/overline
- title
- meta
- body
- actions/footer
variants:
- elevated
- outlined
- filled
- interactive (cả thẻ là link)
- horizontal
states:
- default
- hover
- focus-visible
- pressed
- selected
- loading
- disabled
behavior:
  role: 'article hoặc li; nếu cả thẻ bấm được: một <a> phủ (stretched link) + các nút con nằm trên'
content_rules:
- tiêu đề ≤ 2 dòng, cắt bằng line-clamp
- một hành động chính
checklist:
- Không lồng card
- Một CTA
- Chiều cao đồng đều trong lưới
implementations:
  html-css: "<article class=\"card\">\n  <img src=\"du-an.webp\" alt=\"\" width=\"640\" height=\"360\">\n  <h3><a href=\"/du-an/42\" class=\"card__link\">Website phòng khám Hạnh Phúc</a></h3>\n  <p class=\"card__meta\">Cập nhật 2 giờ trước</p>\n</article>\n<style>.card{position:relative;background:var(--card-bg);border:1px solid var(--card-border);border-radius:var(--card-radius);padding:var(--card-padding);box-shadow:var(--card-shadow);transition:box-shadow var(--motion-duration-base)}\n.card:hover{box-shadow:var(--shadow-2)}.card__link::after{content:\"\";position:absolute;inset:0}.card:focus-within{outline:2px solid var(--color-focus-ring);outline-offset:2px}\n.card img{inline-size:100%;block-size:auto;border-radius:calc(var(--card-radius) - 4px)}.card__meta{color:var(--color-text-muted)}</style>"
native_equivalent:
  android: Card / ElevatedCard / OutlinedCard
  ios: (tự dựng) VStack + background + RoundedRectangle
  html-css: article
---

# Card · Thẻ

## Tổng quan

Gom nội dung và hành động về một đối tượng thành một bề mặt dễ lướt.

## Khi nào dùng / không dùng

**Dùng khi**

- lưới đối tượng ngang hàng (sản phẩm, dự án, bài viết)
- bento/dashboard tiles

**Không dùng khi**

- danh sách dày cần so sánh cột → cmp.data-table / cmp.list
- bọc mọi thứ trong card (card lồng card)

## Giải phẫu & biến thể

**Giải phẫu:** container · media (tùy chọn) · eyebrow/overline · title · meta · body · actions/footer

**Biến thể:**
- elevated
- outlined
- filled
- interactive (cả thẻ là link)
- horizontal

**Nội dung:**
- tiêu đề ≤ 2 dòng, cắt bằng line-clamp
- một hành động chính

**Hành vi:** role `article hoặc li; nếu cả thẻ bấm được: một <a> phủ (stretched link) + các nút con nằm trên`

## Theo nền tảng

**Tương đương native:** android: `Card / ElevatedCard / OutlinedCard`; ios: `(tự dựng) VStack + background + RoundedRectangle`; html-css: `article`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `default`
- `hover` — nâng 1 bậc bóng hoặc viền đậm, ≤ 200ms; không phóng ảnh > 1.05
- `focus-visible`
- `pressed`
- `selected`
- `loading` — dùng cmp.skeleton cùng kích thước
- `disabled`

## Accessibility

- card bấm được: chỉ một tab stop chính
- ảnh có alt hoặc alt rỗng nếu trang trí

## Code mẫu

**html-css**

```html
<article class="card">
  <img src="du-an.webp" alt="" width="640" height="360">
  <h3><a href="/du-an/42" class="card__link">Website phòng khám Hạnh Phúc</a></h3>
  <p class="card__meta">Cập nhật 2 giờ trước</p>
</article>
<style>.card{position:relative;background:var(--card-bg);border:1px solid var(--card-border);border-radius:var(--card-radius);padding:var(--card-padding);box-shadow:var(--card-shadow);transition:box-shadow var(--motion-duration-base)}
.card:hover{box-shadow:var(--shadow-2)}.card__link::after{content:"";position:absolute;inset:0}.card:focus-within{outline:2px solid var(--color-focus-ring);outline-offset:2px}
.card img{inline-size:100%;block-size:auto;border-radius:calc(var(--card-radius) - 4px)}.card__meta{color:var(--color-text-muted)}</style>
```

## Checklist

- [ ] Không lồng card
- [ ] Một CTA
- [ ] Chiều cao đồng đều trong lưới

## Reference tiêu biểu

- `ref-000011` — Card sản phẩm, gallery, carousel
- `ref-000012` — Section landing: lưới tính năng có icon
- `ref-000048` — Exclusive Collection — card khách sạn hover hiện mô tả và icon tiện ích
