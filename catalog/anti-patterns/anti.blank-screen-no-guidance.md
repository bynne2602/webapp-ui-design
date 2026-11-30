---
id: anti.blank-screen-no-guidance
kind: anti-pattern
name: Blank Screen
name_vi: Màn hình trắng không hướng dẫn
summary: Empty or failed views that show nothing.
summary_vi: Màn rỗng hoặc lỗi không hiển thị gì.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- state
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.empty-state
- ptn.error-state
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Designing Empty States
  url: https://www.nngroup.com/articles/empty-state-interface-design/
  type: research
  accessed: '2026-11-28'
  note: 'Không để trống trơn: nói trạng thái, gợi ý cách lấp, link tới tác vụ chính.'
maintainers:
- '@bynne2602'
symptom: Bảng trống, không chữ, không CTA.
why_bad: Người dùng tưởng hỏng, không biết bước tiếp.
detect:
  method: manual
fix:
- ptn.empty-state
- ptn.error-state
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Blank Screen · Màn hình trắng không hướng dẫn

## Tổng quan

Màn rỗng hoặc lỗi không hiển thị gì.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Bảng trống, không chữ, không CTA.

**Vì sao tệ:** Người dùng tưởng hỏng, không biết bước tiếp.

**Phát hiện:** manual

**Sửa bằng:** `ptn.empty-state`, `ptn.error-state`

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

Chưa có reference đã duyệt. Thử `uid refs anti.blank-screen-no-guidance --all`.
