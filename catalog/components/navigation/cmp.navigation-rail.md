---
id: cmp.navigation-rail
kind: component
name: Navigation Rail
name_vi: Thanh điều hướng dọc hẹp
aliases:
- nav rail
- side rail
- rail
summary: Narrow vertical bar of 3–7 destinations for medium screens; sits beside content.
summary_vi: Thanh dọc hẹp chứa 3–7 điểm đến cho màn hình trung bình; nằm cạnh nội dung.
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
- android
- web
- windows
form_factors:
- tablet
- foldable
- desktop
input_modes:
- touch
- pointer
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- navigation
- tablet
- material
use_when:
- tablet/foldable mở rộng, cửa sổ 600–1200dp
- thay tab bar khi màn rộng hơn
avoid_when:
- phone dọc → cmp.tab-bar
- desktop nhiều mục cấp 2 → cmp.sidebar
related:
- cmp.tab-bar
- cmp.sidebar
- lay.tablet-split
- fnd.grid-12-col
anti_patterns:
- anti.hamburger-on-desktop
tokens:
- size.sidebar.collapsed
- color.action.primary
platform_overrides:
  android:
    notes:
    - 'canonical layout: rail ở cửa sổ medium (600–839dp), drawer cố định ở expanded'
  windows:
    notes:
    - NavigationView chế độ LeftCompact khi cửa sổ hẹp
a11y:
- label hiển thị hoặc tooltip + aria-label
- aria-current cho mục active
references:
- ref-000024
- ref-000027
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Navigation rail
  url: https://m3.material.io/components/navigation-rail/overview
  type: guideline
  accessed: '2026-11-28'
  note: Trang component navigation rail của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- container 80dp
- menu/FAB (tùy chọn) ở đầu
- 'item: icon + label'
- active indicator
variants:
- icon + label
- chỉ icon (có tooltip)
states:
- default
- hover
- focus-visible
- pressed
- selected
behavior:
  role: navigation
  keyboard:
  - ↑↓ giữa các mục
native_equivalent:
  android: NavigationRail
  windows: NavigationView (LeftCompact)
checklist:
- Đổi sang tab bar khi < 600dp
- Có label
---

# Navigation Rail · Thanh điều hướng dọc hẹp

## Tổng quan

Thanh dọc hẹp chứa 3–7 điểm đến cho màn hình trung bình; nằm cạnh nội dung.

## Khi nào dùng / không dùng

**Dùng khi**

- tablet/foldable mở rộng, cửa sổ 600–1200dp
- thay tab bar khi màn rộng hơn

**Không dùng khi**

- phone dọc → cmp.tab-bar
- desktop nhiều mục cấp 2 → cmp.sidebar

## Giải phẫu & biến thể

**Giải phẫu:** container 80dp · menu/FAB (tùy chọn) ở đầu · item: icon + label · active indicator

**Biến thể:**
- icon + label
- chỉ icon (có tooltip)

**Hành vi:** role `navigation`. Bàn phím: ↑↓ giữa các mục

## Theo nền tảng

- **Android**: canonical layout: rail ở cửa sổ medium (600–839dp), drawer cố định ở expanded
- **Windows**: NavigationView chế độ LeftCompact khi cửa sổ hẹp

**Tương đương native:** android: `NavigationRail`; windows: `NavigationView (LeftCompact)`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `pressed`
- `selected`

## Accessibility

- label hiển thị hoặc tooltip + aria-label
- aria-current cho mục active

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Đổi sang tab bar khi < 600dp
- [ ] Có label

## Reference tiêu biểu

- `ref-000024` — Material 3 — Navigation rail
- `ref-000027` — Windows — NavigationView
