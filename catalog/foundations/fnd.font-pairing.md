---
id: fnd.font-pairing
kind: foundation
name: Font Pairing
name_vi: Ghép cặp font
aliases:
- typeface pairing
- font combo
- chọn font
summary: 'Pair at most two families by role: one for display, one for text/UI; mono for data and labels.'
summary_vi: 'Ghép tối đa hai họ font theo vai trò: một cho tiêu đề, một cho chữ/UI; mono cho số liệu và nhãn.'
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
- typography
- brand
use_when:
- chọn font cho brand/landing
avoid_when:
- 'app native: ưu tiên font hệ thống'
related:
- fnd.type-scale
- fnd.vietnamese-typography
- sty.editorial
- sty.swiss
anti_patterns:
- anti.low-contrast-text
tokens:
- font.family.sans
- font.family.display
- font.family.mono
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
scale:
- cặp: Grotesk + Mono
  ví dụ: Inter + JetBrains Mono
  hợp: SaaS, dev tool, dark tech
- cặp: Serif display + Sans
  ví dụ: Source Serif 4 / Noto Serif + Inter
  hợp: editorial, lifestyle, cao cấp
- cặp: Một họ nhiều weight
  ví dụ: Be Vietnam Pro 400/500/700
  hợp: app, fintech, chính phủ
- cặp: Rounded + Sans
  ví dụ: Nunito + Inter
  hợp: giáo dục trẻ em, playful
rules:
- kiểm đủ dấu tiếng Việt trước khi chọn (ế, ữ, ợ…)
- giới hạn 3–4 file font, dùng variable font
- 'font-display: swap + fallback metric gần (size-adjust)'
token_group: font.family
checklist:
- Đủ dấu tiếng Việt
- ≤ 2 họ font
- Có fallback
---

# Font Pairing · Ghép cặp font

## Tổng quan

Ghép tối đa hai họ font theo vai trò: một cho tiêu đề, một cho chữ/UI; mono cho số liệu và nhãn.

## Khi nào dùng / không dùng

**Dùng khi**

- chọn font cho brand/landing

**Không dùng khi**

- app native: ưu tiên font hệ thống

## Giải phẫu & biến thể

| cặp | ví dụ | hợp |
|---|---|---|
| Grotesk + Mono | Inter + JetBrains Mono | SaaS, dev tool, dark tech |
| Serif display + Sans | Source Serif 4 / Noto Serif + Inter | editorial, lifestyle, cao cấp |
| Một họ nhiều weight | Be Vietnam Pro 400/500/700 | app, fintech, chính phủ |
| Rounded + Sans | Nunito + Inter | giáo dục trẻ em, playful |

**Luật:**
- kiểm đủ dấu tiếng Việt trước khi chọn (ế, ữ, ợ…)
- giới hạn 3–4 file font, dùng variable font
- font-display: swap + fallback metric gần (size-adjust)

**Nhóm token:** `font.family`

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Đủ dấu tiếng Việt
- [ ] ≤ 2 họ font
- [ ] Có fallback

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.font-pairing --all`.
