---
id: fnd.grid-12-col
kind: foundation
name: 12-column Grid
name_vi: Lưới 12 cột
aliases:
- layout grid
- column grid
- lưới
summary: 'Responsive column grid: 4 cols phone, 8 tablet, 12 desktop, with fluid gutters and max container.'
summary_vi: 'Lưới cột responsive: 4 cột phone, 8 tablet, 12 desktop, gutter co giãn và container tối đa.'
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
themes:
- light
- dark
- high-contrast
tags:
- layout
- grid
- responsive
use_when:
- website, dashboard
avoid_when:
- 'app native: dùng margin hệ thống + stack'
related:
- fnd.spacing-scale
- lay.landing-page
- lay.saas-dashboard
- cmp.navigation-rail
anti_patterns:
- anti.stretched-phone-layout
tokens:
- size.container
- space.gutter
- breakpoint
form_factor_overrides:
  phone:
    notes:
    - 4 cột, margin 16px
  tablet:
    notes:
    - 8 cột
  desktop:
    notes:
    - 12 cột
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
scale:
- form factor: phone
  cột: 4
  margin: 16px
  gutter: 16px
- form factor: tablet
  cột: 8
  margin: 24–32px
  gutter: 24px
- form factor: desktop
  cột: 12
  margin: auto (container 1200–1440)
  gutter: 24–32px
rules:
- căn nội dung theo cột, ảnh có thể tràn lề (full-bleed) có chủ đích
- dùng CSS grid + subgrid thay vì float
- breakpoint theo nội dung, kiểm 390/768/1280/1440
token_group: size.container
checklist:
- Kiểm 4 viewport chuẩn
---

# 12-column Grid · Lưới 12 cột

## Tổng quan

Lưới cột responsive: 4 cột phone, 8 tablet, 12 desktop, gutter co giãn và container tối đa.

## Khi nào dùng / không dùng

**Dùng khi**

- website, dashboard

**Không dùng khi**

- app native: dùng margin hệ thống + stack

## Giải phẫu & biến thể

| form factor | cột | margin | gutter |
|---|---|---|---|
| phone | 4 | 16px | 16px |
| tablet | 8 | 24–32px | 24px |
| desktop | 12 | auto (container 1200–1440) | 24–32px |

**Luật:**
- căn nội dung theo cột, ảnh có thể tràn lề (full-bleed) có chủ đích
- dùng CSS grid + subgrid thay vì float
- breakpoint theo nội dung, kiểm 390/768/1280/1440

**Nhóm token:** `size.container`

## Theo nền tảng

- **phone**: 4 cột, margin 16px
- **tablet**: 8 cột
- **desktop**: 12 cột

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Kiểm 4 viewport chuẩn

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.grid-12-col --all`.
