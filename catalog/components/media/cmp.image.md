---
id: cmp.image
kind: component
name: Image
name_vi: Hình ảnh
aliases:
- img
- picture
- responsive image
- thumbnail
summary: Responsive image with fixed aspect ratio, lazy loading, alt text and loading/error fallback.
summary_vi: Ảnh responsive có tỉ lệ cố định, lazy load, alt và fallback khi đang tải/lỗi.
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
- performance
use_when:
- mọi ảnh nội dung
avoid_when:
- icon → SVG (fnd.iconography)
- chữ trong ảnh → dùng text thật
related:
- fnd.imagery
- cmp.card
- cmp.carousel
- anti.layout-shift-on-load
anti_patterns:
- anti.missing-alt-text
- anti.layout-shift-on-load
tokens:
- radius.lg
a11y:
- alt mô tả mục đích; ảnh trang trí alt=""
- không đặt chữ quan trọng trong ảnh
references:
- ref-000011
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: W3C WAI — Images Tutorial
  url: https://www.w3.org/WAI/tutorials/images/
  type: spec
  accessed: '2026-11-28'
  note: 'alt theo mục đích: trang trí để rỗng, chức năng mô tả hành động.'
maintainers:
- '@bynne2602'
anatomy:
- frame (aspect-ratio)
- image
- caption (tùy chọn)
- placeholder (blur/màu chủ đạo)
variants:
- cover
- contain
- art direction (<picture>)
- rounded
states:
- loading
- default
- error
behavior:
  role: img
checklist:
- Có width/height hoặc aspect-ratio
- loading=lazy dưới màn đầu
- AVIF/WebP + srcset
implementations:
  html-css: "<img src=\"phong-kham-800.webp\" srcset=\"phong-kham-400.webp 400w, phong-kham-800.webp 800w, phong-kham-1600.webp 1600w\"\n     sizes=\"(min-width: 960px) 50vw, 100vw\" width=\"1600\" height=\"900\" loading=\"lazy\" decoding=\"async\"\n     alt=\"Quầy lễ tân phòng khám với ghế chờ màu xanh\">"
native_equivalent:
  android: AsyncImage (Coil) / Image
  ios: AsyncImage
  html-css: img / picture
---

# Image · Hình ảnh

## Tổng quan

Ảnh responsive có tỉ lệ cố định, lazy load, alt và fallback khi đang tải/lỗi.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi ảnh nội dung

**Không dùng khi**

- icon → SVG (fnd.iconography)
- chữ trong ảnh → dùng text thật

## Giải phẫu & biến thể

**Giải phẫu:** frame (aspect-ratio) · image · caption (tùy chọn) · placeholder (blur/màu chủ đạo)

**Biến thể:**
- cover
- contain
- art direction (<picture>)
- rounded

**Hành vi:** role `img`

## Theo nền tảng

**Tương đương native:** android: `AsyncImage (Coil) / Image`; ios: `AsyncImage`; html-css: `img / picture`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `loading`
- `default`
- `error`

## Accessibility

- alt mô tả mục đích; ảnh trang trí alt=""
- không đặt chữ quan trọng trong ảnh

## Code mẫu

**html-css**

```html
<img src="phong-kham-800.webp" srcset="phong-kham-400.webp 400w, phong-kham-800.webp 800w, phong-kham-1600.webp 1600w"
     sizes="(min-width: 960px) 50vw, 100vw" width="1600" height="900" loading="lazy" decoding="async"
     alt="Quầy lễ tân phòng khám với ghế chờ màu xanh">
```

## Checklist

- [ ] Có width/height hoặc aspect-ratio
- [ ] loading=lazy dưới màn đầu
- [ ] AVIF/WebP + srcset

## Reference tiêu biểu

- `ref-000011` — Card sản phẩm, gallery, carousel
