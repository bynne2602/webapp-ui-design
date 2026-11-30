---
id: fnd.spacing-scale
kind: foundation
name: Spacing Scale
name_vi: Thang khoảng cách
aliases:
- spacing
- 4pt grid
- 8pt grid
- khoảng cách
summary: 4px-based spacing tokens; relationships expressed by proximity, sections by fluid vertical rhythm.
summary_vi: Token khoảng cách bội số 4px; quan hệ thể hiện bằng khoảng gần/xa, section dùng nhịp dọc co giãn.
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
- spacing
- tokens
- core
use_when:
- mọi layout
avoid_when:
- —
related:
- ux.gestalt
- fnd.grid-12-col
- fnd.density
anti_patterns:
- anti.nested-cards
tokens:
- space
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Microsoft Learn — Content layout and spacing
  url: https://learn.microsoft.com/en-us/windows/apps/design/style/spacing
  type: guideline
  accessed: '2026-11-28'
  note: 8 epx giữa nút, 12 epx giữa control và nhãn, 16 epx lề bề mặt.
maintainers:
- '@bynne2602'
scale:
- token: space.1
  px: 4
- token: space.2
  px: 8
- token: space.3
  px: 12
- token: space.4
  px: 16
- token: space.6
  px: 24
- token: space.8
  px: 32
- token: space.12
  px: 48
- token: space.16
  px: 64
- token: space.section
  px: clamp(64,10vw,160)
rules:
- khoảng trong nhóm < khoảng giữa nhóm (ux.gestalt)
- padding card 16–24px, section 64–160px
- không dùng số ngoài thang
token_group: space
checklist:
- Không có số lẻ ngoài thang
---

# Spacing Scale · Thang khoảng cách

## Tổng quan

Token khoảng cách bội số 4px; quan hệ thể hiện bằng khoảng gần/xa, section dùng nhịp dọc co giãn.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi layout

**Không dùng khi**

- —

## Giải phẫu & biến thể

| token | px |
|---|---|
| space.1 | 4 |
| space.2 | 8 |
| space.3 | 12 |
| space.4 | 16 |
| space.6 | 24 |
| space.8 | 32 |
| space.12 | 48 |
| space.16 | 64 |
| space.section | clamp(64,10vw,160) |

**Luật:**
- khoảng trong nhóm < khoảng giữa nhóm (ux.gestalt)
- padding card 16–24px, section 64–160px
- không dùng số ngoài thang

**Nhóm token:** `space`

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Không có số lẻ ngoài thang

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.spacing-scale --all`.
