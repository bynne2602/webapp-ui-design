---
id: int.pinch-zoom
kind: interaction
name: Pinch to Zoom
name_vi: Chụm để phóng to
aliases:
- pinch
- zoom gesture
- phóng to
summary: Two-finger pinch zooms images, maps and canvases; never disable page zoom.
summary_vi: Chụm hai ngón để phóng ảnh, bản đồ, canvas; không bao giờ chặn zoom trang.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
- web-app
- pwa
- native-app
- desktop-app
platforms:
- ios
- android
- web
form_factors:
- phone
- tablet
input_modes:
- touch
- stylus
tags:
- gesture
- mobile
- media
use_when:
- ảnh sản phẩm, bản đồ, tài liệu, canvas
avoid_when:
- —
related:
- cmp.image
- anti.disabled-zoom
anti_patterns:
- anti.disabled-zoom
- anti.gesture-only-action
a11y:
- có nút +/− thay thế
- '1.4.4: không chặn zoom trang'
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 2.5.1 Pointer Gestures
  url: https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures.html
  type: spec
  accessed: '2026-11-28'
  note: Cử chỉ đa điểm/theo đường phải có cách một điểm chạm.
maintainers:
- '@bynne2602'
gesture: chụm / mở hai ngón; double-tap để zoom bước
affordance: icon kính lúp hoặc gợi ý lần đầu
feedback:
  visual: nội dung theo tâm ngón tay, giới hạn có độ nảy
conflicts:
- zoom trang của trình duyệt (đừng chặn)
discoverability: cao (cử chỉ phổ biến)
checklist:
- Không user-scalable=no
- Có nút zoom
---

# Pinch to Zoom · Chụm để phóng to

## Tổng quan

Chụm hai ngón để phóng ảnh, bản đồ, canvas; không bao giờ chặn zoom trang.

## Khi nào dùng / không dùng

**Dùng khi**

- ảnh sản phẩm, bản đồ, tài liệu, canvas

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Thao tác:** chụm / mở hai ngón; double-tap để zoom bước

**Gợi ý thao tác (affordance):** icon kính lúp hoặc gợi ý lần đầu

**Phản hồi:** visual: nội dung theo tâm ngón tay, giới hạn có độ nảy

**Xung đột:**
- zoom trang của trình duyệt (đừng chặn)

**Khả năng khám phá:** cao (cử chỉ phổ biến)

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- có nút +/− thay thế
- 1.4.4: không chặn zoom trang

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Không user-scalable=no
- [ ] Có nút zoom

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs int.pinch-zoom --all`.
