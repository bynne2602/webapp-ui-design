---
id: cmp.navbar
kind: component
name: Website Navbar
name_vi: Thanh điều hướng website
aliases:
- header
- site header
- top nav
- navigation bar
- menu trên
- thanh menu
summary: 'Site-wide header: logo, primary destinations, utility links and one CTA; collapses to a menu button on phones.'
summary_vi: 'Header toàn site: logo, các khu vực chính, link tiện ích và một CTA; trên phone thu về nút menu.'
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
- core
use_when:
- mọi website/landing page
- web app công khai (trước đăng nhập)
avoid_when:
- app sau đăng nhập → cmp.sidebar hoặc cmp.top-app-bar
- app native iOS/Android → cmp.tab-bar
related:
- cmp.mega-menu
- cmp.dropdown-menu
- ptn.sticky-header
- cmp.announcement-bar
- cmp.footer
- cmp.search-field
anti_patterns:
- anti.hamburger-on-desktop
- anti.transparent-sticky-header
- anti.multiple-primary-cta
tokens:
- color.surface.default
- color.border.subtle
- size.target.touch
- shadow.1
platform_overrides:
  web:
    notes:
    - 'header dính: xem ptn.sticky-header; scroll-padding-top = chiều cao header'
form_factor_overrides:
  phone:
    notes:
    - giữ CTA quan trọng nhất (Đặt bàn/Đặt hàng/Dùng thử) hiện ngoài menu
    - 'menu mở: link to ≥ 48px, nhóm có tiêu đề, utility ở cuối'
  tablet:
    notes:
    - < 1024px nếu > 5 link thì thu vào menu; không cắt chữ
a11y:
- skip link
- nav có aria-label
- nút menu có aria-expanded + aria-controls
- logo có alt = tên + “Trang chủ”
references:
- ref-000034
- ref-000038
- ref-000044
- ref-000047
- ref-000060
- ref-000071
sources:
- title: 'NN/g — Sticky Headers: 5 Ways to Make Them Better'
  url: https://www.nngroup.com/articles/sticky-headers/
  type: research
  accessed: '2026-11-28'
- title: Baymard — Main navigation / drop-down menu examples
  url: https://www.baymard.com/ecommerce-design-examples/27-drop-down-menu
  type: research
  accessed: '2026-11-28'
- title: webapp-ui-design — ghi chú nghiên cứu 11/2026
  url: own:docs/research/navigation-sticky-footer.md
  type: own
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- logo (về trang chủ)
- primary links (4–7)
- dropdown/mega trigger
- 'utility: tìm kiếm, đăng nhập, ngôn ngữ, giỏ hàng'
- CTA chính (1)
- nút menu (phone)
variants:
- name: classic
  use: logo trái · link giữa/trái · CTA phải — mặc định SaaS
- name: centered logo
  use: logo giữa, link chia 2 bên — thời trang, khách sạn, nhà hàng
- name: transparent → solid
  use: trong suốt trên ảnh hero, chuyển nền đặc khi cuộn qua hero
- name: floating pill
  use: thanh bo tròn tách khỏi mép trên — agency, sản phẩm tiêu dùng; giữ nền đặc
- name: two-tier
  use: dải utility nhỏ ở trên (hotline, ngôn ngữ, đăng nhập) + nav chính — TMĐT, ngân hàng, chính phủ
- name: audience split
  use: lối vào theo đối tượng (Shipper / Carrier; Cá nhân / Doanh nghiệp) — logistics, ngân hàng
- name: side nav (desktop)
  use: điều hướng dọc trái thay thanh trên — nhà hàng/portfolio có ít mục
sizes:
- name: desktop
  height: 64–80px, dính thì 56–64px
- name: phone
  height: 56–64px
states:
- default
- scrolled
- menu-open
- focus-visible
- current
behavior:
  role: banner > nav[aria-label=Chính]
  keyboard:
  - Tab qua link theo thứ tự hiển thị
  - Skip link “Bỏ qua tới nội dung” là phần tử focus đầu tiên
  focus: focus ring rõ trên nền trong suốt lẫn nền đặc
content_rules:
- nhãn 1–2 từ, theo việc người dùng muốn làm (“Bảng giá”, “Đặt bàn”), tránh “Giải pháp” mơ hồ
- tối đa 1 CTA tô màu; “Đăng nhập” là link/ghost
checklist:
- ≤ 7 link chính
- 1 CTA
- Skip link
- Trang hiện tại đánh dấu không chỉ bằng màu
- Menu phone đóng bằng Esc
implementations:
  kit: <header class="ui-header" style="position:relative" data-state=""><div class="ui-container" style="position:static"> <nav class="ui-nav" aria-label="Chính"> <a class="ui-nav__logo" href="#">Gỗ Mộc</a> <ul class="ui-nav__links"> <li class="ui-has-mega"><button class="ui-nav__link" data-ui-mega="" aria-expanded="false" aria-controls="mega-1">Sản phẩm <svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-chevron-down"></use></svg></button></li> <li><a class="ui-nav__link" href="#">Phòng mẫu</a></li> <li><a class="ui-nav__link" href="#" aria-current="page">Ưu đãi</a></li> <li><a class="ui-nav__link" href="#">Cửa hàng</a></li> </ul> <div class="ui-nav__end"> <button class="ui-btn ui-btn--ghost ui-btn--icon" aria-label="Tìm kiếm"><svg class="ui-icon" aria-hidden="true"><use href="#i-search"></use></svg></button> <button class="ui-btn ui-btn--ghost ui-btn--icon" aria-label="Giỏ hàng, 2 sản phẩm"><svg class="ui-icon" aria-hidden="true"><use href="#i-cart"></use></svg></button>
    <button class="ui-btn ui-btn--ghost ui-btn--icon ui-nav__toggle" data-ui-menu-toggle="" aria-expanded="false" aria-controls="mmenu" aria-label="Mở menu"><svg class="ui-icon" aria-hidden="true"><use href="#i-menu"></use></svg></button> </div> </nav></div> <div class="ui-mega" id="mega-1" hidden=""><div class="ui-container ui-mega__inner"> <div><h3>Phòng khách</h3><ul><li><a href="#">Sofa <small>Vải, da, góc chữ L</small></a></li><li><a href="#">Bàn trà</a></li><li><a href="#">Kệ TV</a></li><li><a href="#">Xem tất cả phòng khách</a></li></ul></div> <div><h3>Phòng ngủ</h3><ul><li><a href="#">Giường <small>1m6, 1m8, có ngăn kéo</small></a></li><li><a href="#">Tủ quần áo</a></li><li><a href="#">Bàn trang điểm</a></li><li><a href="#">Xem tất cả phòng ngủ</a></li></ul></div> <div><h3>Bếp &amp; ăn</h3><ul><li><a href="#">Bàn ăn 4–8 ghế</a></li><li><a href="#">Ghế ăn</a></li><li><a href="#">Tủ bếp</a></li><li><a href="#">Xem tất cả bếp</a></li></ul></div> <div class="ui-mega__feature"><svg viewBox="0
    0 400 500" role="img" aria-label="Bộ sưu tập gỗ sồi" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><rect x="60" y="160" width="280" height="230" rx="6" fill="var(--color-surface-raised)"></rect><rect x="90" y="200" width="100" height="140" fill="var(--color-data-1)"></rect><rect x="210" y="200" width="100" height="70" fill="var(--color-data-2)"></rect><path d="M40 170 L200 70 L360 170Z" fill="var(--color-data-5)"></path></svg><strong>Bộ sưu tập gỗ sồi 2026</strong><span class="lede" style="margin:0">Hoàn thiện dầu tự nhiên, bảo hành 5 năm.</span></div> </div></div> </header>
native_equivalent:
  html-css: header > nav
  note: web; app native dùng top app bar / navigation bar
---

# Website Navbar · Thanh điều hướng website

## Tổng quan

Header toàn site: logo, các khu vực chính, link tiện ích và một CTA; trên phone thu về nút menu.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi website/landing page
- web app công khai (trước đăng nhập)

**Không dùng khi**

- app sau đăng nhập → cmp.sidebar hoặc cmp.top-app-bar
- app native iOS/Android → cmp.tab-bar

## Giải phẫu & biến thể

**Giải phẫu:** logo (về trang chủ) · primary links (4–7) · dropdown/mega trigger · utility: tìm kiếm, đăng nhập, ngôn ngữ, giỏ hàng · CTA chính (1) · nút menu (phone)

**Biến thể:**
- `classic` — logo trái · link giữa/trái · CTA phải — mặc định SaaS
- `centered logo` — logo giữa, link chia 2 bên — thời trang, khách sạn, nhà hàng
- `transparent → solid` — trong suốt trên ảnh hero, chuyển nền đặc khi cuộn qua hero
- `floating pill` — thanh bo tròn tách khỏi mép trên — agency, sản phẩm tiêu dùng; giữ nền đặc
- `two-tier` — dải utility nhỏ ở trên (hotline, ngôn ngữ, đăng nhập) + nav chính — TMĐT, ngân hàng, chính phủ
- `audience split` — lối vào theo đối tượng (Shipper / Carrier; Cá nhân / Doanh nghiệp) — logistics, ngân hàng
- `side nav (desktop)` — điều hướng dọc trái thay thanh trên — nhà hàng/portfolio có ít mục

**Kích thước:** desktop 64–80px, dính thì 56–64px, phone 56–64px

**Nội dung:**
- nhãn 1–2 từ, theo việc người dùng muốn làm (“Bảng giá”, “Đặt bàn”), tránh “Giải pháp” mơ hồ
- tối đa 1 CTA tô màu; “Đăng nhập” là link/ghost

**Hành vi:** role `banner > nav[aria-label=Chính]`. Bàn phím: Tab qua link theo thứ tự hiển thị; Skip link “Bỏ qua tới nội dung” là phần tử focus đầu tiên. Focus: focus ring rõ trên nền trong suốt lẫn nền đặc

## Theo nền tảng

**Tương đương native:** html-css: `header > nav`; note: `web; app native dùng top app bar / navigation bar`

- **Web**: header dính: xem ptn.sticky-header; scroll-padding-top = chiều cao header
- **phone**: giữ CTA quan trọng nhất (Đặt bàn/Đặt hàng/Dùng thử) hiện ngoài menu; menu mở: link to ≥ 48px, nhóm có tiêu đề, utility ở cuối
- **tablet**: < 1024px nếu > 5 link thì thu vào menu; không cắt chữ

## Trạng thái

- `default`
- `scrolled` — nền đặc + viền dưới 1px hoặc shadow.1; không đổi chiều cao đột ngột
- `menu-open` — phone: panel toàn màn, khoá cuộn bằng overscroll-behavior, Esc đóng, focus về nút
- `focus-visible`
- `current` — aria-current=page + gạch chân/đậm, không chỉ màu

## Accessibility

- skip link
- nav có aria-label
- nút menu có aria-expanded + aria-controls
- logo có alt = tên + “Trang chủ”

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<header class="ui-header" style="position:relative" data-state=""><div class="ui-container" style="position:static"> <nav class="ui-nav" aria-label="Chính"> <a class="ui-nav__logo" href="#">Gỗ Mộc</a> <ul class="ui-nav__links"> <li class="ui-has-mega"><button class="ui-nav__link" data-ui-mega="" aria-expanded="false" aria-controls="mega-1">Sản phẩm <svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-chevron-down"></use></svg></button></li> <li><a class="ui-nav__link" href="#">Phòng mẫu</a></li> <li><a class="ui-nav__link" href="#" aria-current="page">Ưu đãi</a></li> <li><a class="ui-nav__link" href="#">Cửa hàng</a></li> </ul> <div class="ui-nav__end"> <button class="ui-btn ui-btn--ghost ui-btn--icon" aria-label="Tìm kiếm"><svg class="ui-icon" aria-hidden="true"><use href="#i-search"></use></svg></button> <button class="ui-btn ui-btn--ghost ui-btn--icon" aria-label="Giỏ hàng, 2 sản phẩm"><svg class="ui-icon" aria-hidden="true"><use href="#i-cart"></use></svg></button> <button class="ui-btn ui-btn--ghost ui-btn--icon ui-nav__toggle" data-ui-menu-toggle="" aria-expanded="false" aria-controls="mmenu" aria-label="Mở menu"><svg class="ui-icon" aria-hidden="true"><use href="#i-menu"></use></svg></button> </div> </nav></div> <div class="ui-mega" id="mega-1" hidden=""><div class="ui-container ui-mega__inner"> <div><h3>Phòng khách</h3><ul><li><a href="#">Sofa <small>Vải, da, góc chữ L</small></a></li><li><a href="#">Bàn trà</a></li><li><a href="#">Kệ TV</a></li><li><a href="#">Xem tất cả phòng khách</a></li></ul></div> <div><h3>Phòng ngủ</h3><ul><li><a href="#">Giường <small>1m6, 1m8, có ngăn kéo</small></a></li><li><a href="#">Tủ quần áo</a></li><li><a href="#">Bàn trang điểm</a></li><li><a href="#">Xem tất cả phòng ngủ</a></li></ul></div> <div><h3>Bếp &amp; ăn</h3><ul><li><a href="#">Bàn ăn 4–8 ghế</a></li><li><a href="#">Ghế ăn</a></li><li><a href="#">Tủ bếp</a></li><li><a href="#">Xem tất cả bếp</a></li></ul></div> <div class="ui-mega__feature"><svg viewBox="0 0 400 500" role="img" aria-label="Bộ sưu tập gỗ sồi" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><rect x="60" y="160" width="280" height="230" rx="6" fill="var(--color-surface-raised)"></rect><rect x="90" y="200" width="100" height="140" fill="var(--color-data-1)"></rect><rect x="210" y="200" width="100" height="70" fill="var(--color-data-2)"></rect><path d="M40 170 L200 70 L360 170Z" fill="var(--color-data-5)"></path></svg><strong>Bộ sưu tập gỗ sồi 2026</strong><span class="lede" style="margin:0">Hoàn thiện dầu tự nhiên, bảo hành 5 năm.</span></div> </div></div> </header>
```

## Checklist

- [ ] ≤ 7 link chính
- [ ] 1 CTA
- [ ] Skip link
- [ ] Trang hiện tại đánh dấu không chỉ bằng màu
- [ ] Menu phone đóng bằng Esc

## Reference tiêu biểu

- `ref-000034` — Ottavio's — 3 lối vào theo mô hình (Bakery/Deli/Café); trang riêng cho từng món để
- `ref-000038` — Girl & the Goat — điều hướng dạng thanh bên
- `ref-000044` — El Five — điều hướng bên có đánh số thay cho thanh trên
- `ref-000047` — Ace Hotel Portland — điều hướng 4 cạnh ôm ảnh; link loyalty có tên riêng
- `ref-000060` — Habitat for Humanity — lưới khối màu; quyên góp 1 chạm từ mọi trang
- `ref-000071` — Schneider — tách lối chủ hàng và nhà xe ngay màn đầu
