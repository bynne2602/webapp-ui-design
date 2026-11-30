---
id: anti.modal-on-modal
kind: anti-pattern
name: Modal on Modal
name_vi: Hộp thoại chồng hộp thoại
summary: Opening a dialog from inside another dialog or sheet.
summary_vi: Mở dialog từ bên trong dialog hoặc sheet khác.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- overlay
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- cmp.dialog
- cmp.sheet
- int.focus-management
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Modal & Nonmodal Dialogs
  url: https://www.nngroup.com/articles/modal-nonmodal-dialog/
  type: research
  accessed: '2026-11-28'
  note: Modal chỉ cho lỗi nghiêm trọng hoặc thông tin bắt buộc; không cho đăng ký email/quảng cáo.
maintainers:
- '@bynne2602'
symptom: 2+ lớp scrim.
why_bad: Mất ngữ cảnh, focus rối, Esc đóng nhầm lớp.
detect:
  method: manual
fix:
- cmp.dialog
- cmp.sheet
- int.focus-management
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Modal on Modal · Hộp thoại chồng hộp thoại

## Tổng quan

Mở dialog từ bên trong dialog hoặc sheet khác.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** 2+ lớp scrim.

**Vì sao tệ:** Mất ngữ cảnh, focus rối, Esc đóng nhầm lớp.

**Phát hiện:** manual

**Sửa bằng:** `cmp.dialog`, `cmp.sheet`, `int.focus-management`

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

Chưa có reference đã duyệt. Thử `uid refs anti.modal-on-modal --all`.
