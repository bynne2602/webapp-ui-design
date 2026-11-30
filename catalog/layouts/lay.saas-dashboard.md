---
id: lay.saas-dashboard
kind: layout
name: SaaS Dashboard
name_vi: Dashboard SaaS
aliases:
- dashboard
- analytics dashboard
- trang tổng quan
- overview
summary: Sidebar + top bar shell with KPI row, primary chart, secondary widgets and a detail table.
summary_vi: Khung sidebar + thanh trên, hàng KPI, biểu đồ chính, widget phụ và bảng chi tiết.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- web-app
- desktop-app
- pwa
platforms:
- web
- windows
- macos
- linux
form_factors:
- tablet
- desktop
industries:
- saas
- fintech
- ecommerce
- productivity
themes:
- light
- dark
density:
- compact
- comfortable
tags:
- dashboard
- web-app
- data
- layout
- core
use_when:
- tổng quan số liệu sau đăng nhập
avoid_when:
- phone-first app → lay.feed + tab bar
related:
- cmp.sidebar
- cmp.stat-tile
- cmp.chart
- cmp.data-table
- ptn.search-filter
- lay.admin-panel
anti_patterns:
- anti.chart-junk
- anti.infinite-spinner
- anti.hamburger-on-desktop
tokens:
- size.sidebar.expanded
- space.6
- color.surface.default
form_factor_overrides:
  tablet:
    notes:
    - sidebar → cmp.navigation-rail
    - bảng ẩn cột phụ
a11y:
- landmark nav + main
- bộ lọc ngày ảnh hưởng toàn trang thông báo qua aria-live
references:
- ref-000005
- ref-000006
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
- main
- filters
- kpis
- chart
- table
grid:
  columns: var(--size-sidebar-expanded) 1fr
  rows: 56px auto 1fr
  areas:
  - sidebar topbar
  - sidebar filters
  - sidebar main
  main: 12 cột, gap 16–24px; KPI 4×3 cột; chart 8 + side 4; table 12
breakpoints:
  tablet: sidebar thu thành rail 64px; KPI 2×2
  desktop: '≥ 1200: sidebar 240–280px'
content_priority:
- KPI quan trọng nhất (trái trên)
- xu hướng chính
- ngoại lệ cần xử lý
- bảng chi tiết
scroll_behavior: sidebar + topbar cố định; chỉ main cuộn
checklist:
- ≤ 4–6 KPI
- Bộ lọc thời gian toàn cục
- Mọi widget có loading/empty/error
---

# SaaS Dashboard · Dashboard SaaS

## Tổng quan

Khung sidebar + thanh trên, hàng KPI, biểu đồ chính, widget phụ và bảng chi tiết.

## Khi nào dùng / không dùng

**Dùng khi**

- tổng quan số liệu sau đăng nhập

**Không dùng khi**

- phone-first app → lay.feed + tab bar

## Giải phẫu & biến thể

**Vùng:** sidebar · topbar · main · filters · kpis · chart · table

**Lưới:** columns: var(--size-sidebar-expanded) 1fr; rows: 56px auto 1fr; main: 12 cột, gap 16–24px; KPI 4×3 cột; chart 8 + side 4; table 12

**Breakpoint:** tablet: sidebar thu thành rail 64px; KPI 2×2; desktop: ≥ 1200: sidebar 240–280px

**Ưu tiên nội dung:** KPI quan trọng nhất (trái trên) > xu hướng chính > ngoại lệ cần xử lý > bảng chi tiết

**Cuộn:** sidebar + topbar cố định; chỉ main cuộn

## Theo nền tảng

- **tablet**: sidebar → cmp.navigation-rail; bảng ẩn cột phụ

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- landmark nav + main
- bộ lọc ngày ảnh hưởng toàn trang thông báo qua aria-live

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] ≤ 4–6 KPI
- [ ] Bộ lọc thời gian toàn cục
- [ ] Mọi widget có loading/empty/error

## Reference tiêu biểu

- `ref-000005` — Nhịp — dashboard: sidebar, KPI, sparkline
- `ref-000006` — Nhịp — dashboard, mobile
