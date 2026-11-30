---
id: ind.travel
kind: industry
name: Travel & Hospitality
name_vi: Du lịch / nghỉ dưỡng
aliases:
- booking
- hotel
- resort
- tour
- khách sạn
summary: 'Inspire then book: immersive imagery, clear availability and total price, flexible dates, reassurance on cancellation.'
summary_vi: 'Gợi cảm hứng rồi đặt chỗ: ảnh nhập vai, tình trạng phòng và tổng giá rõ, ngày linh hoạt, yên tâm về hủy.'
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
- travel
tags:
- industry
- travel
- booking
use_when:
- khách sạn, resort, tour, vé
avoid_when:
- —
related:
- cmp.date-picker
- sty.warm-light
- sty.editorial
- lay.landing-page
anti_patterns:
- anti.hidden-costs
- anti.auto-advancing-carousel
sources:
- title: webapp-ui-design — industry recipes
  url: own:webflow-research/webapp-ui-design-skill/references/industry-recipes.md
  type: own
- title: Cvent — Best hotel website design
  url: https://www.cvent.com/en/blog/hospitality/best-hotel-website-design
  type: article
  accessed: '2026-11-28'
- title: SiteMinder — Hotel website design examples
  url: https://www.siteminder.com/r/marketing/hotel-website-design/hotel-website-design-examples/
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
user_expectations:
- chọn ngày dạng range, thấy giá theo ngày
- tổng giá gồm thuế/phí
- chính sách hủy rõ trước khi trả tiền
- ảnh phòng thật
- form đặt phòng ở hero, dính khi cuộn (Refinery Hotel NYC)
- giá trực tiếp nối hệ thống phòng
trust_signals:
- đánh giá theo tiêu chí
- chính sách hủy miễn phí nổi bật
- thanh toán an toàn
- liên hệ trực tiếp
regulations:
- quy định niêm yết giá dịch vụ lưu trú
data_density: spacious
color_semantics:
  nền: ngà/giấy + mực, serif
  còn/hết phòng: chữ + màu
must_have_patterns:
- ptn.checkout
- ptn.search-filter
- ptn.section-booking-widget
- ptn.section-gallery
forbidden:
- “Chỉ còn 1 phòng!” giả
- phí resort ẩn tới bước cuối
checklist:
- Tổng giá rõ
- Chính sách hủy trước thanh toán
---

# Travel & Hospitality · Du lịch / nghỉ dưỡng

## Tổng quan

Gợi cảm hứng rồi đặt chỗ: ảnh nhập vai, tình trạng phòng và tổng giá rõ, ngày linh hoạt, yên tâm về hủy.

## Khi nào dùng / không dùng

**Dùng khi**

- khách sạn, resort, tour, vé

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- chọn ngày dạng range, thấy giá theo ngày
- tổng giá gồm thuế/phí
- chính sách hủy rõ trước khi trả tiền
- ảnh phòng thật
- form đặt phòng ở hero, dính khi cuộn (Refinery Hotel NYC)
- giá trực tiếp nối hệ thống phòng

**Tín hiệu tin cậy:**
- đánh giá theo tiêu chí
- chính sách hủy miễn phí nổi bật
- thanh toán an toàn
- liên hệ trực tiếp

**Quy định cần biết:**
- quy định niêm yết giá dịch vụ lưu trú

**Mật độ dữ liệu:** spacious

**Ngữ nghĩa màu:** nền: ngà/giấy + mực, serif; còn/hết phòng: chữ + màu

**Pattern bắt buộc:** `ptn.checkout`, `ptn.search-filter`, `ptn.section-booking-widget`, `ptn.section-gallery`

**Cấm:**
- “Chỉ còn 1 phòng!” giả
- phí resort ẩn tới bước cuối

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Tổng giá rõ
- [ ] Chính sách hủy trước thanh toán

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.travel --all`.
