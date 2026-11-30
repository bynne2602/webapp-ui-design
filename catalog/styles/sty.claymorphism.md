---
id: sty.claymorphism
kind: style
name: Claymorphism
name_vi: Đất sét 3D
aliases:
- clay
- soft 3d
- neumorphism-lite
summary: Soft, puffy 3D shapes with inner + outer shadows, pastel colors, large radius.
summary_vi: Khối 3D mềm phồng, bóng trong + ngoài, màu pastel, bo góc lớn.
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
- claymorphism
themes:
- light
tags:
- style
- playful
- 3d
use_when:
- app trẻ em, giáo dục, game nhẹ, minh họa
avoid_when:
- dữ liệu dày, chuyên nghiệp
- dark mode (khó làm đẹp)
related:
- fnd.elevation
- ind.education
- fnd.illustration
anti_patterns:
- anti.low-contrast-text
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
visual_traits:
  color: pastel
  surface: phồng, inner shadow sáng
  border: không
  shadow: ngoài mềm + trong sáng
  radius: 24–32px
  typography: rounded sans (Nunito)
  imagery: 3D render, minh họa
era: 2022–nay
pairs_well_with:
- sty.playful
conflicts_with:
- sty.minimal
- sty.swiss
- sty.neo-brutalism
performance_cost: medium
a11y_risks:
- control phồng không có viền → ranh giới < 3:1
- pastel + chữ trắng thiếu contrast
checklist:
- Viền/ranh giới control ≥ 3:1
---

# Claymorphism · Đất sét 3D

## Tổng quan

Khối 3D mềm phồng, bóng trong + ngoài, màu pastel, bo góc lớn.

## Khi nào dùng / không dùng

**Dùng khi**

- app trẻ em, giáo dục, game nhẹ, minh họa

**Không dùng khi**

- dữ liệu dày, chuyên nghiệp
- dark mode (khó làm đẹp)

## Giải phẫu & biến thể

**Đặc trưng thị giác:**
- color: pastel
- surface: phồng, inner shadow sáng
- border: không
- shadow: ngoài mềm + trong sáng
- radius: 24–32px
- typography: rounded sans (Nunito)
- imagery: 3D render, minh họa

**Thời kỳ:** 2022–nay

**Hợp với:** `sty.playful`

**Kỵ:** `sty.minimal`, `sty.swiss`, `sty.neo-brutalism`

**Chi phí hiệu năng:** medium

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Viền/ranh giới control ≥ 3:1

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs sty.claymorphism --all`.
