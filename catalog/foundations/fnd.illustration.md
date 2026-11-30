---
id: fnd.illustration
kind: foundation
name: Illustration
name_vi: Minh họa
aliases:
- illustrations
- spot illustration
- hình minh họa
summary: Consistent illustration style for empty states, onboarding and marketing; secondary to content.
summary_vi: Phong cách minh họa nhất quán cho trạng thái rỗng, onboarding và marketing; luôn phụ cho nội dung.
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
- illustration
- visual
- brand
use_when:
- empty state, onboarding, lỗi, marketing
avoid_when:
- dashboard dày, app tài chính cần nghiêm túc (dùng tiết chế)
related:
- ptn.empty-state
- fnd.imagery
- sty.claymorphism
- sty.playful
anti_patterns:
- anti.blank-screen-no-guidance
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
scale:
  spot: 64–160px trong empty state
  hero: tối đa 50% màn đầu
  màu: lấy từ token, 2–3 màu
rules:
- một phong cách (line, flat, 3D) cho cả sản phẩm
- SVG có thể đổi màu theo theme
- không chứa chữ quan trọng
token_group: color
checklist:
- Đổi màu theo theme
---

# Illustration · Minh họa

## Tổng quan

Phong cách minh họa nhất quán cho trạng thái rỗng, onboarding và marketing; luôn phụ cho nội dung.

## Khi nào dùng / không dùng

**Dùng khi**

- empty state, onboarding, lỗi, marketing

**Không dùng khi**

- dashboard dày, app tài chính cần nghiêm túc (dùng tiết chế)

## Giải phẫu & biến thể

- spot: 64–160px trong empty state
- hero: tối đa 50% màn đầu
- màu: lấy từ token, 2–3 màu

**Luật:**
- một phong cách (line, flat, 3D) cho cả sản phẩm
- SVG có thể đổi màu theo theme
- không chứa chữ quan trọng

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

- [ ] Đổi màu theo theme

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.illustration --all`.
