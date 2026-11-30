---
id: anti.placeholder-as-label
kind: anti-pattern
name: Placeholder as Label
name_vi: Placeholder thay nhãn
summary: Inputs labelled only by placeholder text.
summary_vi: Ô nhập chỉ có placeholder, không có label.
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
- accessibility
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- cmp.text-field
- ptn.form-validation
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Placeholders in Form Fields Are Harmful
  url: https://www.nngroup.com/articles/form-design-placeholders/
  type: research
  accessed: '2026-11-28'
  note: Không thay nhãn bằng placeholder; nhãn hiện ngoài ô.
maintainers:
- '@bynne2602'
symptom: <input placeholder="Email"> không <label>.
why_bad: Nhãn biến mất khi gõ, contrast placeholder thấp, screen reader không chắc đọc, khó soát lại form.
detect:
  method: html
  rule: placeholder-as-label
fix:
- cmp.text-field
- ptn.form-validation
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Placeholder as Label · Placeholder thay nhãn

## Tổng quan

Ô nhập chỉ có placeholder, không có label.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** <input placeholder="Email"> không <label>.

**Vì sao tệ:** Nhãn biến mất khi gõ, contrast placeholder thấp, screen reader không chắc đọc, khó soát lại form.

**Phát hiện:** html — luật `placeholder-as-label`

**Sửa bằng:** `cmp.text-field`, `ptn.form-validation`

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

Chưa có reference đã duyệt. Thử `uid refs anti.placeholder-as-label --all`.
