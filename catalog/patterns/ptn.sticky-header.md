---
id: ptn.sticky-header
kind: pattern
name: Sticky Header
name_vi: Header dính
aliases:
- fixed header
- sticky nav
- partially persistent header
- header ẩn hiện
- headroom
summary: 'Header that stays reachable while scrolling: fixed, shrinking, or hide-on-scroll-down/show-on-scroll-up.'
summary_vi: 'Header vẫn trong tầm tay khi cuộn: cố định, thu nhỏ, hoặc ẩn khi cuộn xuống / hiện khi cuộn lên.'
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
- sticky
- core
use_when:
- 'trang dài cần điều hướng/so sánh: TMĐT, tài liệu, PDP'
- site có CTA chính phải luôn sẵn (Đặt bàn, Dùng thử)
avoid_when:
- trang đọc thuần ngắn
- mobile form có bàn phím ảo (che tới ~60% màn)
related:
- cmp.navbar
- cmp.table-of-contents
- cmp.sticky-cta-bar
anti_patterns:
- anti.transparent-sticky-header
- anti.stalker-menu
- anti.stacked-sticky-bars
a11y:
- '2.4.11 Focus Not Obscured: phần tử focus không bị header che'
- hoạt động khi zoom 200% (header không chiếm nửa màn)
references:
- ref-000082
- ref-000083
- ref-000084
- ref-000085
sources:
- title: 'NN/g — Sticky Headers: 5 Ways to Make Them Better'
  url: https://www.nngroup.com/articles/sticky-headers/
  type: research
  accessed: '2026-11-28'
- title: 'Smashing Magazine — Designing Sticky Menus: UX Guidelines'
  url: https://www.smashingmagazine.com/2023/05/sticky-menus-ux-guidelines/
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Header dính chiếm chỗ đọc, nhất là trên phone; header trong suốt hoặc co giật gây rối mắt.
solution: Giữ header nhỏ, nền đặc, contrast cao; trên phone dùng bán dính (ẩn khi cuộn xuống, hiện khi cuộn lên); không chồng nhiều thanh dính.
steps:
- 'position: sticky; top: 0; nền đặc color.surface.default + viền dưới khi đã cuộn'
- desktop 56–64px khi dính; phone 48–56px
- 'phone: ẩn khi cuộn xuống > 8px, hiện khi cuộn lên ~6px, transform 300–400ms; reduced motion → hiện/ẩn tức thì'
- 'html { scroll-padding-top: <chiều cao header> } để anchor và focus không bị che (WCAG 2.4.11)'
- tối đa 1 thanh dính (+ 1 thanh lọc trên trang danh sách); > 5 mục → menu tràn
components:
- cmp.navbar
- cmp.table-of-contents
- cmp.sticky-cta-bar
variants:
- fixed
- shrinking (logo nhỏ lại, nhanh như tốc độ cuộn)
- partially persistent / headroom
- sticky sub-nav (tab của PDP, kênh TV)
- sticky filter bar (trang danh sách)
copy_guidelines:
- giữ CTA chính trong header dính, ẩn link phụ khi thu nhỏ
metrics:
- tỉ lệ nội dung/khung trên phone ≥ 8:1 (The New Yorker ~13:1)
checklist:
- Nền đặc
- Ẩn/hiện mượt trên phone
- scroll-padding-top
- Không quá 1–2 thanh dính
implementations:
  kit: '<!-- thêm data-headroom để ẩn khi cuộn xuống, hiện khi cuộn lên; reduced-motion: luôn hiện -->

    <header class="ui-header" data-headroom style="position:relative" data-state=""><div class="ui-container" style="position:static"> <nav class="ui-nav" aria-label="Chính"> <a class="ui-nav__logo" href="#">Gỗ Mộc</a> <ul class="ui-nav__links"> <li class="ui-has-mega"><button class="ui-nav__link" data-ui-mega="" aria-expanded="false" aria-controls="mega-1">Sản phẩm <svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-chevron-down"></use></svg></button></li> <li><a class="ui-nav__link" href="#">Phòng mẫu</a></li> <li><a class="ui-nav__link" href="#" aria-current="page">Ưu đãi</a></li> <li><a class="ui-nav__link" href="#">Cửa hàng</a></li> </ul> <div class="ui-nav__end"> <button class="ui-btn ui-btn--ghost ui-btn--icon" aria-label="Tìm kiếm"><svg class="ui-icon" aria-hidden="true"><use href="#i-search"></use></svg></button> <button class="ui-btn ui-btn--ghost ui-btn--icon" aria-label="Giỏ hàng, 2 sản phẩm"><svg class="ui-icon" aria-hidden="true"><use href="#i-cart"></use></svg></button>
    <button class="ui-btn ui-btn--ghost ui-btn--icon ui-nav__toggle" data-ui-menu-toggle="" aria-expanded="false" aria-controls="mmenu" aria-label="Mở menu"><svg class="ui-icon" aria-hidden="true"><use href="#i-menu"></use></svg></button> </div> </nav></div> <div class="ui-mega" id="mega-1" hidden=""><div class="ui-container ui-mega__inner"> <div><h3>Phòng khách</h3><ul><li><a href="#">Sofa <small>Vải, da, góc chữ L</small></a></li><li><a href="#">Bàn trà</a></li><li><a href="#">Kệ TV</a></li><li><a href="#">Xem tất cả phòng khách</a></li></ul></div> <div><h3>Phòng ngủ</h3><ul><li><a href="#">Giường <small>1m6, 1m8, có ngăn kéo</small></a></li><li><a href="#">Tủ quần áo</a></li><li><a href="#">Bàn trang điểm</a></li><li><a href="#">Xem tất cả phòng ngủ</a></li></ul></div> <div><h3>Bếp &amp; ăn</h3><ul><li><a href="#">Bàn ăn 4–8 ghế</a></li><li><a href="#">Ghế ăn</a></li><li><a href="#">Tủ bếp</a></li><li><a href="#">Xem tất cả bếp</a></li></ul></div> <div class="ui-mega__feature"><svg viewBox="0
    0 400 500" role="img" aria-label="Bộ sưu tập gỗ sồi" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><rect x="60" y="160" width="280" height="230" rx="6" fill="var(--color-surface-raised)"></rect><rect x="90" y="200" width="100" height="140" fill="var(--color-data-1)"></rect><rect x="210" y="200" width="100" height="70" fill="var(--color-data-2)"></rect><path d="M40 170 L200 70 L360 170Z" fill="var(--color-data-5)"></path></svg><strong>Bộ sưu tập gỗ sồi 2026</strong><span class="lede" style="margin:0">Hoàn thiện dầu tự nhiên, bảo hành 5 năm.</span></div> </div></div> </header>'
---

# Sticky Header · Header dính

## Tổng quan

Header vẫn trong tầm tay khi cuộn: cố định, thu nhỏ, hoặc ẩn khi cuộn xuống / hiện khi cuộn lên.

## Khi nào dùng / không dùng

**Dùng khi**

- trang dài cần điều hướng/so sánh: TMĐT, tài liệu, PDP
- site có CTA chính phải luôn sẵn (Đặt bàn, Dùng thử)

**Không dùng khi**

- trang đọc thuần ngắn
- mobile form có bàn phím ảo (che tới ~60% màn)

## Giải phẫu & biến thể

**Vấn đề:** Header dính chiếm chỗ đọc, nhất là trên phone; header trong suốt hoặc co giật gây rối mắt.

**Giải pháp:** Giữ header nhỏ, nền đặc, contrast cao; trên phone dùng bán dính (ẩn khi cuộn xuống, hiện khi cuộn lên); không chồng nhiều thanh dính.

**Các bước:**
1. position: sticky; top: 0; nền đặc color.surface.default + viền dưới khi đã cuộn
2. desktop 56–64px khi dính; phone 48–56px
3. phone: ẩn khi cuộn xuống > 8px, hiện khi cuộn lên ~6px, transform 300–400ms; reduced motion → hiện/ẩn tức thì
4. html { scroll-padding-top: <chiều cao header> } để anchor và focus không bị che (WCAG 2.4.11)
5. tối đa 1 thanh dính (+ 1 thanh lọc trên trang danh sách); > 5 mục → menu tràn

**Component:** `cmp.navbar`, `cmp.table-of-contents`, `cmp.sticky-cta-bar`

**Biến thể:**
- fixed
- shrinking (logo nhỏ lại, nhanh như tốc độ cuộn)
- partially persistent / headroom
- sticky sub-nav (tab của PDP, kênh TV)
- sticky filter bar (trang danh sách)

**Viết nội dung:**
- giữ CTA chính trong header dính, ẩn link phụ khi thu nhỏ

**Đo hiệu quả:** tỉ lệ nội dung/khung trên phone ≥ 8:1 (The New Yorker ~13:1)

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- 2.4.11 Focus Not Obscured: phần tử focus không bị header che
- hoạt động khi zoom 200% (header không chiếm nửa màn)

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<!-- thêm data-headroom để ẩn khi cuộn xuống, hiện khi cuộn lên; reduced-motion: luôn hiện -->
<header class="ui-header" data-headroom style="position:relative" data-state=""><div class="ui-container" style="position:static"> <nav class="ui-nav" aria-label="Chính"> <a class="ui-nav__logo" href="#">Gỗ Mộc</a> <ul class="ui-nav__links"> <li class="ui-has-mega"><button class="ui-nav__link" data-ui-mega="" aria-expanded="false" aria-controls="mega-1">Sản phẩm <svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-chevron-down"></use></svg></button></li> <li><a class="ui-nav__link" href="#">Phòng mẫu</a></li> <li><a class="ui-nav__link" href="#" aria-current="page">Ưu đãi</a></li> <li><a class="ui-nav__link" href="#">Cửa hàng</a></li> </ul> <div class="ui-nav__end"> <button class="ui-btn ui-btn--ghost ui-btn--icon" aria-label="Tìm kiếm"><svg class="ui-icon" aria-hidden="true"><use href="#i-search"></use></svg></button> <button class="ui-btn ui-btn--ghost ui-btn--icon" aria-label="Giỏ hàng, 2 sản phẩm"><svg class="ui-icon" aria-hidden="true"><use href="#i-cart"></use></svg></button> <button class="ui-btn ui-btn--ghost ui-btn--icon ui-nav__toggle" data-ui-menu-toggle="" aria-expanded="false" aria-controls="mmenu" aria-label="Mở menu"><svg class="ui-icon" aria-hidden="true"><use href="#i-menu"></use></svg></button> </div> </nav></div> <div class="ui-mega" id="mega-1" hidden=""><div class="ui-container ui-mega__inner"> <div><h3>Phòng khách</h3><ul><li><a href="#">Sofa <small>Vải, da, góc chữ L</small></a></li><li><a href="#">Bàn trà</a></li><li><a href="#">Kệ TV</a></li><li><a href="#">Xem tất cả phòng khách</a></li></ul></div> <div><h3>Phòng ngủ</h3><ul><li><a href="#">Giường <small>1m6, 1m8, có ngăn kéo</small></a></li><li><a href="#">Tủ quần áo</a></li><li><a href="#">Bàn trang điểm</a></li><li><a href="#">Xem tất cả phòng ngủ</a></li></ul></div> <div><h3>Bếp &amp; ăn</h3><ul><li><a href="#">Bàn ăn 4–8 ghế</a></li><li><a href="#">Ghế ăn</a></li><li><a href="#">Tủ bếp</a></li><li><a href="#">Xem tất cả bếp</a></li></ul></div> <div class="ui-mega__feature"><svg viewBox="0 0 400 500" role="img" aria-label="Bộ sưu tập gỗ sồi" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><rect x="60" y="160" width="280" height="230" rx="6" fill="var(--color-surface-raised)"></rect><rect x="90" y="200" width="100" height="140" fill="var(--color-data-1)"></rect><rect x="210" y="200" width="100" height="70" fill="var(--color-data-2)"></rect><path d="M40 170 L200 70 L360 170Z" fill="var(--color-data-5)"></path></svg><strong>Bộ sưu tập gỗ sồi 2026</strong><span class="lede" style="margin:0">Hoàn thiện dầu tự nhiên, bảo hành 5 năm.</span></div> </div></div> </header>
```

## Checklist

- [ ] Nền đặc
- [ ] Ẩn/hiện mượt trên phone
- [ ] scroll-padding-top
- [ ] Không quá 1–2 thanh dính

## Reference tiêu biểu

- `ref-000082` — Accenture — header dính desktop: nav + tìm kiếm + utility (ví dụ tốt)
- `ref-000083` — The New Yorker — header dính mobile gọn, tỉ lệ nội dung/khung ~13:1
- `ref-000084` — CB2 — header bán dính, tốc độ ẩn/hiện gần tốc độ cuộn
- `ref-000085` — Samsung — thanh dính > 5 mục dùng menu tràn
