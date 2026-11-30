---
id: anti.confirmshaming
kind: anti-pattern
name: Confirmshaming
name_vi: Từ chối gây áy náy
summary: Decline options worded to guilt the user.
summary_vi: Nút từ chối viết để làm người dùng thấy có lỗi.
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
- copy
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.undo
- cmp.dialog
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Deceptive Patterns — Confirmshaming
  url: https://www.deceptive.design/types/confirmshaming
  type: research
  accessed: '2026-11-28'
  note: Nút từ chối phải trung lập, nói rõ hành động, không gây xấu hổ.
maintainers:
- '@bynne2602'
symptom: “Không, tôi không muốn tiết kiệm tiền”.
why_bad: Dark pattern, hại niềm tin; một số luật bảo vệ người tiêu dùng coi là thao túng.
detect:
  method: html
  rule: confirmshaming
fix:
- ptn.undo
- cmp.dialog
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Confirmshaming · Từ chối gây áy náy

## Tổng quan

Nút từ chối viết để làm người dùng thấy có lỗi.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** “Không, tôi không muốn tiết kiệm tiền”.

**Vì sao tệ:** Dark pattern, hại niềm tin; một số luật bảo vệ người tiêu dùng coi là thao túng.

**Phát hiện:** html — luật `confirmshaming`

**Sửa bằng:** `ptn.undo`, `cmp.dialog`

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

Chưa có reference đã duyệt. Thử `uid refs anti.confirmshaming --all`.
