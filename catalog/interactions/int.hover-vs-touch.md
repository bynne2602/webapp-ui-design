---
id: int.hover-vs-touch
kind: interaction
name: Hover vs Touch
name_vi: Hover và cảm ứng
aliases:
- hover states
- touch devices
- '@media hover'
summary: 'Design for input capability, not screen size: hover is an enhancement, never the only way to reveal or act.'
summary_vi: 'Thiết kế theo khả năng nhập liệu, không theo kích thước màn: hover chỉ là bổ sung, không bao giờ là cách duy nhất để thấy hoặc thao tác.'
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
tags:
- input
- responsive
- core
use_when:
- mọi giao diện chạy cả chuột và cảm ứng (iPad, laptop cảm ứng)
avoid_when:
- —
related:
- cmp.tooltip
- cmp.popover
- int.long-press
- a11y.target-size
anti_patterns:
- anti.hover-only-disclosure
a11y:
- 1.4.13 Content on Hover or Focus
- hành động hiện cả khi focus-within
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: MDN — hover media feature
  url: https://developer.mozilla.org/en-US/docs/Web/CSS/@media/hover
  type: spec
  accessed: '2026-11-28'
  note: 'Kiểu mặc định cho thiết bị không con trỏ; hiệu ứng hover bọc trong @media (hover: hover).'
maintainers:
- '@bynne2602'
gesture: hover (pointer), tap (touch), focus (keyboard)
affordance: 'dùng @media (hover: hover) and (pointer: fine) cho hiệu ứng hover'
feedback:
  visual: 'touch: pressed state rõ thay cho hover'
conflicts:
- iOS Safari mô phỏng hover ở lần tap đầu → menu hover cần 2 lần chạm
discoverability: hành động ẩn sau hover phải hiện sẵn trên touch
checklist:
- Không có gì chỉ hiện khi hover
- Dùng media query hover, không dùng width
implementations:
  css: '@media (hover:hover) and (pointer:fine){.row .actions{opacity:0}.row:hover .actions,.row:focus-within .actions{opacity:1}}

    /* touch: actions luôn hiện */'
---

# Hover vs Touch · Hover và cảm ứng

## Tổng quan

Thiết kế theo khả năng nhập liệu, không theo kích thước màn: hover chỉ là bổ sung, không bao giờ là cách duy nhất để thấy hoặc thao tác.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi giao diện chạy cả chuột và cảm ứng (iPad, laptop cảm ứng)

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Thao tác:** hover (pointer), tap (touch), focus (keyboard)

**Gợi ý thao tác (affordance):** dùng @media (hover: hover) and (pointer: fine) cho hiệu ứng hover

**Phản hồi:** visual: touch: pressed state rõ thay cho hover

**Xung đột:**
- iOS Safari mô phỏng hover ở lần tap đầu → menu hover cần 2 lần chạm

**Khả năng khám phá:** hành động ẩn sau hover phải hiện sẵn trên touch

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- 1.4.13 Content on Hover or Focus
- hành động hiện cả khi focus-within

## Code mẫu

**css**

```css
@media (hover:hover) and (pointer:fine){.row .actions{opacity:0}.row:hover .actions,.row:focus-within .actions{opacity:1}}
/* touch: actions luôn hiện */
```

## Checklist

- [ ] Không có gì chỉ hiện khi hover
- [ ] Dùng media query hover, không dùng width

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs int.hover-vs-touch --all`.
