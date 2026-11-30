---
id: anti.fake-urgency
kind: anti-pattern
name: Fake Urgency
name_vi: Khẩn cấp giả
summary: Countdown timers or scarcity messages that aren't true.
summary_vi: Đồng hồ đếm ngược hoặc “sắp hết” không có thật.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- dark-pattern
- ecommerce
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.popup-strategy
- cmp.announcement-bar
sources:
- title: webapp-ui-design — ghi chú nghiên cứu popup
  url: own:docs/research/popups-overlays.md
  type: own
  accessed: '2026-11-28'
- title: Deceptive Patterns — Fake urgency
  url: https://www.deceptive.design/types/fake-urgency
  type: research
  accessed: '2026-11-28'
  note: Không đếm ngược hay hết hạn giả; bộ đếm không tự reset.
maintainers:
- '@bynne2602'
symptom: Đếm ngược reset khi tải lại; “Chỉ còn 1 phòng” cố định; “12 người đang xem” bịa.
why_bad: Dark pattern (deceptive pattern), vi phạm luật bảo vệ người tiêu dùng, mất uy tín khi bị phát hiện.
detect:
  method: manual
  note: tải lại trang, đổi trình duyệt
fix:
- ptn.popup-strategy
- cmp.announcement-bar
severity: critical
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Fake Urgency · Khẩn cấp giả

## Tổng quan

Đồng hồ đếm ngược hoặc “sắp hết” không có thật.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** critical

**Triệu chứng:** Đếm ngược reset khi tải lại; “Chỉ còn 1 phòng” cố định; “12 người đang xem” bịa.

**Vì sao tệ:** Dark pattern (deceptive pattern), vi phạm luật bảo vệ người tiêu dùng, mất uy tín khi bị phát hiện.

**Phát hiện:** manual (tải lại trang, đổi trình duyệt)

**Sửa bằng:** `ptn.popup-strategy`, `cmp.announcement-bar`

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

Chưa có reference đã duyệt. Thử `uid refs anti.fake-urgency --all`.
