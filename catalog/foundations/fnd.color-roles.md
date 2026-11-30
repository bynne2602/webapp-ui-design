---
id: fnd.color-roles
kind: foundation
name: Color Roles
name_vi: Vai trò màu
aliases:
- semantic colors
- color system
- màu ngữ nghĩa
summary: Name colors by role (bg, surface, text, border, action, status, focus, data), never by hue, in every component.
summary_vi: Đặt tên màu theo vai trò (nền, bề mặt, chữ, viền, hành động, trạng thái, focus, dữ liệu), không theo sắc màu.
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
- tokens
- core
use_when:
- bắt đầu mọi design system
avoid_when:
- —
related:
- fnd.color-contrast
- fnd.dark-mode
- fnd.data-viz-color
- sty.minimal
anti_patterns:
- anti.color-only-status
- anti.low-contrast-text
tokens:
- color.text.default
- color.action.primary
- color.status.danger
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Color roles
  url: https://m3.material.io/styles/color/roles
  type: guideline
  accessed: '2026-11-28'
  note: Trang vai trò màu của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
scale:
- role: bg.default / subtle / inverse
  dùng cho: nền trang
- role: surface.default / raised / sunken / overlay
  dùng cho: card, panel, menu, ô nhập
- role: text.default / muted / subtle / link / inverse
  dùng cho: chữ (muted vẫn ≥ 4.5:1)
- role: border.subtle / default / strong
  dùng cho: phân cách / viền control (strong ≥ 3:1)
- role: action.primary / secondary / danger + on-*
  dùng cho: nút, link hành động
- role: status.success / warning / danger / info (+ -bg, -text)
  dùng cho: thông báo, badge
- role: focus.ring
  dùng cho: vòng focus (≥ 3:1)
- role: data.1–6
  dùng cho: series biểu đồ
rules:
- component chỉ dùng token vai trò, không dùng primitive (color.blue.600)
- mỗi vai trò có cặp on-* đi kèm để đảm bảo contrast
- tối đa 1 màu nhấn nổi bật; còn lại trung tính
- màu trạng thái luôn kèm icon/chữ
token_group: color
checklist:
- Không có mã hex trong component
- Mỗi vai trò có cặp on-*
---

# Color Roles · Vai trò màu

## Tổng quan

Đặt tên màu theo vai trò (nền, bề mặt, chữ, viền, hành động, trạng thái, focus, dữ liệu), không theo sắc màu.

## Khi nào dùng / không dùng

**Dùng khi**

- bắt đầu mọi design system

**Không dùng khi**

- —

## Giải phẫu & biến thể

| role | dùng cho |
|---|---|
| bg.default / subtle / inverse | nền trang |
| surface.default / raised / sunken / overlay | card, panel, menu, ô nhập |
| text.default / muted / subtle / link / inverse | chữ (muted vẫn ≥ 4.5:1) |
| border.subtle / default / strong | phân cách / viền control (strong ≥ 3:1) |
| action.primary / secondary / danger + on-* | nút, link hành động |
| status.success / warning / danger / info (+ -bg, -text) | thông báo, badge |
| focus.ring | vòng focus (≥ 3:1) |
| data.1–6 | series biểu đồ |

**Luật:**
- component chỉ dùng token vai trò, không dùng primitive (color.blue.600)
- mỗi vai trò có cặp on-* đi kèm để đảm bảo contrast
- tối đa 1 màu nhấn nổi bật; còn lại trung tính
- màu trạng thái luôn kèm icon/chữ

**Nhóm token:** `color`

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Không có mã hex trong component
- [ ] Mỗi vai trò có cặp on-*

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.color-roles --all`.
