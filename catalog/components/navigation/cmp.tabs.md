---
id: cmp.tabs
kind: component
name: Tabs
name_vi: Thẻ tab
aliases:
- tab
- tab strip
- tab view
- top tabs
summary: Switch between peer views of the same context without leaving the page.
summary_vi: Chuyển giữa các view ngang hàng trong cùng một ngữ cảnh mà không rời trang.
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
- navigation
- content
- core
use_when:
- 2–7 nhóm nội dung cùng cấp (Tổng quan / Hoạt động / Cài đặt)
avoid_when:
- các bước tuần tự → stepper
- nội dung cần so sánh cùng lúc
related:
- cmp.segmented-control
- cmp.tab-bar
- cmp.accordion
anti_patterns:
- anti.color-only-status
tokens:
- color.action.primary
- border.width.thick
platform_overrides:
  ios:
    notes:
    - tabs trong nội dung trên iOS thường là segmented control
  android:
    notes:
    - vuốt ngang giữa tab nếu nội dung không có thao tác ngang khác
a11y:
- theo mẫu ARIA Tabs (APG)
- 'indicator không chỉ bằng màu: gạch chân/nền'
references:
- ref-000010
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WAI-ARIA APG — Tabs Pattern
  url: https://www.w3.org/WAI/ARIA/apg/patterns/tabs/
  type: spec
  accessed: '2026-11-28'
  note: tablist/tab/tabpanel, aria-selected, mũi tên chuyển tab.
maintainers:
- '@bynne2602'
anatomy:
- tab list
- tab (label, icon, badge)
- active indicator
- tab panel
variants:
- primary (dưới app bar)
- secondary
- scrollable
- pill/segmented look
states:
- default
- hover
- focus-visible
- selected
- disabled
behavior:
  role: tablist / tab / tabpanel
  keyboard:
  - ←/→ chuyển tab
  - Home/End
  - Tab vào panel
  focus: roving tabindex trong tablist
native_equivalent:
  ios: Picker(.segmented) trong màn; TabView cho cấp app
  android: PrimaryTabRow / ScrollableTabRow
  windows: TabView / Pivot
  macos: TabView
checklist:
- Label ngắn
- Giữ tab đã chọn trong URL (web)
- Có focus ring
implementations:
  html-css: '<div role="tablist" aria-label="Thông tin sản phẩm"><button role="tab" id="t1" aria-selected="true" aria-controls="p1">Mô tả</button><button role="tab" id="t2" aria-selected="false" aria-controls="p2" tabindex="-1">Thông số</button></div>

    <div role="tabpanel" id="p1" aria-labelledby="t1">…</div><div role="tabpanel" id="p2" aria-labelledby="t2" hidden>…</div>

    <script>/* ←/→ đổi tab, Home/End về đầu/cuối; chỉ tab đang chọn có tabindex=0 (theo WAI-ARIA APG) */</script>'
---

# Tabs · Thẻ tab

## Tổng quan

Chuyển giữa các view ngang hàng trong cùng một ngữ cảnh mà không rời trang.

## Khi nào dùng / không dùng

**Dùng khi**

- 2–7 nhóm nội dung cùng cấp (Tổng quan / Hoạt động / Cài đặt)

**Không dùng khi**

- các bước tuần tự → stepper
- nội dung cần so sánh cùng lúc

## Giải phẫu & biến thể

**Giải phẫu:** tab list · tab (label, icon, badge) · active indicator · tab panel

**Biến thể:**
- primary (dưới app bar)
- secondary
- scrollable
- pill/segmented look

**Hành vi:** role `tablist / tab / tabpanel`. Bàn phím: ←/→ chuyển tab; Home/End; Tab vào panel. Focus: roving tabindex trong tablist

## Theo nền tảng

- **iOS / iPadOS**: tabs trong nội dung trên iOS thường là segmented control
- **Android**: vuốt ngang giữa tab nếu nội dung không có thao tác ngang khác

**Tương đương native:** ios: `Picker(.segmented) trong màn; TabView cho cấp app`; android: `PrimaryTabRow / ScrollableTabRow`; windows: `TabView / Pivot`; macos: `TabView`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `selected`
- `disabled`

## Accessibility

- theo mẫu ARIA Tabs (APG)
- indicator không chỉ bằng màu: gạch chân/nền

## Code mẫu

**html-css**

```html
<div role="tablist" aria-label="Thông tin sản phẩm"><button role="tab" id="t1" aria-selected="true" aria-controls="p1">Mô tả</button><button role="tab" id="t2" aria-selected="false" aria-controls="p2" tabindex="-1">Thông số</button></div>
<div role="tabpanel" id="p1" aria-labelledby="t1">…</div><div role="tabpanel" id="p2" aria-labelledby="t2" hidden>…</div>
<script>/* ←/→ đổi tab, Home/End về đầu/cuối; chỉ tab đang chọn có tabindex=0 (theo WAI-ARIA APG) */</script>
```

## Checklist

- [ ] Label ngắn
- [ ] Giữ tab đã chọn trong URL (web)
- [ ] Có focus ring

## Reference tiêu biểu

- `ref-000010` — Navbar, menu & footer
