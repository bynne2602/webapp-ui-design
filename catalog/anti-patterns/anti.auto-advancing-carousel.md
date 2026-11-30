---
id: anti.auto-advancing-carousel
kind: anti-pattern
name: Auto-advancing Carousel
name_vi: Băng chuyền tự chạy
summary: Carousel rotates automatically without pause.
summary_vi: Băng chuyền tự chuyển slide, không có nút dừng.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- media
- motion
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- cmp.carousel
- mot.reduced-motion
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Auto-Forwarding Carousels
  url: https://www.nngroup.com/articles/auto-forwarding/
  type: research
  accessed: '2026-11-28'
  note: Không tự chuyển slide; chỉ chuyển khi người dùng yêu cầu.
maintainers:
- '@bynne2602'
symptom: Slide đổi mỗi 3–5s.
why_bad: Người dùng đọc không kịp, mất focus, 2.2.2; slide 2+ ít được xem.
detect:
  method: manual
fix:
- cmp.carousel
- mot.reduced-motion
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Auto-advancing Carousel · Băng chuyền tự chạy

## Tổng quan

Băng chuyền tự chuyển slide, không có nút dừng.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Slide đổi mỗi 3–5s.

**Vì sao tệ:** Người dùng đọc không kịp, mất focus, 2.2.2; slide 2+ ít được xem.

**Phát hiện:** manual

**Sửa bằng:** `cmp.carousel`, `mot.reduced-motion`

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

Chưa có reference đã duyệt. Thử `uid refs anti.auto-advancing-carousel --all`.
