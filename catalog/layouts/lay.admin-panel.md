---
id: lay.admin-panel
kind: layout
name: Admin Panel
name_vi: Trang quản trị
aliases:
- back office
- cms admin
- crud
- quản trị
summary: 'CRUD-centric layout: list (table with filters) → detail/edit form, with breadcrumbs and bulk actions.'
summary_vi: 'Bố cục xoay quanh CRUD: danh sách (bảng + bộ lọc) → trang chi tiết/sửa, có breadcrumb và thao tác hàng loạt.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- web-app
platforms:
- web
form_factors:
- desktop
- tablet
industries:
- saas
- ecommerce
- any
themes:
- light
- dark
density:
- compact
tags:
- web-app
- data
- admin
- layout
use_when:
- quản lý đơn, sản phẩm, người dùng, nội dung
avoid_when:
- người dùng cuối không chuyên
related:
- cmp.data-table
- cmp.breadcrumb
- ptn.search-filter
- ptn.form-validation
- lay.saas-dashboard
anti_patterns:
- anti.infinite-spinner
- anti.disabled-button-no-reason
references:
- ref-000003
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: 'NN/g — Dashboards: Making Charts Easier to Understand'
  url: https://www.nngroup.com/articles/dashboards-preattentive/
  type: research
  accessed: '2026-11-28'
  note: Ưu tiên cột/đường (vị trí, độ dài); tránh tròn, 3D, đồng hồ.
maintainers:
- '@bynne2602'
regions:
- sidebar
- topbar
- breadcrumb
- toolbar
- main
- inspector
grid:
  columns: 240px 1fr
  rows: 56px auto 1fr
  areas:
  - sidebar topbar
  - sidebar breadcrumb
  - sidebar main
breakpoints:
  desktop: '≥ 1024: đầy đủ'
  tablet: sidebar overlay
content_priority:
- bảng + bộ lọc
- hành động hàng loạt
- chi tiết
scroll_behavior: header bảng sticky; form chi tiết có thanh Lưu dính đáy
checklist:
- Lọc lưu trong URL
- Bulk action có Hoàn tác
- Form có cảnh báo khi rời trang chưa lưu
---

# Admin Panel · Trang quản trị

## Tổng quan

Bố cục xoay quanh CRUD: danh sách (bảng + bộ lọc) → trang chi tiết/sửa, có breadcrumb và thao tác hàng loạt.

## Khi nào dùng / không dùng

**Dùng khi**

- quản lý đơn, sản phẩm, người dùng, nội dung

**Không dùng khi**

- người dùng cuối không chuyên

## Giải phẫu & biến thể

**Vùng:** sidebar · topbar · breadcrumb · toolbar · main · inspector

**Lưới:** columns: 240px 1fr; rows: 56px auto 1fr

**Breakpoint:** desktop: ≥ 1024: đầy đủ; tablet: sidebar overlay

**Ưu tiên nội dung:** bảng + bộ lọc > hành động hàng loạt > chi tiết

**Cuộn:** header bảng sticky; form chi tiết có thanh Lưu dính đáy

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Lọc lưu trong URL
- [ ] Bulk action có Hoàn tác
- [ ] Form có cảnh báo khi rời trang chưa lưu

## Reference tiêu biểu

- `ref-000003` — Notebook — app shell docs (sidebar + mục lục)
