---
id: anti.scroll-jacking
kind: anti-pattern
name: Scroll Jacking
name_vi: Chiếm quyền cuộn
summary: Custom scroll that overrides native speed/direction or snaps whole pages.
summary_vi: Cuộn tùy chỉnh ghi đè tốc độ/hướng tự nhiên hoặc nhảy cả trang.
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
- scroll
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- mot.scroll-reveal
- mot.reduced-motion
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Scrolljacking 101
  url: https://www.nngroup.com/articles/scrolljacking-101/
  type: research
  accessed: '2026-11-28'
  note: Tránh đổi tốc độ/hướng cuộn; nếu dùng thì ngắn, có giá trị, không trên mobile.
maintainers:
- '@bynne2602'
symptom: preventDefault trên wheel, cuộn 1 lần nhảy 1 màn.
why_bad: Mất kiểm soát, say chuyển động, hỏng bàn phím/trackpad.
detect:
  method: html
  rule: scroll-jacking
fix:
- mot.scroll-reveal
- mot.reduced-motion
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Scroll Jacking · Chiếm quyền cuộn

## Tổng quan

Cuộn tùy chỉnh ghi đè tốc độ/hướng tự nhiên hoặc nhảy cả trang.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** preventDefault trên wheel, cuộn 1 lần nhảy 1 màn.

**Vì sao tệ:** Mất kiểm soát, say chuyển động, hỏng bàn phím/trackpad.

**Phát hiện:** html — luật `scroll-jacking`

**Sửa bằng:** `mot.scroll-reveal`, `mot.reduced-motion`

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

Chưa có reference đã duyệt. Thử `uid refs anti.scroll-jacking --all`.
