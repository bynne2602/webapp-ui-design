---
id: ux.gestalt
kind: ux
name: Gestalt Principles
name_vi: Nguyên lý Gestalt
aliases:
- proximity
- similarity
- common region
- gần nhau
summary: Proximity, similarity, common region, continuity and closure make groups visible without extra chrome.
summary_vi: Gần nhau, giống nhau, chung vùng, liên tục và khép kín giúp thấy nhóm mà không cần thêm khung.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- ux
- layout
- grouping
use_when:
- nhóm field, card, menu
avoid_when:
- —
related:
- fnd.spacing-scale
- ux.visual-hierarchy
- cmp.card
anti_patterns:
- anti.nested-cards
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Proximity Principle
  url: https://www.nngroup.com/articles/gestalt-proximity/
  type: research
  accessed: '2026-11-28'
  note: Đặt phần tử liên quan gần nhau, dùng khoảng trắng tách nhóm; kiểm lại trên màn nhỏ.
maintainers:
- '@bynne2602'
principle: Phần tử gần nhau và giống nhau được hiểu là một nhóm; dùng khoảng cách trước, khung sau.
evidence: Tâm lý học tri giác Gestalt (đầu thế kỷ 20), được dùng rộng trong thiết kế giao diện.
apply_checklist:
- label gần ô của nó hơn ô khác
- khoảng trong nhóm < khoảng giữa nhóm (fnd.spacing-scale)
- cùng chức năng → cùng hình thức
- tránh card lồng card để tạo nhóm
checklist:
- Khoảng cách thể hiện nhóm
---

# Gestalt Principles · Nguyên lý Gestalt

## Tổng quan

Gần nhau, giống nhau, chung vùng, liên tục và khép kín giúp thấy nhóm mà không cần thêm khung.

## Khi nào dùng / không dùng

**Dùng khi**

- nhóm field, card, menu

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Nguyên lý:** Phần tử gần nhau và giống nhau được hiểu là một nhóm; dùng khoảng cách trước, khung sau.

**Cơ sở:** Tâm lý học tri giác Gestalt (đầu thế kỷ 20), được dùng rộng trong thiết kế giao diện.

**Áp dụng:**
- label gần ô của nó hơn ô khác
- khoảng trong nhóm < khoảng giữa nhóm (fnd.spacing-scale)
- cùng chức năng → cùng hình thức
- tránh card lồng card để tạo nhóm

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Khoảng cách thể hiện nhóm

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ux.gestalt --all`.
