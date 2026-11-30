---
id: anti.removed-focus-outline
kind: anti-pattern
name: Removed Focus Outline
name_vi: Xóa viền focus
summary: 'outline: none without a visible replacement.'
summary_vi: 'outline: none mà không có thay thế nhìn thấy được.'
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
- keyboard
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- a11y.focus-visible
- int.focus-management
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 2.4.7 Focus Visible
  url: https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html
  type: spec
  accessed: '2026-11-28'
  note: Chỉ báo focus luôn thấy được; không xoá outline mà không thay thế.
maintainers:
- '@bynne2602'
symptom: '*:focus{outline:none} trong CSS.'
why_bad: Người dùng bàn phím mất vị trí; 2.4.7.
detect:
  method: html
  rule: outline-none
fix:
- a11y.focus-visible
- int.focus-management
severity: critical
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Removed Focus Outline · Xóa viền focus

## Tổng quan

outline: none mà không có thay thế nhìn thấy được.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** critical

**Triệu chứng:** *:focus{outline:none} trong CSS.

**Vì sao tệ:** Người dùng bàn phím mất vị trí; 2.4.7.

**Phát hiện:** html — luật `outline-none`

**Sửa bằng:** `a11y.focus-visible`, `int.focus-management`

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

Chưa có reference đã duyệt. Thử `uid refs anti.removed-focus-outline --all`.
