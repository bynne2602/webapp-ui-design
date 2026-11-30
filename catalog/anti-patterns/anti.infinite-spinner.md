---
id: anti.infinite-spinner
kind: anti-pattern
name: Infinite Spinner
name_vi: Spinner vô tận
summary: Loading indicator with no timeout, progress or error path.
summary_vi: Spinner quay mãi không có timeout, tiến độ hay lối ra khi lỗi.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- loading
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.loading-state
- cmp.skeleton
- cmp.progress
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Progress Indicators
  url: https://www.nngroup.com/articles/progress-indicators/
  type: research
  accessed: '2026-11-28'
  note: Spinner cho 2–10 giây, thanh % cho > 10 giây; tránh chỉ báo tĩnh.
maintainers:
- '@bynne2602'
symptom: Spinner toàn trang > 10s, không thông điệp, không hủy.
why_bad: Người dùng không biết đợi hay đi; bấm lại gây lặp request.
detect:
  method: manual
fix:
- ptn.loading-state
- cmp.skeleton
- cmp.progress
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Infinite Spinner · Spinner vô tận

## Tổng quan

Spinner quay mãi không có timeout, tiến độ hay lối ra khi lỗi.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Spinner toàn trang > 10s, không thông điệp, không hủy.

**Vì sao tệ:** Người dùng không biết đợi hay đi; bấm lại gây lặp request.

**Phát hiện:** manual

**Sửa bằng:** `ptn.loading-state`, `cmp.skeleton`, `cmp.progress`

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

Chưa có reference đã duyệt. Thử `uid refs anti.infinite-spinner --all`.
