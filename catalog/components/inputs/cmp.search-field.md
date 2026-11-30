---
id: cmp.search-field
kind: component
name: Search Field
name_vi: Ô tìm kiếm
aliases:
- search bar
- search box
- thanh tìm kiếm
summary: Query input with clear button, suggestions and recent searches.
summary_vi: Ô nhập truy vấn có nút xóa, gợi ý và lịch sử tìm kiếm.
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
- input
- search
- navigation
use_when:
- nội dung nhiều hơn mức duyệt bằng mắt
avoid_when:
- 'danh sách < 20 mục: lọc trực quan là đủ'
related:
- ptn.search-filter
- ptn.command-palette
- cmp.text-field
anti_patterns:
- anti.placeholder-as-label
tokens:
- radius.pill
- input.bg
platform_overrides:
  ios:
    notes:
    - search bar nằm trong navigation bar, ẩn khi cuộn; có nút Hủy
  android:
    notes:
    - Material 3 SearchBar dạng pill ở top, mở SearchView toàn màn
a11y:
- <search> hoặc role=search
- có label ẩn nếu không có label hiện
- số kết quả thông báo qua aria-live
references:
- ref-000003
- ref-000005
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: 'NN/g — Search: Visible and Simple'
  url: https://www.nngroup.com/articles/search-visible-and-simple/
  type: research
  accessed: '2026-11-28'
  note: Ô tìm kiếm rõ ở đầu trang; trang kết quả đầu phải đủ tốt.
maintainers:
- '@bynne2602'
anatomy:
- icon kính lúp
- input
- nút xóa
- nút hủy (iOS)
- danh sách gợi ý
- tìm gần đây
variants:
- inline
- expandable (icon → field)
- search bar toàn màn (mobile)
- command palette (xem ptn.command-palette)
states:
- default
- focus-visible
- loading
- empty
- error
behavior:
  role: searchbox trong landmark search
  keyboard:
  - / hoặc Ctrl+K để focus (web app)
  - ↑↓ chọn gợi ý
  - Esc xóa/đóng
native_equivalent:
  ios: .searchable()
  android: SearchBar / DockedSearchBar
  windows: AutoSuggestBox
  macos: .searchable() / NSSearchField
checklist:
- Có nút xóa
- Có trạng thái không có kết quả kèm gợi ý
implementations:
  html-css: '<form role="search" class="search"><label class="sr-only" for="q">Tìm sản phẩm</label><input id="q" type="search" name="q" autocomplete="off" placeholder="Tên, mã sản phẩm…"><button class="ui-btn ui-btn--primary">Tìm</button></form>

    <style>.search{display:flex;gap:var(--space-2)}.search input{flex:1;min-height:var(--size-target-touch);padding-inline:var(--space-3);border:var(--border-width-thin) solid var(--color-border-default);border-radius:var(--radius-md);background:var(--color-surface-default);color:var(--color-text-default)}</style>'
---

# Search Field · Ô tìm kiếm

## Tổng quan

Ô nhập truy vấn có nút xóa, gợi ý và lịch sử tìm kiếm.

## Khi nào dùng / không dùng

**Dùng khi**

- nội dung nhiều hơn mức duyệt bằng mắt

**Không dùng khi**

- danh sách < 20 mục: lọc trực quan là đủ

## Giải phẫu & biến thể

**Giải phẫu:** icon kính lúp · input · nút xóa · nút hủy (iOS) · danh sách gợi ý · tìm gần đây

**Biến thể:**
- inline
- expandable (icon → field)
- search bar toàn màn (mobile)
- command palette (xem ptn.command-palette)

**Hành vi:** role `searchbox trong landmark search`. Bàn phím: / hoặc Ctrl+K để focus (web app); ↑↓ chọn gợi ý; Esc xóa/đóng

## Theo nền tảng

- **iOS / iPadOS**: search bar nằm trong navigation bar, ẩn khi cuộn; có nút Hủy
- **Android**: Material 3 SearchBar dạng pill ở top, mở SearchView toàn màn

**Tương đương native:** ios: `.searchable()`; android: `SearchBar / DockedSearchBar`; windows: `AutoSuggestBox`; macos: `.searchable() / NSSearchField`

## Trạng thái

- `default`
- `focus-visible`
- `loading`
- `empty`
- `error`

## Accessibility

- <search> hoặc role=search
- có label ẩn nếu không có label hiện
- số kết quả thông báo qua aria-live

## Code mẫu

**html-css**

```html
<form role="search" class="search"><label class="sr-only" for="q">Tìm sản phẩm</label><input id="q" type="search" name="q" autocomplete="off" placeholder="Tên, mã sản phẩm…"><button class="ui-btn ui-btn--primary">Tìm</button></form>
<style>.search{display:flex;gap:var(--space-2)}.search input{flex:1;min-height:var(--size-target-touch);padding-inline:var(--space-3);border:var(--border-width-thin) solid var(--color-border-default);border-radius:var(--radius-md);background:var(--color-surface-default);color:var(--color-text-default)}</style>
```

## Checklist

- [ ] Có nút xóa
- [ ] Có trạng thái không có kết quả kèm gợi ý

## Reference tiêu biểu

- `ref-000003` — Notebook — app shell docs (sidebar + mục lục)
- `ref-000005` — Nhịp — dashboard: sidebar, KPI, sparkline
