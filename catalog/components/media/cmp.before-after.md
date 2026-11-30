---
id: cmp.before-after
kind: component
name: Before/After Slider
name_vi: So sánh trước/sau
aliases:
- comparison slider
- image compare
- trước sau
summary: Two aligned images revealed by dragging a handle to compare states.
summary_vi: Hai ảnh trùng khớp, kéo tay nắm để so sánh hai trạng thái.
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
- comparison
use_when:
- spa/thẩm mỹ, sửa nhà, chỉnh ảnh, phục chế
avoid_when:
- khác biệt nhỏ khó thấy
related:
- cmp.slider
- cmp.image
anti_patterns:
- anti.gesture-only-action
tokens:
- color.surface.raised
- shadow.2
a11y:
- input range có nhãn
- có nút “Xem trước/Xem sau”
references:
- ref-000065
sources:
- title: HubSpot — Fitness website examples (Luminous Face Yoga)
  url: https://blog.hubspot.com/website/fitness-websites
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- ảnh trước
- ảnh sau
- tay nắm + đường chia
- nhãn Trước/Sau
variants:
- horizontal
- vertical
- toggle (nút bấm thay kéo)
states:
- default
- dragging
- focus-visible
behavior:
  role: slider (input type=range) điều khiển vị trí
  keyboard:
  - ←/→ dịch 5%
checklist:
- Hai ảnh cùng khung
- Có nhãn
implementations:
  kit: <div class="ui-ba" style="max-width:560px"> <div class="ui-ba__img"><svg viewBox="0 0 400 500" role="img" aria-label="Phòng khách trước khi cải tạo" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><path d="M0 300 C100 240 300 360 400 300 V500 H0Z" fill="var(--color-data-1)"></path><path d="M0 360 C120 320 260 420 400 360 V500 H0Z" fill="var(--color-data-2)"></path><circle cx="110" cy="140" r="44" fill="var(--color-data-3)"></circle></svg></div> <div class="ui-ba__img ui-ba__after"><svg viewBox="0 0 400 500" role="img" aria-label="Phòng khách sau khi cải tạo" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><circle cx="290" cy="130" r="60" fill="var(--color-data-3)"></circle><path d="M0 380 L120 250 L220 340 L300 270 L400 360 V500 H0Z" fill="var(--color-data-2)"></path><path d="M0 430 L160 330 L400 450 V500 H0Z" fill="var(--color-data-1)"></path></svg></div> <span
    class="ui-ba__label" style="left:var(--space-3)">Trước</span><span class="ui-ba__label" style="right:var(--space-3)">Sau</span> <input type="range" min="0" max="100" value="50" aria-label="Kéo để so sánh trước và sau"> <span class="ui-ba__handle" aria-hidden="true"></span> </div>
native_equivalent:
  html-css: div + input[type=range]
  note: web; trên app dùng Slider điều khiển mặt nạ
---

# Before/After Slider · So sánh trước/sau

## Tổng quan

Hai ảnh trùng khớp, kéo tay nắm để so sánh hai trạng thái.

## Khi nào dùng / không dùng

**Dùng khi**

- spa/thẩm mỹ, sửa nhà, chỉnh ảnh, phục chế

**Không dùng khi**

- khác biệt nhỏ khó thấy

## Giải phẫu & biến thể

**Giải phẫu:** ảnh trước · ảnh sau · tay nắm + đường chia · nhãn Trước/Sau

**Biến thể:**
- horizontal
- vertical
- toggle (nút bấm thay kéo)

**Hành vi:** role `slider (input type=range) điều khiển vị trí`. Bàn phím: ←/→ dịch 5%

## Theo nền tảng

**Tương đương native:** html-css: `div + input[type=range]`; note: `web; trên app dùng Slider điều khiển mặt nạ`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `default`
- `dragging`
- `focus-visible`

## Accessibility

- input range có nhãn
- có nút “Xem trước/Xem sau”

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<div class="ui-ba" style="max-width:560px"> <div class="ui-ba__img"><svg viewBox="0 0 400 500" role="img" aria-label="Phòng khách trước khi cải tạo" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><path d="M0 300 C100 240 300 360 400 300 V500 H0Z" fill="var(--color-data-1)"></path><path d="M0 360 C120 320 260 420 400 360 V500 H0Z" fill="var(--color-data-2)"></path><circle cx="110" cy="140" r="44" fill="var(--color-data-3)"></circle></svg></div> <div class="ui-ba__img ui-ba__after"><svg viewBox="0 0 400 500" role="img" aria-label="Phòng khách sau khi cải tạo" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><circle cx="290" cy="130" r="60" fill="var(--color-data-3)"></circle><path d="M0 380 L120 250 L220 340 L300 270 L400 360 V500 H0Z" fill="var(--color-data-2)"></path><path d="M0 430 L160 330 L400 450 V500 H0Z" fill="var(--color-data-1)"></path></svg></div> <span class="ui-ba__label" style="left:var(--space-3)">Trước</span><span class="ui-ba__label" style="right:var(--space-3)">Sau</span> <input type="range" min="0" max="100" value="50" aria-label="Kéo để so sánh trước và sau"> <span class="ui-ba__handle" aria-hidden="true"></span> </div>
```

## Checklist

- [ ] Hai ảnh cùng khung
- [ ] Có nhãn

## Reference tiêu biểu

- `ref-000065` — Luminous Face Yoga — ảnh trước/sau kéo để so sánh
