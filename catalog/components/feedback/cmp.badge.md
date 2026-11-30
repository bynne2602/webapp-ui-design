---
id: cmp.badge
kind: component
name: Badge
name_vi: Huy hiệu
aliases:
- chip
- tag
- pill
- status badge
- counter
- nhãn
summary: Small label or count conveying status, category or new items.
summary_vi: Nhãn hoặc số nhỏ thể hiện trạng thái, phân loại hoặc mục mới.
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
- feedback
- status
- label
use_when:
- số thông báo chưa đọc
- trạng thái đơn hàng, phân loại
avoid_when:
- hành động bấm được → cmp.button (hoặc filter chip có role)
related:
- cmp.tab-bar
- cmp.data-table
- fnd.color-roles
anti_patterns:
- anti.color-only-status
tokens:
- color.status.success-bg
- color.status.success-text
- radius.pill
- font.size.xs
a11y:
- trạng thái có chữ, không chỉ màu chấm
- 'count có text ẩn: “3 tin chưa đọc”'
references:
- ref-000011
- ref-000017
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Material 3 — Badges
  url: https://m3.material.io/components/badges/overview
  type: guideline
  accessed: '2026-11-28'
  note: Trang component badge của Material 3 (render bằng JS).
maintainers:
- '@bynne2602'
anatomy:
- container
- label/số
- dot (dạng chấm)
- icon (tùy chọn)
variants:
- dot
- count (99+)
- status (success/warning/danger/neutral)
- outline
- filter chip (chọn được)
states:
- default
- selected
- disabled
behavior:
  role: 'không có (văn bản); filter chip: button aria-pressed'
checklist:
- Chữ ≥ 12px
- Màu đạt 4.5:1
implementations:
  html-css: '<span class="badge">Mới</span> <span class="badge badge--danger"><span class="sr-only">Có </span>3<span class="sr-only"> thông báo chưa đọc</span></span>

    <style>.badge{display:inline-flex;align-items:center;gap:var(--space-1);padding:0 var(--space-2);min-height:var(--space-5);border-radius:var(--radius-pill);font-size:var(--font-size-xs);font-weight:var(--font-weight-semibold);background:var(--color-status-info-bg);color:var(--color-status-info-text)}

    .badge--danger{background:var(--color-status-danger-bg);color:var(--color-status-danger-text)}</style>'
native_equivalent:
  android: Badge / BadgedBox
  ios: .badge() trên TabView item / List row
  html-css: span
---

# Badge · Huy hiệu

## Tổng quan

Nhãn hoặc số nhỏ thể hiện trạng thái, phân loại hoặc mục mới.

## Khi nào dùng / không dùng

**Dùng khi**

- số thông báo chưa đọc
- trạng thái đơn hàng, phân loại

**Không dùng khi**

- hành động bấm được → cmp.button (hoặc filter chip có role)

## Giải phẫu & biến thể

**Giải phẫu:** container · label/số · dot (dạng chấm) · icon (tùy chọn)

**Biến thể:**
- dot
- count (99+)
- status (success/warning/danger/neutral)
- outline
- filter chip (chọn được)

**Hành vi:** role `không có (văn bản); filter chip: button aria-pressed`

## Theo nền tảng

**Tương đương native:** android: `Badge / BadgedBox`; ios: `.badge() trên TabView item / List row`; html-css: `span`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `default`
- `selected`
- `disabled`

## Accessibility

- trạng thái có chữ, không chỉ màu chấm
- count có text ẩn: “3 tin chưa đọc”

## Code mẫu

**html-css**

```html
<span class="badge">Mới</span> <span class="badge badge--danger"><span class="sr-only">Có </span>3<span class="sr-only"> thông báo chưa đọc</span></span>
<style>.badge{display:inline-flex;align-items:center;gap:var(--space-1);padding:0 var(--space-2);min-height:var(--space-5);border-radius:var(--radius-pill);font-size:var(--font-size-xs);font-weight:var(--font-weight-semibold);background:var(--color-status-info-bg);color:var(--color-status-info-text)}
.badge--danger{background:var(--color-status-danger-bg);color:var(--color-status-danger-text)}</style>
```

## Checklist

- [ ] Chữ ≥ 12px
- [ ] Màu đạt 4.5:1

## Reference tiêu biểu

- `ref-000011` — Card sản phẩm, gallery, carousel
- `ref-000017` — Components: logo marquee, mega menu, theme switch
