---
id: fnd.elevation
kind: foundation
name: Elevation
name_vi: Độ nổi
aliases:
- shadow
- depth
- z-index
- bóng đổ
summary: Few elevation levels mapped to purpose (card, popover, dialog); dark mode uses lighter surfaces instead of shadows.
summary_vi: Ít bậc độ nổi gắn với mục đích (card, popover, dialog); dark mode dùng bề mặt sáng hơn thay cho bóng.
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
- shadow
- tokens
- depth
use_when:
- lớp nổi, card tương tác
avoid_when:
- mọi thứ đều có bóng
related:
- fnd.dark-mode
- cmp.card
- cmp.dialog
- sty.claymorphism
anti_patterns:
- anti.nested-cards
tokens:
- shadow
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Elevation
  url: https://m3.material.io/styles/elevation/overview
  type: guideline
  accessed: '2026-11-28'
  note: Trang độ nổi của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
scale:
- bậc: '0'
  dùng: nền, section
- bậc: '1'
  dùng: card tĩnh
- bậc: '2'
  dùng: card hover, dropdown
- bậc: '3'
  dùng: popover, toast
- bậc: '4'
  dùng: dialog, sheet
rules:
- 'bóng mềm, lệch dọc, màu theo nền (không #000 thuần)'
- z-index đặt theo thang có tên (dropdown, sticky, overlay, toast)
token_group: shadow
checklist:
- ≤ 4 bậc
---

# Elevation · Độ nổi

## Tổng quan

Ít bậc độ nổi gắn với mục đích (card, popover, dialog); dark mode dùng bề mặt sáng hơn thay cho bóng.

## Khi nào dùng / không dùng

**Dùng khi**

- lớp nổi, card tương tác

**Không dùng khi**

- mọi thứ đều có bóng

## Giải phẫu & biến thể

| bậc | dùng |
|---|---|
| 0 | nền, section |
| 1 | card tĩnh |
| 2 | card hover, dropdown |
| 3 | popover, toast |
| 4 | dialog, sheet |

**Luật:**
- bóng mềm, lệch dọc, màu theo nền (không #000 thuần)
- z-index đặt theo thang có tên (dropdown, sticky, overlay, toast)

**Nhóm token:** `shadow`

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] ≤ 4 bậc

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.elevation --all`.
