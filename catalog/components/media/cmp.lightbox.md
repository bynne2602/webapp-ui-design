---
id: cmp.lightbox
kind: component
name: Lightbox
name_vi: Xem ảnh phóng to
aliases:
- image viewer
- gallery modal
- photo zoom
- xem ảnh
summary: Full-screen modal viewer for images or video with next/previous, zoom and caption.
summary_vi: Trình xem ảnh/video toàn màn dạng modal, có trước/sau, phóng to và chú thích.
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
input_modes:
- touch
- pointer
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- media
- overlay
- gallery
use_when:
- gallery sản phẩm, BĐS, khách sạn, portfolio
avoid_when:
- ảnh đơn đã đủ lớn
related:
- cmp.image
- cmp.carousel
- lay.gallery-grid
- int.pinch-zoom
anti_patterns:
- anti.modal-on-modal
- anti.gesture-only-action
tokens:
- color.overlay.scrim
platform_overrides:
  web:
    notes:
    - Back của trình duyệt đóng lightbox (pushState) — NN/g overlay dismissal
form_factor_overrides:
  phone:
    notes:
    - vuốt ngang chuyển ảnh, vuốt xuống đóng, pinch zoom; nút đóng vẫn hiện
a11y:
- ảnh có alt
- nút có nhãn
- vuốt luôn có nút tương đương
references:
- ref-000104
sources:
- title: NN/g — Accidental Overlay Dismissal
  url: https://www.nngroup.com/articles/accidental-overlay-dismissal/
  type: research
  accessed: '2026-11-28'
- title: Chrome for Developers — Dialog guide
  url: https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/dialog
  type: spec
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- backdrop tối
- ảnh/video
- nút đóng
- trước/sau
- đếm 3/12
- chú thích
- thumbnail strip (tuỳ chọn)
variants:
- single
- gallery
- zoom/pan
- with thumbnails
states:
- open
- loading
- zoomed
- closed
behavior:
  role: <dialog> modal, aria-label = “Ảnh 3 trên 12”
  keyboard:
  - ←/→ chuyển ảnh
  - Esc đóng, focus về thumbnail đã mở
  - +/− phóng to
checklist:
- Esc + Back đóng
- Không chồng lên modal khác
implementations:
  kit: <dialog class="ui-dialog ui-lightbox" id="lb" aria-label="Xem ảnh" data-back-closes=""> <div class="ui-lightbox__stage"> <div class="ui-lightbox__top"><span data-count=""></span><button class="ui-btn ui-btn--icon" data-ui-close="" aria-label="Đóng"><svg class="ui-icon" aria-hidden="true"><use href="#i-close"></use></svg></button></div> <div class="ui-lightbox__img"></div> <div class="ui-lightbox__nav"><button class="ui-btn" data-prev=""><svg class="ui-icon" aria-hidden="true"><use href="#i-chevron-left"></use></svg> Trước</button><span data-caption="" style="align-self:center"></span><button class="ui-btn" data-next="">Sau <svg class="ui-icon" aria-hidden="true"><use href="#i-chevron-right"></use></svg></button></div> </div> </dialog>
native_equivalent:
  android: Dialog(usePlatformDefaultWidth=false) + HorizontalPager
  ios: .fullScreenCover + TabView(.page)
  html-css: dialog
---

# Lightbox · Xem ảnh phóng to

## Tổng quan

Trình xem ảnh/video toàn màn dạng modal, có trước/sau, phóng to và chú thích.

## Khi nào dùng / không dùng

**Dùng khi**

- gallery sản phẩm, BĐS, khách sạn, portfolio

**Không dùng khi**

- ảnh đơn đã đủ lớn

## Giải phẫu & biến thể

**Giải phẫu:** backdrop tối · ảnh/video · nút đóng · trước/sau · đếm 3/12 · chú thích · thumbnail strip (tuỳ chọn)

**Biến thể:**
- single
- gallery
- zoom/pan
- with thumbnails

**Hành vi:** role `<dialog> modal, aria-label = “Ảnh 3 trên 12”`. Bàn phím: ←/→ chuyển ảnh; Esc đóng, focus về thumbnail đã mở; +/− phóng to

## Theo nền tảng

**Tương đương native:** android: `Dialog(usePlatformDefaultWidth=false) + HorizontalPager`; ios: `.fullScreenCover + TabView(.page)`; html-css: `dialog`

- **Web**: Back của trình duyệt đóng lightbox (pushState) — NN/g overlay dismissal
- **phone**: vuốt ngang chuyển ảnh, vuốt xuống đóng, pinch zoom; nút đóng vẫn hiện

## Trạng thái

- `open`
- `loading`
- `zoomed`
- `closed`

## Accessibility

- ảnh có alt
- nút có nhãn
- vuốt luôn có nút tương đương

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<dialog class="ui-dialog ui-lightbox" id="lb" aria-label="Xem ảnh" data-back-closes=""> <div class="ui-lightbox__stage"> <div class="ui-lightbox__top"><span data-count=""></span><button class="ui-btn ui-btn--icon" data-ui-close="" aria-label="Đóng"><svg class="ui-icon" aria-hidden="true"><use href="#i-close"></use></svg></button></div> <div class="ui-lightbox__img"></div> <div class="ui-lightbox__nav"><button class="ui-btn" data-prev=""><svg class="ui-icon" aria-hidden="true"><use href="#i-chevron-left"></use></svg> Trước</button><span data-caption="" style="align-self:center"></span><button class="ui-btn" data-next="">Sau <svg class="ui-icon" aria-hidden="true"><use href="#i-chevron-right"></use></svg></button></div> </div> </dialog>
```

## Checklist

- [ ] Esc + Back đóng
- [ ] Không chồng lên modal khác

## Reference tiêu biểu

- `ref-000104` — Dillard's — nút Back trình duyệt đóng overlay toàn màn
