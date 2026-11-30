---
id: anti.unannounced-new-tab
kind: anti-pattern
name: Unannounced New Tab
name_vi: Mở tab mới không báo
summary: Links open new tabs silently (and without rel=noopener).
summary_vi: Link mở tab mới không báo trước (và thiếu rel=noopener).
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- navigation
- html
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- plt.web
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 Technique G201
  url: https://www.w3.org/WAI/WCAG22/Techniques/general/G201
  type: spec
  accessed: '2026-11-28'
  note: Báo trước khi link mở cửa sổ/tab mới.
maintainers:
- '@bynne2602'
symptom: target=_blank tràn lan.
why_bad: Mất nút back, gây rối với screen reader; thiếu noopener là rủi ro bảo mật cũ.
detect:
  method: html
  rule: blank-noopener
fix:
- plt.web
severity: minor
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Unannounced New Tab · Mở tab mới không báo

## Tổng quan

Link mở tab mới không báo trước (và thiếu rel=noopener).

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** minor

**Triệu chứng:** target=_blank tràn lan.

**Vì sao tệ:** Mất nút back, gây rối với screen reader; thiếu noopener là rủi ro bảo mật cũ.

**Phát hiện:** html — luật `blank-noopener`

**Sửa bằng:** `plt.web`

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

Chưa có reference đã duyệt. Thử `uid refs anti.unannounced-new-tab --all`.
