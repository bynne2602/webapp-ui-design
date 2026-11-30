---
id: ind.food-beverage
kind: industry
name: Restaurants & Food
name_vi: Nhà hàng / F&B
aliases:
- restaurant
- cafe
- bar
- bakery
- nhà hàng
- quán cà phê
- đồ ăn
summary: 'Order or book in one tap: sticky Order/Reserve, HTML menu, hours and address up front, real food photography.'
summary_vi: 'Đặt món hoặc đặt bàn trong một chạm: nút Đặt món/Đặt bàn dính, menu HTML, giờ và địa chỉ ngay đầu, ảnh món thật.'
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
industries:
- food-beverage
tags:
- industry
- food
- booking
- local
use_when:
- nhà hàng, cà phê, bar, tiệm bánh, chuỗi F&B
avoid_when:
- —
related:
- sty.warm-light
- cmp.sticky-cta-bar
- ptn.section-menu
anti_patterns:
- anti.autoplay-with-sound
- anti.popup-on-load
sources:
- title: Owner.com — Best restaurant websites
  url: https://www.owner.com/blog/best-restaurant-websites
  type: article
  accessed: '2026-11-28'
- title: TouchBistro — Best restaurant websites
  url: https://www.touchbistro.com/blog/best-restaurant-websites/
  type: article
  accessed: '2026-11-28'
- title: webapp-ui-design — nghiên cứu ngành 11/2026
  url: own:docs/research/industries.md
  type: own
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
user_expectations:
- xem menu + giá trên phone không cần tải PDF
- giờ mở cửa hôm nay, địa chỉ, SĐT bấm gọi
- đặt món/đặt bàn ≤ 3 chạm
- ảnh món thật
trust_signals:
- giải thưởng/báo chí (badge ngay màn đầu)
- đánh giá Google Maps
- ảnh không gian thật
- thông tin dị ứng
regulations:
- niêm yết giá gồm VAT/phí phục vụ (Saffy's công khai phí dịch vụ ở trang chủ)
- an toàn thực phẩm
data_density: spacious
color_semantics:
  ăn chay/cay/dị ứng: icon + chữ, không chỉ màu
must_have_patterns:
- ptn.section-menu
- ptn.section-booking-widget
- ptn.section-locations
- ptn.section-gallery
forbidden:
- menu chỉ có PDF
- nhạc/video tự phát có tiếng
- popup che nút đặt món trên phone
industry_constraints:
  cmp.sticky-cta-bar:
    notes:
    - 'phone: “Đặt món” + “Đặt bàn” luôn hiện (Monster Vegan, Metro Pizza)'
  layout:
    notes:
    - nhiều chi nhánh → trang riêng mỗi chi nhánh
    - 'fine-dining: đặt bàn là CTA chính, ảnh bàn/không gian làm hero (Quay, Talat Market)'
checklist:
- Menu HTML
- Giờ + địa chỉ trên màn đầu
- CTA đặt món/bàn dính
---

# Restaurants & Food · Nhà hàng / F&B

## Tổng quan

Đặt món hoặc đặt bàn trong một chạm: nút Đặt món/Đặt bàn dính, menu HTML, giờ và địa chỉ ngay đầu, ảnh món thật.

## Khi nào dùng / không dùng

**Dùng khi**

- nhà hàng, cà phê, bar, tiệm bánh, chuỗi F&B

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- xem menu + giá trên phone không cần tải PDF
- giờ mở cửa hôm nay, địa chỉ, SĐT bấm gọi
- đặt món/đặt bàn ≤ 3 chạm
- ảnh món thật

**Tín hiệu tin cậy:**
- giải thưởng/báo chí (badge ngay màn đầu)
- đánh giá Google Maps
- ảnh không gian thật
- thông tin dị ứng

**Quy định cần biết:**
- niêm yết giá gồm VAT/phí phục vụ (Saffy's công khai phí dịch vụ ở trang chủ)
- an toàn thực phẩm

**Mật độ dữ liệu:** spacious

**Ngữ nghĩa màu:** ăn chay/cay/dị ứng: icon + chữ, không chỉ màu

**Pattern bắt buộc:** `ptn.section-menu`, `ptn.section-booking-widget`, `ptn.section-locations`, `ptn.section-gallery`

**Cấm:**
- menu chỉ có PDF
- nhạc/video tự phát có tiếng
- popup che nút đặt món trên phone

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Menu HTML
- [ ] Giờ + địa chỉ trên màn đầu
- [ ] CTA đặt món/bàn dính

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.food-beverage --all`.
