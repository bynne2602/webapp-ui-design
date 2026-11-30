---
id: cmp.mega-menu
kind: component
name: Mega Menu
name_vi: Menu lớn
aliases:
- mega dropdown
- mega nav
- menu đa cột
- flyout menu
summary: Large panel under a top-nav item showing grouped links (and optional imagery) for big catalogs or many services.
summary_vi: Panel lớn dưới mục nav, hiện nhóm link (có thể kèm ảnh) cho catalog lớn hoặc nhiều dịch vụ.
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
- tablet
- desktop
input_modes:
- pointer
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- navigation
- ecommerce
- desktop
use_when:
- TMĐT nhiều danh mục
- doanh nghiệp nhiều dịch vụ/đối tượng
- ≥ 15 trang đích cần lối tắt
avoid_when:
- site < 10 trang → dropdown thường
- phone → menu drill-down từng cấp, có Quay lại và link tới trang danh mục cấp 1 (Baymard)
related:
- cmp.navbar
- cmp.dropdown-menu
- ptn.search-filter
- int.hover-vs-touch
anti_patterns:
- anti.hover-only-disclosure
tokens:
- color.surface.overlay
- shadow.3
- space.6
a11y:
- không chỉ mở bằng hover
- mỗi mục cấp 1 vẫn có trang đích HTML riêng
- viền panel rõ để thấy ranh giới
- không bị cắt khi phóng to 200%
references:
- ref-000072
- ref-000086
- ref-000087
- ref-000088
sources:
- title: NN/g — Mega Menus Work Well for Site Navigation
  url: https://www.nngroup.com/articles/mega-menus-work-well/
  type: research
  accessed: '2026-11-28'
- title: Baymard — Main navigation / drop-down menu examples
  url: https://www.baymard.com/ecommerce-design-examples/27-drop-down-menu
  type: research
  accessed: '2026-11-28'
- title: Baymard — Mobile navigation menu benchmark
  url: https://baymard.com/mcommerce-usability/benchmark/mobile-page-types/navigation-menu
  type: research
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- trigger (button có mũi tên)
- panel full-width hoặc rộng theo nội dung
- 'nhóm: tiêu đề + 3–8 link'
- cột nổi bật (ảnh/khuyến mãi/bài viết) tuỳ chọn
- link “Xem tất cả …” mỗi nhóm
variants:
- name: category columns
  use: 'TMĐT: cột theo nhóm danh mục (Walmart, Home Depot)'
- name: with imagery
  use: ảnh sản phẩm giúp so sánh (Moleskine)
- name: audience routing
  use: 'chia theo đối tượng/ngành (C.H. Robinson: shipper vs carrier)'
- name: tabbed left rail
  use: danh mục cấp 1 dọc bên trái, cấp 2 hiện bên phải khi chọn
states:
- closed
- open
- focus-visible
- current
behavior:
  role: button[aria-expanded] + panel là vùng link thường (không role=menu cho link điều hướng)
  keyboard:
  - Enter/Space mở/đóng
  - Tab đi qua link trong panel
  - Esc đóng, focus về trigger
content_rules:
- nhãn ngắn, từ khoá đứng đầu, không lặp tiền tố (“Máy cũ – …” lặp lại là lỗi GameStop)
- mỗi lựa chọn chỉ xuất hiện một lần
- nhóm theo cách khách nghĩ, không theo phòng ban
checklist:
- Delay hover ~0.5s
- Xử lý đường chéo
- Esc đóng
- Nhóm ≤ 8 link
- Tìm kiếm nằm ngoài menu
implementations:
  kit: <div class="ui-mega" id="mega-1" hidden=""><div class="ui-container ui-mega__inner"> <div><h3>Phòng khách</h3><ul><li><a href="#">Sofa <small>Vải, da, góc chữ L</small></a></li><li><a href="#">Bàn trà</a></li><li><a href="#">Kệ TV</a></li><li><a href="#">Xem tất cả phòng khách</a></li></ul></div> <div><h3>Phòng ngủ</h3><ul><li><a href="#">Giường <small>1m6, 1m8, có ngăn kéo</small></a></li><li><a href="#">Tủ quần áo</a></li><li><a href="#">Bàn trang điểm</a></li><li><a href="#">Xem tất cả phòng ngủ</a></li></ul></div> <div><h3>Bếp &amp; ăn</h3><ul><li><a href="#">Bàn ăn 4–8 ghế</a></li><li><a href="#">Ghế ăn</a></li><li><a href="#">Tủ bếp</a></li><li><a href="#">Xem tất cả bếp</a></li></ul></div> <div class="ui-mega__feature"><svg viewBox="0 0 400 500" role="img" aria-label="Bộ sưu tập gỗ sồi" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><rect x="60" y="160" width="280" height="230" rx="6" fill="var(--color-surface-raised)"></rect><rect
    x="90" y="200" width="100" height="140" fill="var(--color-data-1)"></rect><rect x="210" y="200" width="100" height="70" fill="var(--color-data-2)"></rect><path d="M40 170 L200 70 L360 170Z" fill="var(--color-data-5)"></path></svg><strong>Bộ sưu tập gỗ sồi 2026</strong><span class="lede" style="margin:0">Hoàn thiện dầu tự nhiên, bảo hành 5 năm.</span></div> </div></div>
native_equivalent:
  html-css: nav + button[aria-expanded] + panel
  note: chỉ web desktop
---

# Mega Menu · Menu lớn

## Tổng quan

Panel lớn dưới mục nav, hiện nhóm link (có thể kèm ảnh) cho catalog lớn hoặc nhiều dịch vụ.

## Khi nào dùng / không dùng

**Dùng khi**

- TMĐT nhiều danh mục
- doanh nghiệp nhiều dịch vụ/đối tượng
- ≥ 15 trang đích cần lối tắt

**Không dùng khi**

- site < 10 trang → dropdown thường
- phone → menu drill-down từng cấp, có Quay lại và link tới trang danh mục cấp 1 (Baymard)

## Giải phẫu & biến thể

**Giải phẫu:** trigger (button có mũi tên) · panel full-width hoặc rộng theo nội dung · nhóm: tiêu đề + 3–8 link · cột nổi bật (ảnh/khuyến mãi/bài viết) tuỳ chọn · link “Xem tất cả …” mỗi nhóm

**Biến thể:**
- `category columns` — TMĐT: cột theo nhóm danh mục (Walmart, Home Depot)
- `with imagery` — ảnh sản phẩm giúp so sánh (Moleskine)
- `audience routing` — chia theo đối tượng/ngành (C.H. Robinson: shipper vs carrier)
- `tabbed left rail` — danh mục cấp 1 dọc bên trái, cấp 2 hiện bên phải khi chọn

**Nội dung:**
- nhãn ngắn, từ khoá đứng đầu, không lặp tiền tố (“Máy cũ – …” lặp lại là lỗi GameStop)
- mỗi lựa chọn chỉ xuất hiện một lần
- nhóm theo cách khách nghĩ, không theo phòng ban

**Hành vi:** role `button[aria-expanded] + panel là vùng link thường (không role=menu cho link điều hướng)`. Bàn phím: Enter/Space mở/đóng; Tab đi qua link trong panel; Esc đóng, focus về trigger

## Theo nền tảng

**Tương đương native:** html-css: `nav + button[aria-expanded] + panel`; note: `chỉ web desktop`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `closed` — đường chéo từ trigger xuống panel không làm đóng (vùng an toàn tam giác)
- `open` — hover: chờ ~0.5s mới mở, hiện trong ~0.1s; đóng khi rời cả trigger lẫn panel ~0.5s (NN/g). Click/Enter mở ngay.
- `focus-visible`
- `current`

## Accessibility

- không chỉ mở bằng hover
- mỗi mục cấp 1 vẫn có trang đích HTML riêng
- viền panel rõ để thấy ranh giới
- không bị cắt khi phóng to 200%

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<div class="ui-mega" id="mega-1" hidden=""><div class="ui-container ui-mega__inner"> <div><h3>Phòng khách</h3><ul><li><a href="#">Sofa <small>Vải, da, góc chữ L</small></a></li><li><a href="#">Bàn trà</a></li><li><a href="#">Kệ TV</a></li><li><a href="#">Xem tất cả phòng khách</a></li></ul></div> <div><h3>Phòng ngủ</h3><ul><li><a href="#">Giường <small>1m6, 1m8, có ngăn kéo</small></a></li><li><a href="#">Tủ quần áo</a></li><li><a href="#">Bàn trang điểm</a></li><li><a href="#">Xem tất cả phòng ngủ</a></li></ul></div> <div><h3>Bếp &amp; ăn</h3><ul><li><a href="#">Bàn ăn 4–8 ghế</a></li><li><a href="#">Ghế ăn</a></li><li><a href="#">Tủ bếp</a></li><li><a href="#">Xem tất cả bếp</a></li></ul></div> <div class="ui-mega__feature"><svg viewBox="0 0 400 500" role="img" aria-label="Bộ sưu tập gỗ sồi" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><rect x="60" y="160" width="280" height="230" rx="6" fill="var(--color-surface-raised)"></rect><rect x="90" y="200" width="100" height="140" fill="var(--color-data-1)"></rect><rect x="210" y="200" width="100" height="70" fill="var(--color-data-2)"></rect><path d="M40 170 L200 70 L360 170Z" fill="var(--color-data-5)"></path></svg><strong>Bộ sưu tập gỗ sồi 2026</strong><span class="lede" style="margin:0">Hoàn thiện dầu tự nhiên, bảo hành 5 năm.</span></div> </div></div>
```

## Checklist

- [ ] Delay hover ~0.5s
- [ ] Xử lý đường chéo
- [ ] Esc đóng
- [ ] Nhóm ≤ 8 link
- [ ] Tìm kiếm nằm ngoài menu

## Reference tiêu biểu

- `ref-000072` — C.H. Robinson — hero tiết chế 1 CTA; mega menu tách chủ hàng/nhà xe
- `ref-000086` — DaveRamsey.com — mega menu 5 nhóm dễ quét
- `ref-000087` — Moleskine — mega menu có ảnh sản phẩm giúp so sánh
- `ref-000088` — Home Depot — mega menu danh mục nhiều cấp (Baymard examples)
