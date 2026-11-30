---
id: anti.toast-for-errors
kind: anti-pattern
name: Toast for Errors
name_vi: Báo lỗi bằng toast
summary: Actionable errors shown only as auto-dismissing toasts.
summary_vi: Lỗi cần xử lý chỉ hiện bằng toast tự biến mất.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- error
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.error-state
- ptn.form-validation
- cmp.banner
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
symptom: Lỗi form/mạng hiện 3s rồi mất.
why_bad: Người dùng bỏ lỡ, không biết sửa gì; screen reader có thể không đọc kịp.
detect:
  method: manual
fix:
- ptn.error-state
- ptn.form-validation
- cmp.banner
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Toast for Errors · Báo lỗi bằng toast

## Tổng quan

Lỗi cần xử lý chỉ hiện bằng toast tự biến mất.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Lỗi form/mạng hiện 3s rồi mất.

**Vì sao tệ:** Người dùng bỏ lỡ, không biết sửa gì; screen reader có thể không đọc kịp.

**Phát hiện:** manual

**Sửa bằng:** `ptn.error-state`, `ptn.form-validation`, `cmp.banner`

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

Chưa có reference đã duyệt. Thử `uid refs anti.toast-for-errors --all`.
