---
id: cmp.avatar
kind: component
name: Avatar
name_vi: Ảnh đại diện
aliases:
- profile picture
- user image
- avatar group
summary: Represents a person or entity with image, initials or icon; can show presence.
summary_vi: Đại diện người hoặc tổ chức bằng ảnh, chữ cái đầu hoặc icon; có thể kèm trạng thái online.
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
- media
- identity
use_when:
- danh sách người, bình luận, tài khoản
avoid_when:
- ảnh sản phẩm → cmp.image
related:
- cmp.list
- cmp.image
- fnd.vietnamese-typography
anti_patterns:
- anti.color-only-status
tokens:
- radius.pill
- size.icon.lg
a11y:
- alt = tên người; avatar cạnh tên đã hiện thì alt rỗng
- presence có chữ ẩn
references:
- ref-000005
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
anatomy:
- container tròn/bo góc
- image
- fallback initials
- presence dot
- badge
variants:
- xs 24
- sm 32
- md 40
- lg 64
- group (chồng, +N)
states:
- default
- loading
- focus-visible
behavior:
  role: img (alt = tên) hoặc presentation khi tên đã hiện cạnh
content_rules:
- 'initials tiếng Việt: lấy chữ đầu của tên (từ cuối) — “Nguyễn Văn An” → “A” hoặc “NA”'
checklist:
- Có fallback
- Màu nền initials đạt contrast
implementations:
  html-css: '<span class="avatar" role="img" aria-label="Nguyễn Minh Anh">MA</span>

    <style>.avatar{display:inline-grid;place-items:center;inline-size:var(--space-10);block-size:var(--space-10);border-radius:var(--radius-pill);background:var(--color-surface-sunken);color:var(--color-text-default);font-weight:var(--font-weight-semibold)}</style>'
native_equivalent:
  android: (tự dựng) Box + CircleShape
  ios: (tự dựng) Image + .clipShape(Circle())
  html-css: img / span[role=img]
---

# Avatar · Ảnh đại diện

## Tổng quan

Đại diện người hoặc tổ chức bằng ảnh, chữ cái đầu hoặc icon; có thể kèm trạng thái online.

## Khi nào dùng / không dùng

**Dùng khi**

- danh sách người, bình luận, tài khoản

**Không dùng khi**

- ảnh sản phẩm → cmp.image

## Giải phẫu & biến thể

**Giải phẫu:** container tròn/bo góc · image · fallback initials · presence dot · badge

**Biến thể:**
- xs 24
- sm 32
- md 40
- lg 64
- group (chồng, +N)

**Nội dung:**
- initials tiếng Việt: lấy chữ đầu của tên (từ cuối) — “Nguyễn Văn An” → “A” hoặc “NA”

**Hành vi:** role `img (alt = tên) hoặc presentation khi tên đã hiện cạnh`

## Theo nền tảng

**Tương đương native:** android: `(tự dựng) Box + CircleShape`; ios: `(tự dựng) Image + .clipShape(Circle())`; html-css: `img / span[role=img]`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `default`
- `loading`
- `focus-visible`

## Accessibility

- alt = tên người; avatar cạnh tên đã hiện thì alt rỗng
- presence có chữ ẩn

## Code mẫu

**html-css**

```html
<span class="avatar" role="img" aria-label="Nguyễn Minh Anh">MA</span>
<style>.avatar{display:inline-grid;place-items:center;inline-size:var(--space-10);block-size:var(--space-10);border-radius:var(--radius-pill);background:var(--color-surface-sunken);color:var(--color-text-default);font-weight:var(--font-weight-semibold)}</style>
```

## Checklist

- [ ] Có fallback
- [ ] Màu nền initials đạt contrast

## Reference tiêu biểu

- `ref-000005` — Nhịp — dashboard: sidebar, KPI, sparkline
