---
id: cmp.tab-bar
kind: component
name: Tab Bar
name_vi: Thanh tab dưới
aliases:
- bottom nav
- bottom navigation
- bottom tab bar
- navigation bar (Material)
- thanh điều hướng dưới
summary: Bottom bar with 3–5 top-level destinations on phones; always visible on root screens.
summary_vi: Thanh dưới cùng chứa 3–5 điểm đến cấp cao nhất trên điện thoại; luôn hiện ở các màn gốc.
status: stable
version: 1
updated: '2026-11-28'
surfaces:
- website
- web-app
- pwa
- native-app
- desktop-app
platforms:
- ios
- android
- web
form_factors:
- phone
- foldable
input_modes:
- touch
themes:
- light
- dark
- high-contrast
tags:
- navigation
- mobile
- core
use_when:
- app có 3–5 khu vực ngang hàng dùng thường xuyên
avoid_when:
- 2 đích → cmp.segmented-control hoặc tabs
- '> 5 đích → gộp bớt, thêm tab “Thêm”'
- tablet/desktop → cmp.navigation-rail hoặc cmp.sidebar
related:
- cmp.navigation-rail
- cmp.sidebar
- cmp.top-app-bar
- lay.feed
- plt.ios-hig
- plt.android-material3
anti_patterns:
- anti.hamburger-hides-primary-nav
- anti.color-only-status
tokens:
- tab-bar.height
- tab-bar.active
- size.target.touch
platform_overrides:
  ios:
    notes:
    - 3–5 tab, icon + label, mỗi tab giữ stack điều hướng riêng
    - không ẩn tab bar khi push trừ màn hình toàn màn (media, soạn thảo)
    form_factors:
      tablet:
        notes:
        - 'iPadOS: tab bar nổi ở đầu màn hình hoặc chuyển thành sidebar (TabView .sidebarAdaptable)'
  android:
    notes:
    - Material 3 NavigationBar cao 80dp, active indicator dạng pill
    - Back hệ thống từ tab không phải gốc → về tab gốc trước khi thoát
  web:
    notes:
    - 'mobile web/PWA: position fixed + padding-bottom env(safe-area-inset-bottom)'
form_factor_overrides:
  foldable:
    notes:
    - 'mở rộng > 600dp: chuyển sang cmp.navigation-rail'
a11y:
- mục active có aria-current=page hoặc aria-selected
- label luôn hiển thị (không chỉ icon)
- badge có text cho screen reader (“3 thông báo mới”)
references:
- ref-000019
- ref-000023
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Apple HIG — Tab bars
  url: https://developer.apple.com/design/human-interface-guidelines/tab-bars
  type: guideline
  accessed: '2026-11-28'
  note: Trang hướng dẫn tab bar của Apple (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- container (+ safe area)
- 'item: icon + label'
- active indicator
- badge
variants:
- icon + label (mặc định)
- label chỉ ở mục active (không khuyến khích)
states:
- default
- pressed
- selected
- focus-visible
behavior:
  role: tablist hoặc nav với aria-current
  keyboard:
  - Tab/mũi tên giữa các mục (web)
content_rules:
- 'label 1 từ, ≤ 12 ký tự (tiếng Việt: “Trang chủ”, “Ví”, “Tài khoản”)'
- icon chuẩn, không tự chế
native_equivalent:
  ios: TabView / UITabBar
  android: NavigationBar (Material 3)
  react-native: '@react-navigation/bottom-tabs'
checklist:
- 3–5 mục
- Có label
- Tôn trọng safe area
- Mỗi tab giữ lịch sử riêng
implementations:
  html-css: "<nav class=\"tabbar\" aria-label=\"Điều hướng chính\">\n  <a href=\"/\" aria-current=\"page\"><svg aria-hidden=\"true\"><use href=\"#i-home\"/></svg><span>Trang chủ</span></a>\n  <a href=\"/vi\"><svg aria-hidden=\"true\"><use href=\"#i-wallet\"/></svg><span>Ví</span></a>\n  <a href=\"/tai-khoan\"><svg aria-hidden=\"true\"><use href=\"#i-user\"/></svg><span>Tài khoản</span></a>\n</nav>\n<style>.tabbar{position:fixed;inset:auto 0 0;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;min-height:var(--tab-bar-height);\n  padding-bottom:env(safe-area-inset-bottom);background:var(--tab-bar-bg);border-top:1px solid var(--color-border-subtle)}\n.tabbar a{display:grid;place-items:center;gap:2px;min-height:var(--size-target-touch);color:var(--color-text-muted);font-size:var(--font-size-xs);text-decoration:none}\n.tabbar a[aria-current=page]{color:var(--tab-bar-active)}.tabbar svg{inline-size:24px;block-size:24px}</style>"
  swiftui: "TabView {\n    HomeView().tabItem { Label(\"Trang chủ\", systemImage: \"house\") }\n    WalletView().tabItem { Label(\"Ví\", systemImage: \"creditcard\") }\n    AccountView().tabItem { Label(\"Tài khoản\", systemImage: \"person\") }\n}"
  compose: "NavigationBar {\n    items.forEach { item ->\n        NavigationBarItem(selected = current == item, onClick = { navigate(item) },\n            icon = { Icon(item.icon, contentDescription = null) }, label = { Text(item.label) })\n    }\n}"
---

# Tab Bar · Thanh tab dưới

## Tổng quan

Thanh dưới cùng chứa 3–5 điểm đến cấp cao nhất trên điện thoại; luôn hiện ở các màn gốc.

## Khi nào dùng / không dùng

**Dùng khi**

- app có 3–5 khu vực ngang hàng dùng thường xuyên

**Không dùng khi**

- 2 đích → cmp.segmented-control hoặc tabs
- > 5 đích → gộp bớt, thêm tab “Thêm”
- tablet/desktop → cmp.navigation-rail hoặc cmp.sidebar

## Giải phẫu & biến thể

**Giải phẫu:** container (+ safe area) · item: icon + label · active indicator · badge

**Biến thể:**
- icon + label (mặc định)
- label chỉ ở mục active (không khuyến khích)

**Nội dung:**
- label 1 từ, ≤ 12 ký tự (tiếng Việt: “Trang chủ”, “Ví”, “Tài khoản”)
- icon chuẩn, không tự chế

**Hành vi:** role `tablist hoặc nav với aria-current`. Bàn phím: Tab/mũi tên giữa các mục (web)

## Theo nền tảng

- **iOS / iPadOS**: 3–5 tab, icon + label, mỗi tab giữ stack điều hướng riêng; không ẩn tab bar khi push trừ màn hình toàn màn (media, soạn thảo)
  - tablet: iPadOS: tab bar nổi ở đầu màn hình hoặc chuyển thành sidebar (TabView .sidebarAdaptable)
- **Android**: Material 3 NavigationBar cao 80dp, active indicator dạng pill; Back hệ thống từ tab không phải gốc → về tab gốc trước khi thoát
- **Web**: mobile web/PWA: position fixed + padding-bottom env(safe-area-inset-bottom)
- **foldable**: mở rộng > 600dp: chuyển sang cmp.navigation-rail

**Tương đương native:** ios: `TabView / UITabBar`; android: `NavigationBar (Material 3)`; react-native: `@react-navigation/bottom-tabs`

## Trạng thái

- `default`
- `pressed`
- `selected` — icon filled + màu nhấn + label; bấm lại tab đang chọn → cuộn lên đầu / về gốc stack
- `focus-visible`

## Accessibility

- mục active có aria-current=page hoặc aria-selected
- label luôn hiển thị (không chỉ icon)
- badge có text cho screen reader (“3 thông báo mới”)

## Code mẫu

**html-css**

```html
<nav class="tabbar" aria-label="Điều hướng chính">
  <a href="/" aria-current="page"><svg aria-hidden="true"><use href="#i-home"/></svg><span>Trang chủ</span></a>
  <a href="/vi"><svg aria-hidden="true"><use href="#i-wallet"/></svg><span>Ví</span></a>
  <a href="/tai-khoan"><svg aria-hidden="true"><use href="#i-user"/></svg><span>Tài khoản</span></a>
</nav>
<style>.tabbar{position:fixed;inset:auto 0 0;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;min-height:var(--tab-bar-height);
  padding-bottom:env(safe-area-inset-bottom);background:var(--tab-bar-bg);border-top:1px solid var(--color-border-subtle)}
.tabbar a{display:grid;place-items:center;gap:2px;min-height:var(--size-target-touch);color:var(--color-text-muted);font-size:var(--font-size-xs);text-decoration:none}
.tabbar a[aria-current=page]{color:var(--tab-bar-active)}.tabbar svg{inline-size:24px;block-size:24px}</style>
```

**swiftui**

```swift
TabView {
    HomeView().tabItem { Label("Trang chủ", systemImage: "house") }
    WalletView().tabItem { Label("Ví", systemImage: "creditcard") }
    AccountView().tabItem { Label("Tài khoản", systemImage: "person") }
}
```

**compose**

```kotlin
NavigationBar {
    items.forEach { item ->
        NavigationBarItem(selected = current == item, onClick = { navigate(item) },
            icon = { Icon(item.icon, contentDescription = null) }, label = { Text(item.label) })
    }
}
```

## Checklist

- [ ] 3–5 mục
- [ ] Có label
- [ ] Tôn trọng safe area
- [ ] Mỗi tab giữ lịch sử riêng

## Reference tiêu biểu

- `ref-000019` — Apple HIG — Tab bars
- `ref-000023` — Material 3 — Navigation bar
