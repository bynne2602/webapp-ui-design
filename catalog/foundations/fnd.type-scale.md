---
id: fnd.type-scale
kind: foundation
name: Type Scale
name_vi: Thang chữ
aliases:
- typography scale
- font sizes
- cỡ chữ
summary: A limited modular scale (12–72px + fluid display) with line-height and tracking tied to size.
summary_vi: Thang chữ giới hạn (12–72px + display co giãn), line-height và tracking gắn theo cỡ.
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
- tokens
- core
use_when:
- mọi giao diện
avoid_when:
- —
related:
- fnd.font-pairing
- fnd.vietnamese-typography
- a11y.text-scaling
- ux.visual-hierarchy
anti_patterns:
- anti.low-contrast-text
tokens:
- font.size
- font.line-height
- font.tracking
platform_overrides:
  ios:
    notes:
    - dùng Dynamic Type text styles (.body, .headline…) thay vì cỡ cố định
  android:
    notes:
    - Material type scale (bodyLarge 16sp…), dùng sp để theo cỡ chữ hệ thống
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Typography type scale
  url: https://m3.material.io/styles/typography/type-scale-tokens
  type: guideline
  accessed: '2026-11-28'
  note: Token thang chữ của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
scale:
- token: font.size.xs
  px: 12
  dùng: nhãn, chú thích
- token: sm
  px: 14
  dùng: UI dày, bảng
- token: md
  px: 16
  dùng: body (tối thiểu trên mobile)
- token: lg
  px: 18
  dùng: body marketing
- token: xl/2xl
  px: 20/24
  dùng: H4/H3
- token: 3xl/4xl
  px: 30/36
  dùng: H2
- token: 5xl–7xl
  px: 48–72
  dùng: H1
- token: display
  px: clamp(40,7vw,96)
  dùng: hero
rules:
- body ≥ 16px; dòng 45–75 ký tự
- chữ càng lớn line-height càng nhỏ (1.1 cho display, 1.5–1.65 cho body)
- chữ càng lớn tracking càng âm (−0.02 → −0.04em)
- tối đa 2 họ font, 3–4 weight
- app dày (dashboard) dùng 14px làm cỡ chính
token_group: font
checklist:
- ≤ 8 cỡ chữ dùng thật
- Body ≥ 16px mobile
- Hỗ trợ phóng chữ hệ thống
---

# Type Scale · Thang chữ

## Tổng quan

Thang chữ giới hạn (12–72px + display co giãn), line-height và tracking gắn theo cỡ.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi giao diện

**Không dùng khi**

- —

## Giải phẫu & biến thể

| token | px | dùng |
|---|---|---|
| font.size.xs | 12 | nhãn, chú thích |
| sm | 14 | UI dày, bảng |
| md | 16 | body (tối thiểu trên mobile) |
| lg | 18 | body marketing |
| xl/2xl | 20/24 | H4/H3 |
| 3xl/4xl | 30/36 | H2 |
| 5xl–7xl | 48–72 | H1 |
| display | clamp(40,7vw,96) | hero |

**Luật:**
- body ≥ 16px; dòng 45–75 ký tự
- chữ càng lớn line-height càng nhỏ (1.1 cho display, 1.5–1.65 cho body)
- chữ càng lớn tracking càng âm (−0.02 → −0.04em)
- tối đa 2 họ font, 3–4 weight
- app dày (dashboard) dùng 14px làm cỡ chính

**Nhóm token:** `font`

## Theo nền tảng

- **iOS / iPadOS**: dùng Dynamic Type text styles (.body, .headline…) thay vì cỡ cố định
- **Android**: Material type scale (bodyLarge 16sp…), dùng sp để theo cỡ chữ hệ thống

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] ≤ 8 cỡ chữ dùng thật
- [ ] Body ≥ 16px mobile
- [ ] Hỗ trợ phóng chữ hệ thống

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.type-scale --all`.
