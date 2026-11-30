---
id: cmp.announcement-bar
kind: component
name: Announcement Bar
name_vi: Dải thông báo đầu trang
aliases:
- promo bar
- top bar
- hello bar
- free shipping bar
- thanh khuyến mãi
summary: 'Thin full-width strip above the header for one timely message: shipping threshold, launch, closure notice.'
summary_vi: 'Dải mỏng full-width trên header cho một thông điệp kịp thời: ngưỡng miễn ship, ra mắt, thông báo nghỉ.'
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
- feedback
- marketing
- ecommerce
use_when:
- một thông điệp ngắn, có thời hạn
avoid_when:
- thông báo hệ thống quan trọng → cmp.banner
- nhiều thông điệp xoay vòng tự động
related:
- cmp.navbar
- cmp.banner
anti_patterns:
- anti.fake-urgency
- anti.auto-advancing-carousel
tokens:
- color.bg.inverse
- color.text.inverse
- font.size.sm
a11y:
- không tự xoay vòng; nếu có thì có nút dừng
- contrast 4.5:1
references:
- ref-000105
sources:
- title: Wisepops — Types of popups
  url: https://wisepops.com/blog/types-of-popups
  type: article
  accessed: '2026-11-28'
  note: số chuyển đổi do nhà cung cấp tự công bố
- title: GOV.UK Design System
  url: https://design-system.service.gov.uk/
  type: guideline
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- text ≤ 1 dòng
- link (tuỳ chọn)
- nút đóng
variants:
- static
- dismissible (nhớ 7–30 ngày)
- progress (còn 120.000 ₫ nữa được miễn ship)
- phase banner (BETA — GOV.UK)
states:
- visible
- dismissed
behavior:
  role: region aria-label=Thông báo
checklist:
- 1 thông điệp
- Không đếm ngược giả
implementations:
  kit: <div class="ui-announce" id="announce" role="region" aria-label="Thông báo"> <span>Còn 120.000 ₫ nữa để được miễn phí giao hàng</span><span class="ui-announce__meter" aria-hidden="true" style="--p:70%"><i></i></span> <button class="ui-announce__close" aria-label="Đóng thông báo" onclick="this.parentNode.hidden=true"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-close"></use></svg></button> </div>
native_equivalent:
  html-css: div[role=region]
  note: web; app dùng banner trong màn hình
---

# Announcement Bar · Dải thông báo đầu trang

## Tổng quan

Dải mỏng full-width trên header cho một thông điệp kịp thời: ngưỡng miễn ship, ra mắt, thông báo nghỉ.

## Khi nào dùng / không dùng

**Dùng khi**

- một thông điệp ngắn, có thời hạn

**Không dùng khi**

- thông báo hệ thống quan trọng → cmp.banner
- nhiều thông điệp xoay vòng tự động

## Giải phẫu & biến thể

**Giải phẫu:** text ≤ 1 dòng · link (tuỳ chọn) · nút đóng

**Biến thể:**
- static
- dismissible (nhớ 7–30 ngày)
- progress (còn 120.000 ₫ nữa được miễn ship)
- phase banner (BETA — GOV.UK)

**Hành vi:** role `region aria-label=Thông báo`

## Theo nền tảng

**Tương đương native:** html-css: `div[role=region]`; note: `web; app dùng banner trong màn hình`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `visible`
- `dismissed`

## Accessibility

- không tự xoay vòng; nếu có thì có nút dừng
- contrast 4.5:1

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<div class="ui-announce" id="announce" role="region" aria-label="Thông báo"> <span>Còn 120.000 ₫ nữa để được miễn phí giao hàng</span><span class="ui-announce__meter" aria-hidden="true" style="--p:70%"><i></i></span> <button class="ui-announce__close" aria-label="Đóng thông báo" onclick="this.parentNode.hidden=true"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-close"></use></svg></button> </div>
```

## Checklist

- [ ] 1 thông điệp
- [ ] Không đếm ngược giả

## Reference tiêu biểu

- `ref-000105` — GOV.UK Design System — question pages, check answers, task list, cookie banner, phase banner
