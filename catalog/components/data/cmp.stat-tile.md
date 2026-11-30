---
id: cmp.stat-tile
kind: component
name: Stat Tile
name_vi: Ô chỉ số
aliases:
- kpi card
- metric card
- stat card
- số liệu
summary: One key number with label, comparison delta and optional sparkline.
summary_vi: Một con số quan trọng kèm nhãn, mức thay đổi so sánh và sparkline (tùy chọn).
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
industries:
- saas
- fintech
- ecommerce
- any
themes:
- light
- dark
- high-contrast
tags:
- data
- dashboard
- kpi
use_when:
- hàng KPI đầu dashboard
- số liệu ấn tượng trên landing (count-up)
avoid_when:
- '> 6 tile một hàng — chọn KPI quan trọng nhất'
related:
- cmp.chart
- lay.saas-dashboard
- mot.scroll-reveal
anti_patterns:
- anti.color-only-status
tokens:
- font.size.3xl
- font.weight.semibold
- color.status.success
- color.status.danger
a11y:
- số và delta đọc thành câu (aria-label)
- count-up chỉ chạy một lần và tắt khi reduced motion
references:
- ref-000001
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
anatomy:
- label
- value
- delta (▲▼ + %)
- period
- sparkline
- link chi tiết
variants:
- plain
- with sparkline
- with target/progress
- marketing (số lớn + count-up)
states:
- default
- loading
- error
- empty
behavior:
  role: group (aria-label = tên chỉ số); link chi tiết là <a>
content_rules:
- 'delta có dấu và mũi tên, không chỉ màu: “▲ 12% so với tuần trước”'
- 'đơn vị rõ: ₫, %, người'
checklist:
- Có kỳ so sánh
- Mũi tên + chữ, không chỉ màu
- Số dùng tabular-nums
implementations:
  html-css: '<div class="stat"><p class="stat__label">Doanh thu tháng 11</p><p class="stat__value">1,24 tỷ ₫</p><p class="stat__delta stat__delta--up"><span aria-hidden="true">▲</span> 8,2% so với tháng 10</p></div>

    <style>.stat{display:grid;gap:var(--space-1)}.stat__label{color:var(--color-text-muted);font-size:var(--font-size-sm)}.stat__value{font-size:var(--font-size-3xl);font-weight:var(--font-weight-bold);font-variant-numeric:tabular-nums}

    .stat__delta--up{color:var(--color-status-success-text)}</style>'
native_equivalent:
  android: (tự dựng) Card + Text
  ios: (tự dựng) GroupBox / Gauge cho chỉ số đơn
  html-css: div / dl
---

# Stat Tile · Ô chỉ số

## Tổng quan

Một con số quan trọng kèm nhãn, mức thay đổi so sánh và sparkline (tùy chọn).

## Khi nào dùng / không dùng

**Dùng khi**

- hàng KPI đầu dashboard
- số liệu ấn tượng trên landing (count-up)

**Không dùng khi**

- > 6 tile một hàng — chọn KPI quan trọng nhất

## Giải phẫu & biến thể

**Giải phẫu:** label · value · delta (▲▼ + %) · period · sparkline · link chi tiết

**Biến thể:**
- plain
- with sparkline
- with target/progress
- marketing (số lớn + count-up)

**Nội dung:**
- delta có dấu và mũi tên, không chỉ màu: “▲ 12% so với tuần trước”
- đơn vị rõ: ₫, %, người

**Hành vi:** role `group (aria-label = tên chỉ số); link chi tiết là <a>`

## Theo nền tảng

**Tương đương native:** android: `(tự dựng) Card + Text`; ios: `(tự dựng) GroupBox / Gauge cho chỉ số đơn`; html-css: `div / dl`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `default`
- `loading`
- `error`
- `empty`

## Accessibility

- số và delta đọc thành câu (aria-label)
- count-up chỉ chạy một lần và tắt khi reduced motion

## Code mẫu

**html-css**

```html
<div class="stat"><p class="stat__label">Doanh thu tháng 11</p><p class="stat__value">1,24 tỷ ₫</p><p class="stat__delta stat__delta--up"><span aria-hidden="true">▲</span> 8,2% so với tháng 10</p></div>
<style>.stat{display:grid;gap:var(--space-1)}.stat__label{color:var(--color-text-muted);font-size:var(--font-size-sm)}.stat__value{font-size:var(--font-size-3xl);font-weight:var(--font-weight-bold);font-variant-numeric:tabular-nums}
.stat__delta--up{color:var(--color-status-success-text)}</style>
```

## Checklist

- [ ] Có kỳ so sánh
- [ ] Mũi tên + chữ, không chỉ màu
- [ ] Số dùng tabular-nums

## Reference tiêu biểu

- `ref-000001` — Lumen — landing SaaS AI (demo tự viết)
- `ref-000005` — Nhịp — dashboard: sidebar, KPI, sparkline
- `ref-000006` — Nhịp — dashboard, mobile
