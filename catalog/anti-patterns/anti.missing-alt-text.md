---
id: anti.missing-alt-text
kind: anti-pattern
name: Missing Alt Text
name_vi: Ảnh thiếu alt
summary: Images without alt attribute (or html without lang).
summary_vi: Ảnh không có thuộc tính alt (hoặc trang thiếu lang).
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- accessibility
- image
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- cmp.image
- a11y.screen-readers
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: W3C WAI — Images Tutorial
  url: https://www.w3.org/WAI/tutorials/images/
  type: spec
  accessed: '2026-11-28'
  note: 'alt theo mục đích: trang trí để rỗng, chức năng mô tả hành động.'
maintainers:
- '@bynne2602'
symptom: <img src> không alt.
why_bad: Screen reader đọc tên file; 1.1.1.
detect:
  method: html
  rule: missing-alt
fix:
- cmp.image
- a11y.screen-readers
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Missing Alt Text · Ảnh thiếu alt

## Tổng quan

Ảnh không có thuộc tính alt (hoặc trang thiếu lang).

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** <img src> không alt.

**Vì sao tệ:** Screen reader đọc tên file; 1.1.1.

**Phát hiện:** html — luật `missing-alt`

**Sửa bằng:** `cmp.image`, `a11y.screen-readers`

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Đã quét bằng `uid check` hoặc review tay

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs anti.missing-alt-text --all`.
