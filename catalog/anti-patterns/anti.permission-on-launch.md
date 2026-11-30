---
id: anti.permission-on-launch
kind: anti-pattern
name: Permission on Launch
name_vi: Xin quyền ngay khi mở
summary: OS permission prompts fired at first launch without context.
summary_vi: Hộp thoại xin quyền bật ngay khi mở app, không có ngữ cảnh.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- permission
- mobile
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.permission-request
- ptn.onboarding
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: web.dev — Web permissions best practices
  url: https://web.dev/articles/permissions-best-practices
  type: guideline
  accessed: '2026-11-28'
  note: Xin quyền sau tương tác và có lý do; không xin khi tải trang; có phương án thay thế.
maintainers:
- '@bynne2602'
symptom: Mở app → 3 hộp thoại quyền liên tiếp.
why_bad: Tỉ lệ từ chối cao và khó xin lại.
detect:
  method: manual
fix:
- ptn.permission-request
- ptn.onboarding
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Permission on Launch · Xin quyền ngay khi mở

## Tổng quan

Hộp thoại xin quyền bật ngay khi mở app, không có ngữ cảnh.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Mở app → 3 hộp thoại quyền liên tiếp.

**Vì sao tệ:** Tỉ lệ từ chối cao và khó xin lại.

**Phát hiện:** manual

**Sửa bằng:** `ptn.permission-request`, `ptn.onboarding`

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

Chưa có reference đã duyệt. Thử `uid refs anti.permission-on-launch --all`.
