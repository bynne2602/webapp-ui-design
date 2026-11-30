---
id: sty.warm-light
kind: style
name: Warm Light
name_vi: Sáng ấm
aliases:
- paper
- cream
- warm neutral
- giấy ấm
summary: Warm off-white/paper backgrounds, ink text with opacity steps, one bright accent, serif or humanist type.
summary_vi: Nền ngà/giấy ấm, chữ mực với các bậc độ mờ, một màu nhấn sáng, chữ serif hoặc humanist.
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
- warm-light
themes:
- light
tags:
- style
- light
- brand
use_when:
- dịch vụ, tư vấn, y tế, nghỉ dưỡng, HR
avoid_when:
- dev tool cần dark mặc định
related:
- ind.healthcare
- ind.travel
- fnd.color-contrast
anti_patterns:
- anti.low-contrast-text
references:
- ref-000003
- ref-000017
- ref-000018
sources:
- title: webapp-ui-design — visual style research
  url: own:webflow-research/04-visual-style.md
  type: own
maintainers:
- '@bynne2602'
visual_traits:
  color: '#f8f8f7 / #faf5ef nền, chữ #1a1a1a ở 100/88/64%, accent vàng/cam/xanh chanh'
  surface: trắng hoặc be
  border: mực 10%
  shadow: rất nhẹ
  radius: 16–32px (dịch vụ) hoặc 0 (sang trọng)
  typography: serif display + sans
  imagery: ảnh người thật, ánh sáng tự nhiên
token_preset: minimal
era: 2023–nay
pairs_well_with:
- sty.editorial
- sty.minimal
conflicts_with:
- sty.dark-tech
performance_cost: low
a11y_risks:
- chữ 64% opacity trên nền be có thể < 4.5:1 — kiểm từng cặp
checklist:
- Kiểm contrast chữ có opacity
---

# Warm Light · Sáng ấm

## Tổng quan

Nền ngà/giấy ấm, chữ mực với các bậc độ mờ, một màu nhấn sáng, chữ serif hoặc humanist.

## Khi nào dùng / không dùng

**Dùng khi**

- dịch vụ, tư vấn, y tế, nghỉ dưỡng, HR

**Không dùng khi**

- dev tool cần dark mặc định

## Giải phẫu & biến thể

**Đặc trưng thị giác:**
- color: #f8f8f7 / #faf5ef nền, chữ #1a1a1a ở 100/88/64%, accent vàng/cam/xanh chanh
- surface: trắng hoặc be
- border: mực 10%
- shadow: rất nhẹ
- radius: 16–32px (dịch vụ) hoặc 0 (sang trọng)
- typography: serif display + sans
- imagery: ảnh người thật, ánh sáng tự nhiên

**Token preset:** `tokens/presets/minimal.tokens.json`

**Thời kỳ:** 2023–nay

**Hợp với:** `sty.editorial`, `sty.minimal`

**Kỵ:** `sty.dark-tech`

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

- [ ] Kiểm contrast chữ có opacity

## Reference tiêu biểu

- `ref-000003` — Notebook — app shell docs (sidebar + mục lục)
- `ref-000017` — Components: logo marquee, mega menu, theme switch
- `ref-000018` — Hero chia đôi 50/50: ảnh + panel màu, serif hoa
