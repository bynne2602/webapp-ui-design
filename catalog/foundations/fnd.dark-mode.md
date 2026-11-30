---
id: fnd.dark-mode
kind: foundation
name: Dark Mode
name_vi: Chế độ tối
aliases:
- dark theme
- night mode
- giao diện tối
summary: 'A separate semantic mapping, not inverted colors: dark gray surfaces, elevation by lightness, desaturated accents.'
summary_vi: 'Một bộ ánh xạ semantic riêng, không phải đảo màu: bề mặt xám tối, độ cao thể hiện bằng độ sáng, màu nhấn giảm bão hòa.'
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
- color
- theme
- core
use_when:
- mọi app hiện đại; bắt buộc theo hệ thống (prefers-color-scheme)
avoid_when:
- —
related:
- fnd.color-roles
- fnd.elevation
- sty.dark-tech
anti_patterns:
- anti.low-contrast-text
tokens:
- color.bg.default
- color.surface.raised
platform_overrides:
  ios:
    notes:
    - dùng màu hệ thống động (label, systemBackground) hoặc asset có biến thể Any/Dark
  android:
    notes:
    - Material 3 dynamic color + darkColorScheme
  web:
    notes:
    - 'color-scheme: light dark; prefers-color-scheme + data-theme ghi đè'
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Apple HIG — Dark Mode
  url: https://developer.apple.com/design/human-interface-guidelines/dark-mode
  type: guideline
  accessed: '2026-11-28'
  note: Trang hướng dẫn chế độ tối của Apple (render bằng JS, đọc trên trình duyệt).
maintainers:
- '@bynne2602'
scale:
  bg: '#0b0d12 (không dùng #000 thuần trừ OLED/media)'
  surface: 'sáng dần theo độ cao: #12151c → #1a1e27'
  text: '#f1f5f9, muted #94a3b8'
  accent: dùng bậc 300–400 thay vì 600
rules:
- theo hệ thống mặc định, cho người dùng đổi tay
- bóng đổ yếu đi → dùng bề mặt sáng hơn để thể hiện độ cao
- ảnh/logo có phiên bản cho nền tối
- kiểm contrast riêng cho dark
token_group: color
checklist:
- Không đảo màu tự động
- Contrast đạt ở dark
---

# Dark Mode · Chế độ tối

## Tổng quan

Một bộ ánh xạ semantic riêng, không phải đảo màu: bề mặt xám tối, độ cao thể hiện bằng độ sáng, màu nhấn giảm bão hòa.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi app hiện đại; bắt buộc theo hệ thống (prefers-color-scheme)

**Không dùng khi**

- —

## Giải phẫu & biến thể

- bg: #0b0d12 (không dùng #000 thuần trừ OLED/media)
- surface: sáng dần theo độ cao: #12151c → #1a1e27
- text: #f1f5f9, muted #94a3b8
- accent: dùng bậc 300–400 thay vì 600

**Luật:**
- theo hệ thống mặc định, cho người dùng đổi tay
- bóng đổ yếu đi → dùng bề mặt sáng hơn để thể hiện độ cao
- ảnh/logo có phiên bản cho nền tối
- kiểm contrast riêng cho dark

**Nhóm token:** `color`

## Theo nền tảng

- **iOS / iPadOS**: dùng màu hệ thống động (label, systemBackground) hoặc asset có biến thể Any/Dark
- **Android**: Material 3 dynamic color + darkColorScheme
- **Web**: color-scheme: light dark; prefers-color-scheme + data-theme ghi đè

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Không đảo màu tự động
- [ ] Contrast đạt ở dark

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.dark-mode --all`.
