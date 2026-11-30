---
id: cmp.timeline
kind: component
name: Timeline
name_vi: Dòng thời gian
aliases:
- activity feed
- history
- stepper
- order tracking
- lịch sử
summary: Chronological sequence of events or steps, past to future, with status per item.
summary_vi: Chuỗi sự kiện hoặc bước theo thời gian, quá khứ tới tương lai, mỗi mục có trạng thái.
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
- data
- status
- history
use_when:
- theo dõi đơn hàng, lịch sử hoạt động, lộ trình
avoid_when:
- các bước người dùng phải điền → stepper của form
related:
- ptn.checkout
- ptn.notifications
- cmp.list
anti_patterns:
- anti.color-only-status
tokens:
- color.border.default
- color.status.success
a11y:
- dùng <ol>
- trạng thái có chữ (“Hoàn thành”, “Đang giao”)
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
anatomy:
- đường nối
- marker (icon trạng thái)
- thời gian
- tiêu đề
- mô tả
variants:
- vertical
- horizontal (≤ 5 bước)
- grouped by day
states:
- default
- success
- loading
- error
behavior:
  role: list (<ol>); mục hiện tại aria-current=step
checklist:
- Mục hiện tại nổi bật
- Thời gian theo locale
implementations:
  html-css: '<ol class="tl"><li class="tl__done"><b>Đã lấy hàng</b><time datetime="2026-11-27T16:20">27/11 · 16:20</time></li><li aria-current="step"><b>Đang giao</b><span>Dự kiến trước 17:00</span></li><li><b>Đã giao</b></li></ol>

    <style>.tl{list-style:none;padding:0;border-inline-start:2px solid var(--color-border-default)}.tl li{position:relative;padding:0 0 var(--space-4) var(--space-5);display:grid}

    .tl li::before{content:"";position:absolute;inset-inline-start:calc(-1 * var(--space-2));top:var(--space-1);inline-size:var(--space-3);block-size:var(--space-3);border-radius:50%;border:2px solid var(--color-border-strong);background:var(--color-bg-default)}

    .tl__done::before{background:var(--color-status-success)!important;border-color:var(--color-status-success)!important}</style>'
native_equivalent:
  android: (tự dựng) LazyColumn + đường dọc
  ios: (tự dựng) List + overlay đường dọc
  html-css: ol
---

# Timeline · Dòng thời gian

## Tổng quan

Chuỗi sự kiện hoặc bước theo thời gian, quá khứ tới tương lai, mỗi mục có trạng thái.

## Khi nào dùng / không dùng

**Dùng khi**

- theo dõi đơn hàng, lịch sử hoạt động, lộ trình

**Không dùng khi**

- các bước người dùng phải điền → stepper của form

## Giải phẫu & biến thể

**Giải phẫu:** đường nối · marker (icon trạng thái) · thời gian · tiêu đề · mô tả

**Biến thể:**
- vertical
- horizontal (≤ 5 bước)
- grouped by day

**Hành vi:** role `list (<ol>); mục hiện tại aria-current=step`

## Theo nền tảng

**Tương đương native:** android: `(tự dựng) LazyColumn + đường dọc`; ios: `(tự dựng) List + overlay đường dọc`; html-css: `ol`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `default`
- `success`
- `loading`
- `error`

## Accessibility

- dùng <ol>
- trạng thái có chữ (“Hoàn thành”, “Đang giao”)

## Code mẫu

**html-css**

```html
<ol class="tl"><li class="tl__done"><b>Đã lấy hàng</b><time datetime="2026-11-27T16:20">27/11 · 16:20</time></li><li aria-current="step"><b>Đang giao</b><span>Dự kiến trước 17:00</span></li><li><b>Đã giao</b></li></ol>
<style>.tl{list-style:none;padding:0;border-inline-start:2px solid var(--color-border-default)}.tl li{position:relative;padding:0 0 var(--space-4) var(--space-5);display:grid}
.tl li::before{content:"";position:absolute;inset-inline-start:calc(-1 * var(--space-2));top:var(--space-1);inline-size:var(--space-3);block-size:var(--space-3);border-radius:50%;border:2px solid var(--color-border-strong);background:var(--color-bg-default)}
.tl__done::before{background:var(--color-status-success)!important;border-color:var(--color-status-success)!important}</style>
```

## Checklist

- [ ] Mục hiện tại nổi bật
- [ ] Thời gian theo locale

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs cmp.timeline --all`.
