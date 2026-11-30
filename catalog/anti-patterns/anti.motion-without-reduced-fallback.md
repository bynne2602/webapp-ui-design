---
id: anti.motion-without-reduced-fallback
kind: anti-pattern
name: Motion without Reduced Fallback
name_vi: Chuyển động không có phương án giảm
summary: Animations that ignore prefers-reduced-motion.
summary_vi: Animation phớt lờ prefers-reduced-motion.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- motion
- accessibility
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- mot.reduced-motion
- mot.duration-scale
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 2.3.3 Animation from Interactions
  url: https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html
  type: spec
  accessed: '2026-11-28'
  note: Cho tắt animation không thiết yếu; tôn trọng giảm chuyển động.
maintainers:
- '@bynne2602'
symptom: CSS/JS animate nhưng không có @media (prefers-reduced-motion).
why_bad: Gây chóng mặt/buồn nôn cho người rối loạn tiền đình; 2.3.3.
detect:
  method: css
  rule: motion
fix:
- mot.reduced-motion
- mot.duration-scale
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Motion without Reduced Fallback · Chuyển động không có phương án giảm

## Tổng quan

Animation phớt lờ prefers-reduced-motion.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** CSS/JS animate nhưng không có @media (prefers-reduced-motion).

**Vì sao tệ:** Gây chóng mặt/buồn nôn cho người rối loạn tiền đình; 2.3.3.

**Phát hiện:** css — luật `motion`

**Sửa bằng:** `mot.reduced-motion`, `mot.duration-scale`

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

Chưa có reference đã duyệt. Thử `uid refs anti.motion-without-reduced-fallback --all`.
