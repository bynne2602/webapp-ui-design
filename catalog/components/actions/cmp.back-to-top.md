---
id: cmp.back-to-top
kind: component
name: Back to Top
name_vi: Nút lên đầu trang
aliases:
- scroll to top
- lên đầu
summary: Small control that returns to the page top on long pages; appears after scrolling down.
summary_vi: Nút nhỏ đưa về đầu trang dài; hiện sau khi cuộn xuống.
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
- action
- navigation
use_when:
- trang > 4 màn hình, không có header dính
avoid_when:
- trang ngắn
- đã có header dính
related:
- cmp.footer
- cmp.fab
anti_patterns:
- anti.tiny-touch-target
tokens:
- shadow.2
- radius.pill
a11y:
- nhãn “Lên đầu trang”
- không che nút chat/CTA dính
sources:
- title: Webflow blog — 20 website footer examples
  url: https://webflow.com/blog/website-footer-design-examples
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- nút tròn/vuông icon ↑ + nhãn ẩn
variants:
- floating góc dưới phải
- inline trong footer (Human Interest)
states:
- hidden
- visible
- focus-visible
behavior:
  role: link href=#top
  keyboard:
  - focus chuyển về đầu trang (skip link/h1)
checklist:
- Hiện sau ~2 màn hình
- Không che nội dung
implementations:
  kit: <a class="ui-btn ui-btn--icon ui-btn--outline ui-top" href="#main" aria-label="Lên đầu trang"><svg class="ui-icon" aria-hidden="true"><use href="#i-arrow-up"></use></svg></a>
native_equivalent:
  html-css: a[href='#top']
  note: web; iOS chạm thanh trạng thái để lên đầu
---

# Back to Top · Nút lên đầu trang

## Tổng quan

Nút nhỏ đưa về đầu trang dài; hiện sau khi cuộn xuống.

## Khi nào dùng / không dùng

**Dùng khi**

- trang > 4 màn hình, không có header dính

**Không dùng khi**

- trang ngắn
- đã có header dính

## Giải phẫu & biến thể

**Giải phẫu:** nút tròn/vuông icon ↑ + nhãn ẩn

**Biến thể:**
- floating góc dưới phải
- inline trong footer (Human Interest)

**Hành vi:** role `link href=#top`. Bàn phím: focus chuyển về đầu trang (skip link/h1)

## Theo nền tảng

**Tương đương native:** html-css: `a[href='#top']`; note: `web; iOS chạm thanh trạng thái để lên đầu`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `hidden`
- `visible`
- `focus-visible`

## Accessibility

- nhãn “Lên đầu trang”
- không che nút chat/CTA dính

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<a class="ui-btn ui-btn--icon ui-btn--outline ui-top" href="#main" aria-label="Lên đầu trang"><svg class="ui-icon" aria-hidden="true"><use href="#i-arrow-up"></use></svg></a>
```

## Checklist

- [ ] Hiện sau ~2 màn hình
- [ ] Không che nội dung

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.back-to-top --all`.
