---
id: cmp.footer
kind: component
name: Website Footer
name_vi: Chân trang
aliases:
- site footer
- doormat
- fat footer
- chân trang website
summary: 'Bottom-of-page navigation: utility links, secondary destinations, contact, legal; consistent on every page.'
summary_vi: 'Điều hướng cuối trang: link tiện ích, điểm đến phụ, liên hệ, pháp lý; nhất quán trên mọi trang.'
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
- marketing
- legal
use_when:
- mọi website
avoid_when:
- trang cuộn vô hạn → mini footer ở cột bên (LinkedIn)
related:
- cmp.navbar
- ptn.section-newsletter
- ptn.section-cta-band
- cmp.back-to-top
anti_patterns:
- anti.low-contrast-text
- anti.tiny-touch-target
tokens:
- color.bg.subtle
- color.text.muted
- font.size.sm
form_factor_overrides:
  phone:
    notes:
    - cột xếp 1–2 cột; KHÔNG gập accordion mặc định (NN/g chê Reserved.com) trừ khi > 6 nhóm
    - SĐT là link tel:, địa chỉ mở bản đồ
a11y:
- chữ ≥ 14px, contrast 4.5:1 (footer hay bị làm quá nhạt)
- link ≥ 24px chiều cao
references:
- ref-000089
- ref-000090
- ref-000091
- ref-000092
- ref-000093
sources:
- title: NN/g — Footers 101
  url: https://www.nngroup.com/articles/footers/
  type: research
  accessed: '2026-11-28'
- title: Webflow blog — 20 website footer examples
  url: https://webflow.com/blog/website-footer-design-examples
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- CTA/newsletter (tuỳ chọn)
- cột link nhóm (tiêu đề đậm + link thường)
- 'liên hệ: địa chỉ, SĐT, email, giờ mở cửa'
- mạng xã hội
- 'dải pháp lý: ©, điều khoản, quyền riêng tư, cookie, đăng ký kinh doanh'
variants:
- name: utility (tối giản)
  use: '1 dòng: © + điều khoản + quyền riêng tư — app, sản phẩm nhỏ'
- name: doormat 4–5 cột
  use: SaaS, doanh nghiệp (VSCO, UnitedHealth)
- name: sitemap
  use: site ≤ ~25 trang; lớn hơn thì link trang sitemap riêng
- name: local business
  use: giờ mở cửa + bản đồ + SĐT bấm gọi — nhà hàng, phòng khám
- name: big-type brand
  use: tên thương hiệu cỡ khổng lồ chiếm nửa footer — agency, studio (Brass Hands, Mammoth Murals)
- name: newsletter + social
  use: bán lẻ, media (TheGoodTrade)
- name: trust footer
  use: 'badge đánh giá/chứng nhận (Astra Security: G2, Capterra), giấy phép ngân hàng, logo Bộ Công Thương'
states:
- default
- focus-visible
behavior:
  role: contentinfo
  keyboard:
  - thứ tự Tab theo cột
content_rules:
- tiêu đề nhóm cụ thể (“Hỗ trợ”, “Công ty”), tránh “Tài nguyên”, “Thông tin”
- ≤ 2 cấp
- 'VN: tên doanh nghiệp, MST/ĐKKD, địa chỉ; TMĐT có logo “Đã thông báo Bộ Công Thương”'
checklist:
- Có liên hệ + điều khoản + quyền riêng tư
- Nhãn nhóm rõ
- Không gập mặc định trên phone
implementations:
  kit: <footer class="ui-footer"> <div class="ui-container"> <div class="ui-footer__grid"> <div><a class="ui-nav__logo" href="#">Gỗ Mộc</a><p class="lede" style="margin-top:var(--space-3)">Nội thất gỗ thật, làm tại Bình Dương. Giao lắp miễn phí nội thành TP.HCM.</p> <form class="inline" onsubmit="event.preventDefault();UIKit.toast('Đã đăng ký nhận tin')"><label class="ui-sr-only" for="nl">Email</label><span class="field"><input id="nl" type="email" required="" placeholder="ban@email.com" autocomplete="email"></span><button class="ui-btn ui-btn--primary">Nhận tin</button></form> <p class="lede" style="margin-top:var(--space-2);font-size:var(--font-size-sm)">Một email mỗi tháng về mẫu mới. Huỷ bất cứ lúc nào.</p></div> <div><h3>Mua sắm</h3><ul><li><a href="#">Phòng khách</a></li><li><a href="#">Phòng ngủ</a></li><li><a href="#">Bếp &amp; ăn</a></li><li><a href="#">Ưu đãi</a></li></ul></div> <div><h3>Hỗ trợ</h3><ul><li><a href="#">Giao hàng &amp; lắp đặt</a></li><li><a href="#">Đổi trả 30 ngày</a></li><li><a
    href="#">Bảo hành</a></li><li><a href="tel:19001234">1900 1234</a></li></ul></div> <div><h3>Công ty</h3><ul><li><a href="#">Câu chuyện</a></li><li><a href="#">Tuyển dụng</a></li><li><a href="#">Phòng mẫu</a></li></ul></div> <div><h3>Phòng mẫu Q.3</h3><dl class="ui-hours"><dt>T2–T6</dt><dd>9:00–21:00</dd><dt class="is-today">Hôm nay</dt><dd class="is-today">9:00–21:00</dd><dt>CN</dt><dd>10:00–18:00</dd></dl></div> </div> <p class="ui-footer__brand" aria-hidden="true">Gỗ Mộc</p> <div class="ui-footer__legal"><span>© 2026 Công ty TNHH Gỗ Mộc (tên giả định cho ví dụ) · MST 0300000000</span> <span><a href="#">Điều khoản</a> · <a href="#">Quyền riêng tư</a> · <a href="#" data-ui-cookie-settings="">Cài đặt cookie</a></span></div> </div> </footer>
native_equivalent:
  html-css: footer
  note: chỉ web
---

# Website Footer · Chân trang

## Tổng quan

Điều hướng cuối trang: link tiện ích, điểm đến phụ, liên hệ, pháp lý; nhất quán trên mọi trang.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi website

**Không dùng khi**

- trang cuộn vô hạn → mini footer ở cột bên (LinkedIn)

## Giải phẫu & biến thể

**Giải phẫu:** CTA/newsletter (tuỳ chọn) · cột link nhóm (tiêu đề đậm + link thường) · liên hệ: địa chỉ, SĐT, email, giờ mở cửa · mạng xã hội · dải pháp lý: ©, điều khoản, quyền riêng tư, cookie, đăng ký kinh doanh

**Biến thể:**
- `utility (tối giản)` — 1 dòng: © + điều khoản + quyền riêng tư — app, sản phẩm nhỏ
- `doormat 4–5 cột` — SaaS, doanh nghiệp (VSCO, UnitedHealth)
- `sitemap` — site ≤ ~25 trang; lớn hơn thì link trang sitemap riêng
- `local business` — giờ mở cửa + bản đồ + SĐT bấm gọi — nhà hàng, phòng khám
- `big-type brand` — tên thương hiệu cỡ khổng lồ chiếm nửa footer — agency, studio (Brass Hands, Mammoth Murals)
- `newsletter + social` — bán lẻ, media (TheGoodTrade)
- `trust footer` — badge đánh giá/chứng nhận (Astra Security: G2, Capterra), giấy phép ngân hàng, logo Bộ Công Thương

**Nội dung:**
- tiêu đề nhóm cụ thể (“Hỗ trợ”, “Công ty”), tránh “Tài nguyên”, “Thông tin”
- ≤ 2 cấp
- VN: tên doanh nghiệp, MST/ĐKKD, địa chỉ; TMĐT có logo “Đã thông báo Bộ Công Thương”

**Hành vi:** role `contentinfo`. Bàn phím: thứ tự Tab theo cột

## Theo nền tảng

**Tương đương native:** html-css: `footer`; note: `chỉ web`

- **phone**: cột xếp 1–2 cột; KHÔNG gập accordion mặc định (NN/g chê Reserved.com) trừ khi > 6 nhóm; SĐT là link tel:, địa chỉ mở bản đồ

## Trạng thái

- `default`
- `focus-visible`

## Accessibility

- chữ ≥ 14px, contrast 4.5:1 (footer hay bị làm quá nhạt)
- link ≥ 24px chiều cao

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<footer class="ui-footer"> <div class="ui-container"> <div class="ui-footer__grid"> <div><a class="ui-nav__logo" href="#">Gỗ Mộc</a><p class="lede" style="margin-top:var(--space-3)">Nội thất gỗ thật, làm tại Bình Dương. Giao lắp miễn phí nội thành TP.HCM.</p> <form class="inline" onsubmit="event.preventDefault();UIKit.toast('Đã đăng ký nhận tin')"><label class="ui-sr-only" for="nl">Email</label><span class="field"><input id="nl" type="email" required="" placeholder="ban@email.com" autocomplete="email"></span><button class="ui-btn ui-btn--primary">Nhận tin</button></form> <p class="lede" style="margin-top:var(--space-2);font-size:var(--font-size-sm)">Một email mỗi tháng về mẫu mới. Huỷ bất cứ lúc nào.</p></div> <div><h3>Mua sắm</h3><ul><li><a href="#">Phòng khách</a></li><li><a href="#">Phòng ngủ</a></li><li><a href="#">Bếp &amp; ăn</a></li><li><a href="#">Ưu đãi</a></li></ul></div> <div><h3>Hỗ trợ</h3><ul><li><a href="#">Giao hàng &amp; lắp đặt</a></li><li><a href="#">Đổi trả 30 ngày</a></li><li><a href="#">Bảo hành</a></li><li><a href="tel:19001234">1900 1234</a></li></ul></div> <div><h3>Công ty</h3><ul><li><a href="#">Câu chuyện</a></li><li><a href="#">Tuyển dụng</a></li><li><a href="#">Phòng mẫu</a></li></ul></div> <div><h3>Phòng mẫu Q.3</h3><dl class="ui-hours"><dt>T2–T6</dt><dd>9:00–21:00</dd><dt class="is-today">Hôm nay</dt><dd class="is-today">9:00–21:00</dd><dt>CN</dt><dd>10:00–18:00</dd></dl></div> </div> <p class="ui-footer__brand" aria-hidden="true">Gỗ Mộc</p> <div class="ui-footer__legal"><span>© 2026 Công ty TNHH Gỗ Mộc (tên giả định cho ví dụ) · MST 0300000000</span> <span><a href="#">Điều khoản</a> · <a href="#">Quyền riêng tư</a> · <a href="#" data-ui-cookie-settings="">Cài đặt cookie</a></span></div> </div> </footer>
```

## Checklist

- [ ] Có liên hệ + điều khoản + quyền riêng tư
- [ ] Nhãn nhóm rõ
- [ ] Không gập mặc định trên phone

## Reference tiêu biểu

- `ref-000089` — UnitedHealth Group — footer doormat (ví dụ tốt)
- `ref-000090` — TheGoodTrade — footer nhiều phần: newsletter, Instagram, mạng xã hội
- `ref-000091` — VSCO — footer 4 cột đơn sắc
- `ref-000092` — Astra Security — footer có badge đánh giá G2/Capterra
- `ref-000093` — Mutiny — sitemap footer định tuyến theo ngành/dịch vụ
