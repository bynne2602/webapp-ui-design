---
id: cmp.fab
kind: component
name: Floating Action Button
name_vi: Nút hành động nổi
aliases:
- fab
- nút nổi
summary: Prominent floating button for the single most common creation action on a screen (Material).
summary_vi: Nút nổi nổi bật cho hành động tạo mới phổ biến nhất của màn hình (quy ước Material).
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
form_factors:
- phone
- tablet
- foldable
input_modes:
- touch
- pointer
themes:
- light
- dark
- high-contrast
tags:
- action
- mobile
- material
use_when:
- màn hình có một hành động tạo mới rõ ràng (soạn thư, thêm giao dịch)
avoid_when:
- 'iOS: không phải quy ước — đặt nút ở navigation bar/toolbar'
- hành động phá hủy hoặc phụ
- màn hình có nhiều hành động ngang hàng
related:
- cmp.button
- cmp.navigation-rail
- plt.android-material3
anti_patterns:
- anti.multiple-primary-cta
tokens:
- shadow.3
- radius.lg
- color.action.primary
platform_overrides:
  android:
    notes:
    - đặt góc dưới phải, cách mép 16dp, nằm trên bottom bar
    - extended FAB thu nhỏ thành FAB khi cuộn xuống
  web:
    notes:
    - chỉ dùng cho PWA/mobile web theo phong cách Material; desktop web dùng nút primary trong header
form_factor_overrides:
  tablet:
    notes:
    - có thể đặt trong navigation rail thay vì nổi
a11y:
- aria-label rõ (“Soạn thư mới”)
- 'không che nội dung cuối danh sách: thêm padding đáy'
references:
- ref-000025
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — FAB
  url: https://m3.material.io/components/floating-action-button/overview
  type: guideline
  accessed: '2026-11-28'
  note: Trang component FAB của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- container
- icon
- label (extended FAB)
variants:
- FAB
- small FAB
- large FAB
- extended FAB (icon + label)
states:
- default
- hover
- focus-visible
- pressed
- collapsed
- expanded
behavior:
  role: button
  keyboard:
  - Enter/Space
native_equivalent:
  android: FloatingActionButton / ExtendedFloatingActionButton
checklist:
- Chỉ 1 FAB mỗi màn
- Không dùng trên iOS native
- Không che nội dung cuối
---

# Floating Action Button · Nút hành động nổi

## Tổng quan

Nút nổi nổi bật cho hành động tạo mới phổ biến nhất của màn hình (quy ước Material).

## Khi nào dùng / không dùng

**Dùng khi**

- màn hình có một hành động tạo mới rõ ràng (soạn thư, thêm giao dịch)

**Không dùng khi**

- iOS: không phải quy ước — đặt nút ở navigation bar/toolbar
- hành động phá hủy hoặc phụ
- màn hình có nhiều hành động ngang hàng

## Giải phẫu & biến thể

**Giải phẫu:** container · icon · label (extended FAB)

**Biến thể:**
- FAB
- small FAB
- large FAB
- extended FAB (icon + label)

**Hành vi:** role `button`. Bàn phím: Enter/Space

## Theo nền tảng

- **Android**: đặt góc dưới phải, cách mép 16dp, nằm trên bottom bar; extended FAB thu nhỏ thành FAB khi cuộn xuống
- **Web**: chỉ dùng cho PWA/mobile web theo phong cách Material; desktop web dùng nút primary trong header
- **tablet**: có thể đặt trong navigation rail thay vì nổi

**Tương đương native:** android: `FloatingActionButton / ExtendedFloatingActionButton`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `pressed`
- `collapsed`
- `expanded`

## Accessibility

- aria-label rõ (“Soạn thư mới”)
- không che nội dung cuối danh sách: thêm padding đáy

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Chỉ 1 FAB mỗi màn
- [ ] Không dùng trên iOS native
- [ ] Không che nội dung cuối

## Reference tiêu biểu

- `ref-000025` — Material 3 — Floating action button
