---
id: cmp.data-table
kind: component
name: Data Table
name_vi: Bảng dữ liệu
aliases:
- table
- grid
- datagrid
- bảng
summary: Rows × columns of comparable records with sort, filter, selection, pagination and bulk actions.
summary_vi: Bảng hàng × cột các bản ghi so sánh được, có sắp xếp, lọc, chọn, phân trang và thao tác hàng loạt.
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
- linux
- any
form_factors:
- tablet
- desktop
input_modes:
- touch
- pointer
- keyboard
industries:
- saas
- fintech
- productivity
- any
themes:
- light
- dark
- high-contrast
density:
- compact
- comfortable
tags:
- data
- dashboard
- web-app
- core
use_when:
- so sánh nhiều thuộc tính giữa nhiều bản ghi
- quản trị đơn hàng, giao dịch, người dùng
avoid_when:
- phone → chuyển thành cmp.list/card
- < 3 cột → list
related:
- cmp.pagination
- ptn.search-filter
- ptn.empty-state
- cmp.checkbox
- lay.admin-panel
- fnd.vietnamese-typography
anti_patterns:
- anti.infinite-spinner
- anti.color-only-status
tokens:
- space.3
- font.size.sm
- color.border.subtle
form_factor_overrides:
  tablet:
    notes:
    - ẩn bớt cột phụ, cho cuộn ngang với cột đầu sticky
a11y:
- <th scope> cho header
- sort có aria-sort
- bulk bar thông báo số đã chọn
references:
- ref-000005
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: W3C WAI — Tables Tutorial
  url: https://www.w3.org/WAI/tutorials/tables/
  type: spec
  accessed: '2026-11-28'
  note: th cho tiêu đề, scope/headers cho bảng phức tạp.
maintainers:
- '@bynne2602'
anatomy:
- toolbar (tìm, lọc, cột, xuất)
- header (sort)
- row
- cell
- checkbox chọn
- bulk action bar
- pagination
- empty/error state
variants:
- compact 32–36px
- comfortable 48px
- sticky header + cột đầu
- expandable row
- editable cell
states:
- default
- hover
- focus-visible
- selected
- loading
- empty
- error
behavior:
  role: table (đọc) / grid (điều hướng ô bằng phím)
  keyboard:
  - 'grid: mũi tên giữa ô, Enter sửa, Space chọn hàng'
content_rules:
- 'số căn phải, dùng font-variant-numeric: tabular-nums'
- 'tiền VND: 1.250.000 ₫ (dấu chấm ngăn nghìn)'
- 'ngày: dd/MM/yyyy'
native_equivalent:
  macos: Table (SwiftUI) / NSTableView
  windows: DataGrid (Community Toolkit) / ListView có cột
checklist:
- Số căn phải tabular
- Có empty + error
- Header sticky
- Mobile có phương án thay thế
implementations:
  html-css: "<table class=\"tbl\">\n  <thead><tr><th scope=\"col\">Mã đơn</th><th scope=\"col\" aria-sort=\"descending\">Ngày</th><th scope=\"col\" class=\"num\">Tổng</th><th scope=\"col\">Trạng thái</th></tr></thead>\n  <tbody><tr><td>DH-1042</td><td>28/11/2026</td><td class=\"num\">1.250.000 ₫</td><td><span class=\"badge badge--success\">Đã giao</span></td></tr></tbody>\n</table>\n<style>.tbl{inline-size:100%;border-collapse:collapse;font-size:var(--font-size-sm)}.tbl th,.tbl td{padding:var(--space-3);border-bottom:1px solid var(--color-border-subtle);text-align:left}\n.tbl thead th{position:sticky;top:0;background:var(--color-surface-default);color:var(--color-text-muted);font-weight:var(--font-weight-medium)}\n.tbl .num{text-align:right;font-variant-numeric:tabular-nums}.tbl tbody tr:hover{background:var(--color-surface-sunken)}</style>"
---

# Data Table · Bảng dữ liệu

## Tổng quan

Bảng hàng × cột các bản ghi so sánh được, có sắp xếp, lọc, chọn, phân trang và thao tác hàng loạt.

## Khi nào dùng / không dùng

**Dùng khi**

- so sánh nhiều thuộc tính giữa nhiều bản ghi
- quản trị đơn hàng, giao dịch, người dùng

**Không dùng khi**

- phone → chuyển thành cmp.list/card
- < 3 cột → list

## Giải phẫu & biến thể

**Giải phẫu:** toolbar (tìm, lọc, cột, xuất) · header (sort) · row · cell · checkbox chọn · bulk action bar · pagination · empty/error state

**Biến thể:**
- compact 32–36px
- comfortable 48px
- sticky header + cột đầu
- expandable row
- editable cell

**Nội dung:**
- số căn phải, dùng font-variant-numeric: tabular-nums
- tiền VND: 1.250.000 ₫ (dấu chấm ngăn nghìn)
- ngày: dd/MM/yyyy

**Hành vi:** role `table (đọc) / grid (điều hướng ô bằng phím)`. Bàn phím: grid: mũi tên giữa ô, Enter sửa, Space chọn hàng

## Theo nền tảng

- **tablet**: ẩn bớt cột phụ, cho cuộn ngang với cột đầu sticky

**Tương đương native:** macos: `Table (SwiftUI) / NSTableView`; windows: `DataGrid (Community Toolkit) / ListView có cột`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `selected`
- `loading`
- `empty`
- `error`

## Accessibility

- <th scope> cho header
- sort có aria-sort
- bulk bar thông báo số đã chọn

## Code mẫu

**html-css**

```html
<table class="tbl">
  <thead><tr><th scope="col">Mã đơn</th><th scope="col" aria-sort="descending">Ngày</th><th scope="col" class="num">Tổng</th><th scope="col">Trạng thái</th></tr></thead>
  <tbody><tr><td>DH-1042</td><td>28/11/2026</td><td class="num">1.250.000 ₫</td><td><span class="badge badge--success">Đã giao</span></td></tr></tbody>
</table>
<style>.tbl{inline-size:100%;border-collapse:collapse;font-size:var(--font-size-sm)}.tbl th,.tbl td{padding:var(--space-3);border-bottom:1px solid var(--color-border-subtle);text-align:left}
.tbl thead th{position:sticky;top:0;background:var(--color-surface-default);color:var(--color-text-muted);font-weight:var(--font-weight-medium)}
.tbl .num{text-align:right;font-variant-numeric:tabular-nums}.tbl tbody tr:hover{background:var(--color-surface-sunken)}</style>
```

## Checklist

- [ ] Số căn phải tabular
- [ ] Có empty + error
- [ ] Header sticky
- [ ] Mobile có phương án thay thế

## Reference tiêu biểu

- `ref-000005` — Nhịp — dashboard: sidebar, KPI, sparkline
