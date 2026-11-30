---
id: sty.neo-brutalism
kind: style
name: Neo-brutalism
name_vi: Tân thô mộc
aliases:
- neubrutalism
- brutalist
- brutalism
- neo brutal
summary: Flat saturated colors, thick black borders, hard offset shadows, zero radius, bold grotesk or mono type.
summary_vi: Màu phẳng rực, viền đen dày, bóng cứng lệch, bo góc 0, chữ grotesk đậm hoặc mono.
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
styles:
- neo-brutalism
themes:
- light
- dark
tags:
- style
- bold
- playful
use_when:
- startup trẻ, công cụ sáng tạo, portfolio, sự kiện
avoid_when:
- ngân hàng, y tế, chính phủ cần tin cậy
- dashboard dữ liệu dày
related:
- sty.playful
- ind.education
anti_patterns:
- anti.low-contrast-text
tokens:
- shadow.1
- border.width.thick
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Neobrutalism
  url: https://www.nngroup.com/articles/neobrutalism/
  type: research
  accessed: '2026-11-28'
  note: Giữ tương phản, 2–3 màu, khoảng trắng hợp lý, phản hồi rõ.
maintainers:
- '@bynne2602'
visual_traits:
  color: vàng/hồng/xanh rực + đen + trắng
  surface: phẳng
  border: 2–3px đen
  shadow: cứng 4–6px lệch, không blur
  radius: '0'
  typography: Space Grotesk / mono, viết hoa nhãn
  imagery: sticker, shape hình học
token_preset: brutalist
era: 2021–nay
pairs_well_with:
- sty.playful
- sty.swiss
conflicts_with:
- sty.glassmorphism
- sty.claymorphism
- sty.minimal
performance_cost: low
a11y_risks:
- màu rực + chữ trắng thường thiếu contrast → dùng chữ đen
- hiệu ứng nhấn lệch bóng cần reduced motion
checklist:
- Chữ đen trên màu rực
---

# Neo-brutalism · Tân thô mộc

## Tổng quan

Màu phẳng rực, viền đen dày, bóng cứng lệch, bo góc 0, chữ grotesk đậm hoặc mono.

## Khi nào dùng / không dùng

**Dùng khi**

- startup trẻ, công cụ sáng tạo, portfolio, sự kiện

**Không dùng khi**

- ngân hàng, y tế, chính phủ cần tin cậy
- dashboard dữ liệu dày

## Giải phẫu & biến thể

**Đặc trưng thị giác:**
- color: vàng/hồng/xanh rực + đen + trắng
- surface: phẳng
- border: 2–3px đen
- shadow: cứng 4–6px lệch, không blur
- radius: 0
- typography: Space Grotesk / mono, viết hoa nhãn
- imagery: sticker, shape hình học

**Token preset:** `tokens/presets/brutalist.tokens.json`

**Thời kỳ:** 2021–nay

**Hợp với:** `sty.playful`, `sty.swiss`

**Kỵ:** `sty.glassmorphism`, `sty.claymorphism`, `sty.minimal`

**Chi phí hiệu năng:** low

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Chữ đen trên màu rực

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs sty.neo-brutalism --all`.
