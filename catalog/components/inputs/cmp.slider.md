---
id: cmp.slider
kind: component
name: Slider
name_vi: Thanh trượt
aliases:
- range
- range slider
summary: Select a value or range along a continuous or stepped track.
summary_vi: Chọn một giá trị hoặc khoảng trên thanh liên tục hoặc có bước.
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
- input
- selection
use_when:
- giá trị gần đúng là đủ (âm lượng, độ sáng, khoảng giá)
avoid_when:
- cần số chính xác → text field số (có thể kèm slider)
related:
- cmp.text-field
- ptn.search-filter
anti_patterns:
- anti.tiny-touch-target
tokens:
- color.action.primary
- size.target.touch
a11y:
- aria-valuemin/max/now + aria-valuetext có đơn vị (“2 triệu ₫”)
- thumb vùng chạm ≥ 44px trên touch
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WAI-ARIA APG — Slider Pattern
  url: https://www.w3.org/WAI/ARIA/apg/patterns/slider/
  type: spec
  accessed: '2026-11-28'
  note: aria-valuenow/min/max; mũi tên tăng giảm; Home/End.
maintainers:
- '@bynne2602'
anatomy:
- track
- active track
- thumb
- value label
- tick marks (tùy chọn)
variants:
- continuous
- discrete (step)
- range (2 thumb)
states:
- default
- hover
- focus-visible
- pressed
- disabled
- dragging
behavior:
  role: slider
  keyboard:
  - ←/→ ±1 bước
  - PageUp/PageDown ±10%
  - Home/End min/max
native_equivalent:
  ios: Slider
  android: Slider / RangeSlider
  windows: Slider
  macos: Slider
checklist:
- Hiện giá trị đang chọn
- Điều khiển được bằng bàn phím
implementations:
  html-css: '<label for="price">Giá tối đa: <output for="price" id="pv">2.000.000 ₫</output></label>

    <input id="price" type="range" min="0" max="5000000" step="100000" value="2000000" oninput="pv.value=(+this.value).toLocaleString(''vi-VN'')+'' ₫''">

    <style>input[type=range]{inline-size:100%;min-height:var(--size-target-touch);accent-color:var(--color-action-primary)}</style>'
---

# Slider · Thanh trượt

## Tổng quan

Chọn một giá trị hoặc khoảng trên thanh liên tục hoặc có bước.

## Khi nào dùng / không dùng

**Dùng khi**

- giá trị gần đúng là đủ (âm lượng, độ sáng, khoảng giá)

**Không dùng khi**

- cần số chính xác → text field số (có thể kèm slider)

## Giải phẫu & biến thể

**Giải phẫu:** track · active track · thumb · value label · tick marks (tùy chọn)

**Biến thể:**
- continuous
- discrete (step)
- range (2 thumb)

**Hành vi:** role `slider`. Bàn phím: ←/→ ±1 bước; PageUp/PageDown ±10%; Home/End min/max

## Theo nền tảng


**Tương đương native:** ios: `Slider`; android: `Slider / RangeSlider`; windows: `Slider`; macos: `Slider`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `pressed`
- `disabled`
- `dragging`

## Accessibility

- aria-valuemin/max/now + aria-valuetext có đơn vị (“2 triệu ₫”)
- thumb vùng chạm ≥ 44px trên touch

## Code mẫu

**html-css**

```html
<label for="price">Giá tối đa: <output for="price" id="pv">2.000.000 ₫</output></label>
<input id="price" type="range" min="0" max="5000000" step="100000" value="2000000" oninput="pv.value=(+this.value).toLocaleString('vi-VN')+' ₫'">
<style>input[type=range]{inline-size:100%;min-height:var(--size-target-touch);accent-color:var(--color-action-primary)}</style>
```

## Checklist

- [ ] Hiện giá trị đang chọn
- [ ] Điều khiển được bằng bàn phím

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.slider --all`.
