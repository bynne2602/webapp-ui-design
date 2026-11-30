---
id: cmp.accordion
kind: component
name: Accordion
name_vi: Khối thu gọn
aliases:
- collapsible
- disclosure
- expander
- faq toggle
summary: Stacked headers that expand to reveal sections; reduces scrolling for optional detail.
summary_vi: Các tiêu đề xếp chồng mở ra nội dung; giảm cuộn cho phần chi tiết không bắt buộc.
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
- container
- content
- disclosure
use_when:
- FAQ, thông số kỹ thuật, bộ lọc nhóm
avoid_when:
- nội dung ai cũng cần đọc
- 1 mục duy nhất → nút “Xem thêm”
related:
- ux.progressive-disclosure
- cmp.tabs
- ptn.pricing
anti_patterns:
- anti.hover-only-disclosure
tokens:
- motion.duration.moderate
- color.border.subtle
a11y:
- <details>/<summary> có sẵn ngữ nghĩa
- nội dung trong panel tìm được bằng Ctrl+F (hidden=until-found)
references:
- ref-000003
- ref-000012
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WAI-ARIA APG — Accordion Pattern
  url: https://www.w3.org/WAI/ARIA/apg/patterns/accordion/
  type: spec
  accessed: '2026-11-28'
  note: Tiêu đề là button trong heading, aria-expanded/aria-controls, Enter/Space.
maintainers:
- '@bynne2602'
anatomy:
- header (nút)
- icon chevron/plus
- panel
variants:
- một mở một lúc
- nhiều mở
- có viền / không viền
states:
- default
- hover
- focus-visible
- expanded
- collapsed
- disabled
behavior:
  role: button aria-expanded + region
  keyboard:
  - Enter/Space mở/đóng
  - Tab giữa header
native_equivalent:
  ios: DisclosureGroup
  android: (tự dựng) AnimatedVisibility
  windows: Expander
  html-css: <details><summary>
checklist:
- Mặc định mở mục quan trọng nhất
- Animation chiều cao tôn trọng reduced motion
implementations:
  html-css: '<details class="acc"><summary>Có xuất hóa đơn VAT không?</summary><p>Có. Hóa đơn điện tử gửi qua email trong 24 giờ.</p></details>

    <style>.acc{border-bottom:1px solid var(--color-border-subtle)}.acc summary{min-height:var(--size-target-touch);display:flex;align-items:center;cursor:pointer;font-weight:var(--font-weight-medium)}

    .acc summary:focus-visible{outline:2px solid var(--color-focus-ring)}</style>'
---

# Accordion · Khối thu gọn

## Tổng quan

Các tiêu đề xếp chồng mở ra nội dung; giảm cuộn cho phần chi tiết không bắt buộc.

## Khi nào dùng / không dùng

**Dùng khi**

- FAQ, thông số kỹ thuật, bộ lọc nhóm

**Không dùng khi**

- nội dung ai cũng cần đọc
- 1 mục duy nhất → nút “Xem thêm”

## Giải phẫu & biến thể

**Giải phẫu:** header (nút) · icon chevron/plus · panel

**Biến thể:**
- một mở một lúc
- nhiều mở
- có viền / không viền

**Hành vi:** role `button aria-expanded + region`. Bàn phím: Enter/Space mở/đóng; Tab giữa header

## Theo nền tảng


**Tương đương native:** ios: `DisclosureGroup`; android: `(tự dựng) AnimatedVisibility`; windows: `Expander`; html-css: `<details><summary>`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `expanded`
- `collapsed`
- `disabled`

## Accessibility

- <details>/<summary> có sẵn ngữ nghĩa
- nội dung trong panel tìm được bằng Ctrl+F (hidden=until-found)

## Code mẫu

**html-css**

```html
<details class="acc"><summary>Có xuất hóa đơn VAT không?</summary><p>Có. Hóa đơn điện tử gửi qua email trong 24 giờ.</p></details>
<style>.acc{border-bottom:1px solid var(--color-border-subtle)}.acc summary{min-height:var(--size-target-touch);display:flex;align-items:center;cursor:pointer;font-weight:var(--font-weight-medium)}
.acc summary:focus-visible{outline:2px solid var(--color-focus-ring)}</style>
```

## Checklist

- [ ] Mặc định mở mục quan trọng nhất
- [ ] Animation chiều cao tôn trọng reduced motion

## Reference tiêu biểu

- `ref-000003` — Notebook — app shell docs (sidebar + mục lục)
- `ref-000012` — Section landing: lưới tính năng có icon
