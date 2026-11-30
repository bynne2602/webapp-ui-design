---
id: anti.autoplay-with-sound
kind: anti-pattern
name: Autoplay with Sound
name_vi: Tự phát có tiếng
summary: Audio/video autoplays unmuted.
summary_vi: Âm thanh/video tự phát có tiếng.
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
- accessibility
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- cmp.video-player
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 1.4.2 Audio Control
  url: https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html
  type: spec
  accessed: '2026-11-28'
  note: Âm thanh tự phát > 3 giây phải dừng/chỉnh được.
maintainers:
- '@bynne2602'
symptom: <video autoplay> không muted.
why_bad: Gây giật mình, che screen reader, tốn dữ liệu; 1.4.2.
detect:
  method: html
  rule: autoplay-sound
fix:
- cmp.video-player
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Autoplay with Sound · Tự phát có tiếng

## Tổng quan

Âm thanh/video tự phát có tiếng.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** <video autoplay> không muted.

**Vì sao tệ:** Gây giật mình, che screen reader, tốn dữ liệu; 1.4.2.

**Phát hiện:** html — luật `autoplay-sound`

**Sửa bằng:** `cmp.video-player`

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

Chưa có reference đã duyệt. Thử `uid refs anti.autoplay-with-sound --all`.
