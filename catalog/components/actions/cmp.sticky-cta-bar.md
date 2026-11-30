---
id: cmp.sticky-cta-bar
kind: component
name: Sticky CTA Bar
name_vi: Thanh hành động dính đáy
aliases:
- sticky buy bar
- sticky order button
- floating cta
- thanh mua hàng dính
summary: Bottom bar on phones keeping the key conversion action reachable (Order, Book, Buy, Donate).
summary_vi: Thanh đáy trên phone giữ hành động chuyển đổi luôn trong tầm tay (Đặt món, Đặt phòng, Mua, Quyên góp).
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
- conversion
- mobile
- sticky
use_when:
- PDP, nhà hàng, khách sạn, quyên góp trên phone
- form dài có nút gửi ở xa
avoid_when:
- đã có tab bar dưới (chồng 2 thanh)
- form có bàn phím ảo đang mở
related:
- cmp.button
- lay.product-detail
- ptn.sticky-header
anti_patterns:
- anti.multiple-primary-cta
tokens:
- color.surface.raised
- shadow.3
- space.3
a11y:
- không che focus (padding-bottom cho body)
- tôn trọng safe-area-inset-bottom
references:
- ref-000032
- ref-000033
sources:
- title: Owner.com — Best restaurant websites (nút đặt món dính)
  url: https://www.owner.com/blog/best-restaurant-websites
  type: article
  accessed: '2026-11-28'
- title: webapp-ui-design — ghi chú nghiên cứu 11/2026
  url: own:docs/research/navigation-sticky-footer.md
  type: own
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- giá/tóm tắt (tuỳ chọn)
- CTA chính
- CTA phụ (tối đa 1)
variants:
- single CTA
- price + CTA (PDP, hotel)
- 'dual: Đặt món / Đặt bàn'
states:
- hidden
- visible
- loading
behavior:
  role: vùng chứa nút thường
content_rules:
- 'CTA nói kết quả: “Đặt bàn tối nay”, “Thêm vào giỏ · 349.000 ₫”'
checklist:
- Ẩn khi bàn phím mở
- Không chồng với tab bar/chat bubble
implementations:
  kit: <div class="ui-cta-bar" data-ui-cta-bar="#book-cta" data-state="visible"><span class="ui-cta-bar__price">Bếp Nhà Sen</span><a class="ui-btn ui-btn--primary" href="#book">Đặt bàn</a></div>
native_equivalent:
  android: Scaffold(bottomBar=…)
  ios: '.safeAreaInset(edge: .bottom)'
  html-css: 'div (position: sticky/fixed)'
---

# Sticky CTA Bar · Thanh hành động dính đáy

## Tổng quan

Thanh đáy trên phone giữ hành động chuyển đổi luôn trong tầm tay (Đặt món, Đặt phòng, Mua, Quyên góp).

## Khi nào dùng / không dùng

**Dùng khi**

- PDP, nhà hàng, khách sạn, quyên góp trên phone
- form dài có nút gửi ở xa

**Không dùng khi**

- đã có tab bar dưới (chồng 2 thanh)
- form có bàn phím ảo đang mở

## Giải phẫu & biến thể

**Giải phẫu:** giá/tóm tắt (tuỳ chọn) · CTA chính · CTA phụ (tối đa 1)

**Biến thể:**
- single CTA
- price + CTA (PDP, hotel)
- dual: Đặt món / Đặt bàn

**Nội dung:**
- CTA nói kết quả: “Đặt bàn tối nay”, “Thêm vào giỏ · 349.000 ₫”

**Hành vi:** role `vùng chứa nút thường`

## Theo nền tảng

**Tương đương native:** android: `Scaffold(bottomBar=…)`; ios: `.safeAreaInset(edge: .bottom)`; html-css: `div (position: sticky/fixed)`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `hidden` — ẩn khi CTA gốc còn trong viewport
- `visible`
- `loading`

## Accessibility

- không che focus (padding-bottom cho body)
- tôn trọng safe-area-inset-bottom

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<div class="ui-cta-bar" data-ui-cta-bar="#book-cta" data-state="visible"><span class="ui-cta-bar__price">Bếp Nhà Sen</span><a class="ui-btn ui-btn--primary" href="#book">Đặt bàn</a></div>
```

## Checklist

- [ ] Ẩn khi bàn phím mở
- [ ] Không chồng với tab bar/chat bubble

## Reference tiêu biểu

- `ref-000032` — Monster Vegan — theme mạnh nhưng nút Đặt món/Đặt bàn dính không bị che; giải thích đặt
- `ref-000033` — Metro Pizza — nút đặt món dính trên mobile; trang câu chuyện gia đình
