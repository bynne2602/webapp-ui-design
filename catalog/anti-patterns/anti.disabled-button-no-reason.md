---
id: anti.disabled-button-no-reason
kind: anti-pattern
name: Disabled Button Without Reason
name_vi: Nút bị khóa không lý do
summary: Submit disabled with no explanation of what's missing.
summary_vi: Nút gửi bị vô hiệu mà không nói thiếu gì.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- form
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.form-validation
- cmp.button
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Smashing — Usability Pitfalls of Disabled Buttons
  url: https://www.smashingmagazine.com/2021/08/frustrating-design-patterns-disabled-buttons/
  type: article
  accessed: '2026-11-28'
  note: Không vô hiệu nút chính mà không giải thích; để bấm được rồi báo lỗi cụ thể.
maintainers:
- '@bynne2602'
symptom: Nút disabled cho tới khi form hợp lệ, không có gợi ý.
why_bad: Người dùng bế tắc; nút disabled thường contrast thấp và không focus được nên screen reader bỏ qua.
detect:
  method: manual
  note: kiểm form có disabled submit
fix:
- ptn.form-validation
- cmp.button
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Disabled Button Without Reason · Nút bị khóa không lý do

## Tổng quan

Nút gửi bị vô hiệu mà không nói thiếu gì.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Nút disabled cho tới khi form hợp lệ, không có gợi ý.

**Vì sao tệ:** Người dùng bế tắc; nút disabled thường contrast thấp và không focus được nên screen reader bỏ qua.

**Phát hiện:** manual (kiểm form có disabled submit)

**Sửa bằng:** `ptn.form-validation`, `cmp.button`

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

Chưa có reference đã duyệt. Thử `uid refs anti.disabled-button-no-reason --all`.
