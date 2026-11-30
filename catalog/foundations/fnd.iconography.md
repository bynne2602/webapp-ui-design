---
id: fnd.iconography
kind: foundation
name: Iconography
name_vi: Hệ icon
aliases:
- icons
- icon set
- biểu tượng
summary: One icon family, consistent stroke and grid (20/24px), always paired with text for non-universal meanings.
summary_vi: Một họ icon, nét và lưới nhất quán (20/24px), luôn kèm chữ khi nghĩa không phổ quát.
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
- icon
- visual
use_when:
- mọi giao diện
avoid_when:
- icon tự chế cho khái niệm trừu tượng không có nhãn
related:
- cmp.icon-button
- cmp.tab-bar
- fnd.illustration
anti_patterns:
- anti.unlabeled-icon-button
tokens:
- size.icon
platform_overrides:
  ios:
    notes:
    - SF Symbols theo weight của chữ đi kèm
  android:
    notes:
    - Material Symbols (outlined/rounded/sharp)
  windows:
    notes:
    - Segoe Fluent Icons
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Icons
  url: https://m3.material.io/styles/icons/overview
  type: guideline
  accessed: '2026-11-28'
  note: Trang icon của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
scale:
  kích thước: 16 (inline), 20 (UI dày), 24 (mặc định), 32+ (minh họa)
  nét: 1.5–2px, bo đầu nét theo brand
  họ mở nguồn: Lucide, Phosphor, Material Symbols, Tabler
rules:
- 'iOS: SF Symbols; Android: Material Symbols; Windows: Segoe Fluent Icons'
- icon trang trí aria-hidden; icon độc lập có nhãn
- căn quang học với chữ (vertical-align, optical size)
token_group: size.icon
checklist:
- Một họ icon
- Có nhãn
---

# Iconography · Hệ icon

## Tổng quan

Một họ icon, nét và lưới nhất quán (20/24px), luôn kèm chữ khi nghĩa không phổ quát.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi giao diện

**Không dùng khi**

- icon tự chế cho khái niệm trừu tượng không có nhãn

## Giải phẫu & biến thể

- kích thước: 16 (inline), 20 (UI dày), 24 (mặc định), 32+ (minh họa)
- nét: 1.5–2px, bo đầu nét theo brand
- họ mở nguồn: Lucide, Phosphor, Material Symbols, Tabler

**Luật:**
- iOS: SF Symbols; Android: Material Symbols; Windows: Segoe Fluent Icons
- icon trang trí aria-hidden; icon độc lập có nhãn
- căn quang học với chữ (vertical-align, optical size)

**Nhóm token:** `size.icon`

## Theo nền tảng

- **iOS / iPadOS**: SF Symbols theo weight của chữ đi kèm
- **Android**: Material Symbols (outlined/rounded/sharp)
- **Windows**: Segoe Fluent Icons

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Một họ icon
- [ ] Có nhãn

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.iconography --all`.
