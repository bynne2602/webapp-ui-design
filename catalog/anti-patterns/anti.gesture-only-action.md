---
id: anti.gesture-only-action
kind: anti-pattern
name: Gesture-only Action
name_vi: Thao tác chỉ bằng cử chỉ
summary: Actions available only via swipe, long-press, drag or multi-finger gestures.
summary_vi: Hành động chỉ làm được bằng vuốt, nhấn giữ, kéo hoặc cử chỉ nhiều ngón.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- gesture
- accessibility
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- int.swipe-actions
- int.drag-and-drop
- int.long-press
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
symptom: Xóa chỉ bằng vuốt; sắp xếp chỉ bằng kéo.
why_bad: Không khám phá được, không dùng được với switch control/bàn phím; 2.5.1, 2.5.7.
detect:
  method: manual
fix:
- int.swipe-actions
- int.drag-and-drop
- int.long-press
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Gesture-only Action · Thao tác chỉ bằng cử chỉ

## Tổng quan

Hành động chỉ làm được bằng vuốt, nhấn giữ, kéo hoặc cử chỉ nhiều ngón.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Xóa chỉ bằng vuốt; sắp xếp chỉ bằng kéo.

**Vì sao tệ:** Không khám phá được, không dùng được với switch control/bàn phím; 2.5.1, 2.5.7.

**Phát hiện:** manual

**Sửa bằng:** `int.swipe-actions`, `int.drag-and-drop`, `int.long-press`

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

Chưa có reference đã duyệt. Thử `uid refs anti.gesture-only-action --all`.
