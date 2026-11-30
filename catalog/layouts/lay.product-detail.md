---
id: lay.product-detail
kind: layout
name: Product Detail Page
name_vi: Trang chi tiết sản phẩm
aliases:
- pdp
- product page
- trang sản phẩm
summary: Gallery + buy box (price, variants, CTA) above the fold, then details, reviews and related items.
summary_vi: Gallery + khối mua (giá, biến thể, CTA) ở màn đầu, sau đó chi tiết, đánh giá, sản phẩm liên quan.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
- native-app
- pwa
platforms:
- any
form_factors:
- phone
- tablet
- desktop
industries:
- ecommerce
- real-estate
- travel
themes:
- light
- dark
tags:
- ecommerce
- layout
- conversion
use_when:
- bán sản phẩm, phòng, căn hộ
avoid_when:
- —
related:
- cmp.carousel
- cmp.image
- ptn.checkout
- ind.ecommerce
- cmp.breadcrumb
anti_patterns:
- anti.hidden-costs
- anti.auto-advancing-carousel
form_factor_overrides:
  phone:
    notes:
    - CTA “Thêm vào giỏ” dính đáy, hiện giá
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
regions:
- header
- breadcrumb
- gallery
- buy-box
- details
- reviews
- related
- footer
grid:
  columns: desktop 7 + 5 cột (gallery | buy box sticky)
  areas:
  - breadcrumb breadcrumb
  - gallery buy-box
  - details buy-box
  - reviews reviews
  - related related
breakpoints:
  phone: gallery carousel → buy box → thanh mua dính đáy
  desktop: buy box sticky bên phải
content_priority:
- ảnh
- giá + biến thể
- CTA thêm vào giỏ
- giao hàng/đổi trả
- đánh giá
scroll_behavior: buy box sticky (desktop); thanh CTA dính đáy (phone)
checklist:
- Giá + phí ship rõ
- Chọn biến thể trước khi thêm
- Ảnh zoom được
---

# Product Detail Page · Trang chi tiết sản phẩm

## Tổng quan

Gallery + khối mua (giá, biến thể, CTA) ở màn đầu, sau đó chi tiết, đánh giá, sản phẩm liên quan.

## Khi nào dùng / không dùng

**Dùng khi**

- bán sản phẩm, phòng, căn hộ

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vùng:** header · breadcrumb · gallery · buy-box · details · reviews · related · footer

**Lưới:** columns: desktop 7 + 5 cột (gallery | buy box sticky)

**Breakpoint:** phone: gallery carousel → buy box → thanh mua dính đáy; desktop: buy box sticky bên phải

**Ưu tiên nội dung:** ảnh > giá + biến thể > CTA thêm vào giỏ > giao hàng/đổi trả > đánh giá

**Cuộn:** buy box sticky (desktop); thanh CTA dính đáy (phone)

## Theo nền tảng

- **phone**: CTA “Thêm vào giỏ” dính đáy, hiện giá

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Giá + phí ship rõ
- [ ] Chọn biến thể trước khi thêm
- [ ] Ảnh zoom được

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs lay.product-detail --all`.
