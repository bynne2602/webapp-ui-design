---
id: int.drag-and-drop
kind: interaction
name: Drag and Drop
name_vi: Kéo thả
aliases:
- dnd
- reorder
- sortable
- kéo để sắp xếp
summary: Move or reorder items by dragging, with clear drop targets and a non-drag alternative.
summary_vi: Di chuyển hoặc sắp xếp mục bằng kéo, có vùng thả rõ ràng và cách thay thế không cần kéo.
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
- any
form_factors:
- any
tags:
- interaction
- productivity
- desktop
use_when:
- kanban, sắp xếp, upload file, editor
avoid_when:
- là cách duy nhất
related:
- lay.desktop-editor
- int.keyboard-shortcuts
- int.long-press
anti_patterns:
- anti.gesture-only-action
a11y:
- '2.5.7 Dragging Movements (AA): có cách một chạm (nút lên/xuống, menu Di chuyển tới…)'
- thông báo vị trí mới qua aria-live
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 2.5.7 Dragging Movements
  url: https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html
  type: spec
  accessed: '2026-11-28'
  note: Mọi kéo thả có cách thay thế bằng một lần chạm/nhấp.
maintainers:
- '@bynne2602'
gesture: 'pointer: nhấn + kéo; touch: long-press rồi kéo; keyboard: Space nhấc, mũi tên di chuyển, Space thả'
affordance: tay nắm (⋮⋮) hiện khi hover/focus; con trỏ grab
feedback:
  visual: bóng nâng, placeholder chỗ trống, vùng thả sáng
  haptic: khi nhấc/thả (mobile)
conflicts:
- cuộn trên touch
- chọn văn bản
discoverability: trung bình; thêm gợi ý “Kéo để sắp xếp”
checklist:
- Có nút thay thế
- Bàn phím làm được
---

# Drag and Drop · Kéo thả

## Tổng quan

Di chuyển hoặc sắp xếp mục bằng kéo, có vùng thả rõ ràng và cách thay thế không cần kéo.

## Khi nào dùng / không dùng

**Dùng khi**

- kanban, sắp xếp, upload file, editor

**Không dùng khi**

- là cách duy nhất

## Giải phẫu & biến thể

**Thao tác:** pointer: nhấn + kéo; touch: long-press rồi kéo; keyboard: Space nhấc, mũi tên di chuyển, Space thả

**Gợi ý thao tác (affordance):** tay nắm (⋮⋮) hiện khi hover/focus; con trỏ grab

**Phản hồi:** visual: bóng nâng, placeholder chỗ trống, vùng thả sáng; haptic: khi nhấc/thả (mobile)

**Xung đột:**
- cuộn trên touch
- chọn văn bản

**Khả năng khám phá:** trung bình; thêm gợi ý “Kéo để sắp xếp”

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- 2.5.7 Dragging Movements (AA): có cách một chạm (nút lên/xuống, menu Di chuyển tới…)
- thông báo vị trí mới qua aria-live

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Có nút thay thế
- [ ] Bàn phím làm được

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs int.drag-and-drop --all`.
