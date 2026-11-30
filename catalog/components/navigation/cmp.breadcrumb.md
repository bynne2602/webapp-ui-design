---
id: cmp.breadcrumb
kind: component
name: Breadcrumb
name_vi: Đường dẫn phân cấp
aliases:
- breadcrumbs
- crumb
- đường dẫn
summary: Shows the current location in a hierarchy and lets users jump up levels.
summary_vi: Cho biết vị trí hiện tại trong cấu trúc phân cấp và nhảy lên cấp trên.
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
- web
- windows
- macos
form_factors:
- tablet
- desktop
input_modes:
- pointer
- keyboard
- touch
themes:
- light
- dark
- high-contrast
tags:
- navigation
- hierarchy
use_when:
- cấu trúc ≥ 3 cấp (danh mục sản phẩm, file, admin)
avoid_when:
- app phẳng 1–2 cấp
- mobile native (dùng back)
related:
- cmp.top-app-bar
- lay.admin-panel
- lay.product-detail
anti_patterns:
- anti.hamburger-on-desktop
tokens:
- color.text.muted
- font.size.sm
form_factor_overrides:
  tablet:
    notes:
    - rút gọn thành “← Cấp cha”
a11y:
- <nav aria-label="Breadcrumb"> + <ol>
- mục cuối aria-current=page
- dấu phân cách aria-hidden
references:
- ref-000003
- ref-000010
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WAI-ARIA APG — Breadcrumb Pattern
  url: https://www.w3.org/WAI/ARIA/apg/patterns/breadcrumb/
  type: spec
  accessed: '2026-11-28'
  note: Nằm trong nav có nhãn; trang hiện tại aria-current="page".
maintainers:
- '@bynne2602'
anatomy:
- các link cấp trên
- dấu phân cách
- mục hiện tại (không phải link)
- overflow “…”
variants:
- đầy đủ
- rút gọn giữa (…)
- chỉ cấp cha (mobile web)
states:
- default
- hover
- focus-visible
behavior:
  role: navigation aria-label=Breadcrumb
  keyboard:
  - Tab giữa link
native_equivalent:
  windows: BreadcrumbBar
  macos: path control
checklist:
- Mục cuối không là link
- Rút gọn khi hẹp
implementations:
  html-css: '<nav aria-label="Đường dẫn"><ol class="crumbs"><li><a href="/">Trang chủ</a></li><li><a href="/giay">Giày</a></li><li><a aria-current="page">Giày chạy bộ</a></li></ol></nav>

    <style>.crumbs{display:flex;flex-wrap:wrap;gap:var(--space-2);list-style:none;margin:0;padding:0;font-size:var(--font-size-sm)}

    .crumbs li+li::before{content:"/";margin-inline-end:var(--space-2);color:var(--color-text-muted)}.crumbs a{color:var(--color-text-link)}.crumbs [aria-current]{color:var(--color-text-default);text-decoration:none}</style>'
---

# Breadcrumb · Đường dẫn phân cấp

## Tổng quan

Cho biết vị trí hiện tại trong cấu trúc phân cấp và nhảy lên cấp trên.

## Khi nào dùng / không dùng

**Dùng khi**

- cấu trúc ≥ 3 cấp (danh mục sản phẩm, file, admin)

**Không dùng khi**

- app phẳng 1–2 cấp
- mobile native (dùng back)

## Giải phẫu & biến thể

**Giải phẫu:** các link cấp trên · dấu phân cách · mục hiện tại (không phải link) · overflow “…”

**Biến thể:**
- đầy đủ
- rút gọn giữa (…)
- chỉ cấp cha (mobile web)

**Hành vi:** role `navigation aria-label=Breadcrumb`. Bàn phím: Tab giữa link

## Theo nền tảng

- **tablet**: rút gọn thành “← Cấp cha”

**Tương đương native:** windows: `BreadcrumbBar`; macos: `path control`

## Trạng thái

- `default`
- `hover`
- `focus-visible`

## Accessibility

- <nav aria-label="Breadcrumb"> + <ol>
- mục cuối aria-current=page
- dấu phân cách aria-hidden

## Code mẫu

**html-css**

```html
<nav aria-label="Đường dẫn"><ol class="crumbs"><li><a href="/">Trang chủ</a></li><li><a href="/giay">Giày</a></li><li><a aria-current="page">Giày chạy bộ</a></li></ol></nav>
<style>.crumbs{display:flex;flex-wrap:wrap;gap:var(--space-2);list-style:none;margin:0;padding:0;font-size:var(--font-size-sm)}
.crumbs li+li::before{content:"/";margin-inline-end:var(--space-2);color:var(--color-text-muted)}.crumbs a{color:var(--color-text-link)}.crumbs [aria-current]{color:var(--color-text-default);text-decoration:none}</style>
```

## Checklist

- [ ] Mục cuối không là link
- [ ] Rút gọn khi hẹp

## Reference tiêu biểu

- `ref-000003` — Notebook — app shell docs (sidebar + mục lục)
- `ref-000010` — Navbar, menu & footer
