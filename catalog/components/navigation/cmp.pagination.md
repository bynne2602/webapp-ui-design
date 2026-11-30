---
id: cmp.pagination
kind: component
name: Pagination
name_vi: Phân trang
aliases:
- pager
- page numbers
- phân trang
summary: Navigate a long result set page by page; keeps position addressable.
summary_vi: Điều hướng tập kết quả dài theo từng trang; vị trí có thể chia sẻ bằng URL.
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
- data
- web-app
use_when:
- bảng dữ liệu, kết quả tìm kiếm cần quay lại đúng vị trí
- SEO cho danh mục
avoid_when:
- feed giải trí → ptn.infinite-scroll
- mobile native → load more
related:
- cmp.data-table
- ptn.infinite-scroll
- ptn.search-filter
anti_patterns:
- anti.tiny-touch-target
tokens:
- size.control.sm
- radius.md
a11y:
- trang hiện tại aria-current=page
- nút có nhãn “Trang sau”
references:
- ref-000010
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: GOV.UK Design System — Pagination
  url: https://design-system.service.gov.uk/components/pagination/
  type: guideline
  accessed: '2026-11-28'
  note: Phân trang khi nội dung dài; không dùng cho form tuyến tính; tránh cuộn vô hạn vì khó cho bàn phím.
maintainers:
- '@bynne2602'
anatomy:
- nút trước/sau
- số trang
- … rút gọn
- chọn số dòng/trang
- tổng số kết quả
variants:
- đầy đủ
- compact (Trang 3/12)
- load more
states:
- default
- hover
- focus-visible
- selected
- disabled
behavior:
  role: navigation aria-label=Phân trang
  keyboard:
  - Tab giữa nút
checklist:
- Trang trong URL
- Hiện tổng số
- Nút đủ lớn trên mobile
implementations:
  html-css: '<nav aria-label="Phân trang"><ul class="pager"><li><a href="?p=1" rel="prev">Trước</a></li><li><a href="?p=1">1</a></li><li><a aria-current="page">2</a></li><li><a href="?p=3">3</a></li><li><a href="?p=3" rel="next">Sau</a></li></ul></nav>

    <style>.pager{display:flex;gap:var(--space-1);list-style:none;padding:0}.pager a{display:inline-grid;place-items:center;min-width:var(--size-target-touch);min-height:var(--size-target-touch);border-radius:var(--radius-md);color:var(--color-text-link)}

    .pager [aria-current]{background:var(--color-action-primary);color:var(--color-action-on-primary)}</style>'
native_equivalent:
  html-css: nav > ul (aria-current=page)
  note: app native thường dùng cuộn tải thêm, không phân trang
---

# Pagination · Phân trang

## Tổng quan

Điều hướng tập kết quả dài theo từng trang; vị trí có thể chia sẻ bằng URL.

## Khi nào dùng / không dùng

**Dùng khi**

- bảng dữ liệu, kết quả tìm kiếm cần quay lại đúng vị trí
- SEO cho danh mục

**Không dùng khi**

- feed giải trí → ptn.infinite-scroll
- mobile native → load more

## Giải phẫu & biến thể

**Giải phẫu:** nút trước/sau · số trang · … rút gọn · chọn số dòng/trang · tổng số kết quả

**Biến thể:**
- đầy đủ
- compact (Trang 3/12)
- load more

**Hành vi:** role `navigation aria-label=Phân trang`. Bàn phím: Tab giữa nút

## Theo nền tảng

**Tương đương native:** html-css: `nav > ul (aria-current=page)`; note: `app native thường dùng cuộn tải thêm, không phân trang`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `selected`
- `disabled`

## Accessibility

- trang hiện tại aria-current=page
- nút có nhãn “Trang sau”

## Code mẫu

**html-css**

```html
<nav aria-label="Phân trang"><ul class="pager"><li><a href="?p=1" rel="prev">Trước</a></li><li><a href="?p=1">1</a></li><li><a aria-current="page">2</a></li><li><a href="?p=3">3</a></li><li><a href="?p=3" rel="next">Sau</a></li></ul></nav>
<style>.pager{display:flex;gap:var(--space-1);list-style:none;padding:0}.pager a{display:inline-grid;place-items:center;min-width:var(--size-target-touch);min-height:var(--size-target-touch);border-radius:var(--radius-md);color:var(--color-text-link)}
.pager [aria-current]{background:var(--color-action-primary);color:var(--color-action-on-primary)}</style>
```

## Checklist

- [ ] Trang trong URL
- [ ] Hiện tổng số
- [ ] Nút đủ lớn trên mobile

## Reference tiêu biểu

- `ref-000010` — Navbar, menu & footer
