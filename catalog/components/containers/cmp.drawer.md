---
id: cmp.drawer
kind: component
name: Drawer
name_vi: Ngăn kéo điều hướng
aliases:
- navigation drawer
- off-canvas
- side panel
- hamburger menu
summary: Panel sliding from the edge containing navigation or secondary content; modal on small screens.
summary_vi: Bảng trượt từ cạnh chứa điều hướng hoặc nội dung phụ; dạng modal trên màn nhỏ.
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
- any
form_factors:
- any
input_modes:
- touch
- pointer
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- container
- navigation
- overlay
use_when:
- mobile web có > 5 mục điều hướng phụ
- bảng chi tiết bên phải (side sheet) trong web app
avoid_when:
- điều hướng chính của app mobile → cmp.tab-bar
- desktop → cmp.sidebar cố định
related:
- cmp.sidebar
- cmp.sheet
- cmp.tab-bar
anti_patterns:
- anti.hamburger-on-desktop
- anti.hamburger-hides-primary-nav
tokens:
- dialog.scrim
- size.sidebar.expanded
platform_overrides:
  android:
    notes:
    - drawer cho đích phụ; mở bằng nút menu hoặc vuốt từ mép (xung đột back gesture — ưu tiên nút)
  ios:
    notes:
    - không phải quy ước iOS; dùng tab bar + màn More
a11y:
- nút mở có aria-expanded + aria-controls
- đóng trả focus về nút
references:
- ref-000004
- ref-000009
- ref-000103
sources:
- title: NN/g — Accidental Overlay Dismissal
  url: https://www.nngroup.com/articles/accidental-overlay-dismissal/
  type: research
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- scrim
- panel
- header
- nav items
- footer
variants:
- modal
- standard (đẩy nội dung)
- side sheet phải (chi tiết)
states:
- open
- closed
behavior:
  role: dialog (modal) chứa nav
  keyboard:
  - Esc đóng
  - bẫy focus khi modal
native_equivalent:
  android: ModalNavigationDrawer
  windows: NavigationView (LeftMinimal)
checklist:
- Không giấu điều hướng chính
- Esc đóng
- Back của trình duyệt đóng drawer
implementations:
  kit: '<dialog class="ui-dialog ui-dialog--drawer" id="drawer" aria-labelledby="drawer-h" data-light-dismiss="" data-back-closes=""> <div class="ui-dialog__body"><div class="row" style="justify-content:space-between"><h2 id="drawer-h">Giỏ hàng (2)</h2><button class="ui-btn ui-btn--ghost ui-btn--icon" data-ui-close="" aria-label="Đóng giỏ hàng"><svg class="ui-icon" aria-hidden="true"><use href="#i-close"></use></svg></button></div> <div class="file"><span style="width:64px"><svg viewBox="0 0 400 500" role="img" aria-label="Bàn trà gỗ sồi" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><rect x="60" y="160" width="280" height="230" rx="6" fill="var(--color-surface-raised)"></rect><rect x="90" y="200" width="100" height="140" fill="var(--color-data-1)"></rect><rect x="210" y="200" width="100" height="70" fill="var(--color-data-2)"></rect><path d="M40 170 L200 70 L360 170Z" fill="var(--color-data-5)"></path></svg></span><span style="flex:1">Bàn
    trà gỗ sồi<small>80 × 50 cm · SL 1</small></span><strong>3.490.000 ₫</strong></div> <div class="file"><span style="width:64px"><svg viewBox="0 0 400 500" role="img" aria-label="Đèn sàn mây" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><rect x="150" y="120" width="100" height="260" rx="50" fill="var(--color-data-4)"></rect><rect x="80" y="200" width="70" height="180" rx="35" fill="var(--color-data-6)"></rect><rect x="250" y="230" width="70" height="150" rx="35" fill="var(--color-data-1)"></rect></svg></span><span style="flex:1">Đèn sàn mây<small>Cao 150 cm · SL 1</small></span><strong>1.250.000 ₫</strong></div> <p class="row" style="justify-content:space-between"><span>Tạm tính</span><strong>4.740.000 ₫</strong></p> <p class="lede" style="margin:0;font-size:var(--font-size-sm)">Phí giao hàng và lắp đặt: miễn phí nội thành TP.HCM.</p> <button class="ui-btn ui-btn--primary ui-btn--lg">Thanh toán</button></div> </dialog>'
---

# Drawer · Ngăn kéo điều hướng

## Tổng quan

Bảng trượt từ cạnh chứa điều hướng hoặc nội dung phụ; dạng modal trên màn nhỏ.

## Khi nào dùng / không dùng

**Dùng khi**

- mobile web có > 5 mục điều hướng phụ
- bảng chi tiết bên phải (side sheet) trong web app

**Không dùng khi**

- điều hướng chính của app mobile → cmp.tab-bar
- desktop → cmp.sidebar cố định

## Giải phẫu & biến thể

**Giải phẫu:** scrim · panel · header · nav items · footer

**Biến thể:**
- modal
- standard (đẩy nội dung)
- side sheet phải (chi tiết)

**Hành vi:** role `dialog (modal) chứa nav`. Bàn phím: Esc đóng; bẫy focus khi modal

## Theo nền tảng

- **Android**: drawer cho đích phụ; mở bằng nút menu hoặc vuốt từ mép (xung đột back gesture — ưu tiên nút)
- **iOS / iPadOS**: không phải quy ước iOS; dùng tab bar + màn More

**Tương đương native:** android: `ModalNavigationDrawer`; windows: `NavigationView (LeftMinimal)`

## Trạng thái

- `open`
- `closed`

## Accessibility

- nút mở có aria-expanded + aria-controls
- đóng trả focus về nút

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<dialog class="ui-dialog ui-dialog--drawer" id="drawer" aria-labelledby="drawer-h" data-light-dismiss="" data-back-closes=""> <div class="ui-dialog__body"><div class="row" style="justify-content:space-between"><h2 id="drawer-h">Giỏ hàng (2)</h2><button class="ui-btn ui-btn--ghost ui-btn--icon" data-ui-close="" aria-label="Đóng giỏ hàng"><svg class="ui-icon" aria-hidden="true"><use href="#i-close"></use></svg></button></div> <div class="file"><span style="width:64px"><svg viewBox="0 0 400 500" role="img" aria-label="Bàn trà gỗ sồi" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><rect x="60" y="160" width="280" height="230" rx="6" fill="var(--color-surface-raised)"></rect><rect x="90" y="200" width="100" height="140" fill="var(--color-data-1)"></rect><rect x="210" y="200" width="100" height="70" fill="var(--color-data-2)"></rect><path d="M40 170 L200 70 L360 170Z" fill="var(--color-data-5)"></path></svg></span><span style="flex:1">Bàn trà gỗ sồi<small>80 × 50 cm · SL 1</small></span><strong>3.490.000 ₫</strong></div> <div class="file"><span style="width:64px"><svg viewBox="0 0 400 500" role="img" aria-label="Đèn sàn mây" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><rect x="150" y="120" width="100" height="260" rx="50" fill="var(--color-data-4)"></rect><rect x="80" y="200" width="70" height="180" rx="35" fill="var(--color-data-6)"></rect><rect x="250" y="230" width="70" height="150" rx="35" fill="var(--color-data-1)"></rect></svg></span><span style="flex:1">Đèn sàn mây<small>Cao 150 cm · SL 1</small></span><strong>1.250.000 ₫</strong></div> <p class="row" style="justify-content:space-between"><span>Tạm tính</span><strong>4.740.000 ₫</strong></p> <p class="lede" style="margin:0;font-size:var(--font-size-sm)">Phí giao hàng và lắp đặt: miễn phí nội thành TP.HCM.</p> <button class="ui-btn ui-btn--primary ui-btn--lg">Thanh toán</button></div> </dialog>
```

## Checklist

- [ ] Không giấu điều hướng chính
- [ ] Esc đóng
- [ ] Back của trình duyệt đóng drawer

## Reference tiêu biểu

- `ref-000004` — Notebook — app shell docs, mobile
- `ref-000009` — Overlay: context menu, command palette
- `ref-000103` — Macy's — giỏ hàng overlay một phần, dễ nhận biết (ví dụ tốt)
