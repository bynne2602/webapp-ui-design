---
id: sty.playful
kind: style
name: Playful
name_vi: Vui tươi
aliases:
- fun
- friendly
- colorful
summary: Rounded type, warm saturated palette alternating per section, stickers, bouncy micro-interactions.
summary_vi: Chữ tròn, bảng màu ấm rực đổi theo section, sticker, micro-interaction nảy nhẹ.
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
- playful
themes:
- light
tags:
- style
- playful
- brand
use_when:
- F&B, trẻ em, cộng đồng, sự kiện
avoid_when:
- tài chính, y tế nghiêm túc
related:
- ind.education
- mot.button-press
anti_patterns:
- anti.motion-without-reduced-fallback
references:
- ref-000051
sources:
- title: webapp-ui-design — industry recipes
  url: own:webflow-research/webapp-ui-design-skill/references/industry-recipes.md
  type: own
maintainers:
- '@bynne2602'
visual_traits:
  color: kem + nâu socola + hồng/cam; mỗi section một nền
  surface: bo lớn
  border: có thể viền đậm
  shadow: cứng hoặc mềm
  radius: 22–32px, pill
  typography: rounded display (Bagel Fat One-like) + Outfit/Nunito
  imagery: sticker xoay, ảnh sản phẩm cắt nền
era: —
pairs_well_with:
- sty.neo-brutalism
- sty.claymorphism
conflicts_with:
- sty.corporate-trust
- sty.swiss
performance_cost: low
a11y_risks:
- animation nảy cần reduced motion
- 'màu nền đổi liên tục: kiểm contrast từng section'
checklist:
- Kiểm contrast mỗi section
---

# Playful · Vui tươi

## Tổng quan

Chữ tròn, bảng màu ấm rực đổi theo section, sticker, micro-interaction nảy nhẹ.

## Khi nào dùng / không dùng

**Dùng khi**

- F&B, trẻ em, cộng đồng, sự kiện

**Không dùng khi**

- tài chính, y tế nghiêm túc

## Giải phẫu & biến thể

**Đặc trưng thị giác:**
- color: kem + nâu socola + hồng/cam; mỗi section một nền
- surface: bo lớn
- border: có thể viền đậm
- shadow: cứng hoặc mềm
- radius: 22–32px, pill
- typography: rounded display (Bagel Fat One-like) + Outfit/Nunito
- imagery: sticker xoay, ảnh sản phẩm cắt nền

**Thời kỳ:** —

**Hợp với:** `sty.neo-brutalism`, `sty.claymorphism`

**Kỵ:** `sty.corporate-trust`, `sty.swiss`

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

- [ ] Kiểm contrast mỗi section

## Reference tiêu biểu

- `ref-000051` — Basecamp Hotel Tahoe — chủ đề cắm trại với texture bản đồ; plugin tiếp cận miễn phí
