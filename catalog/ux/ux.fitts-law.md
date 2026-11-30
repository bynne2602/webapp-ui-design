---
id: ux.fitts-law
kind: ux
name: Fitts's Law
name_vi: Định luật Fitts
aliases:
- fitts
- target size law
- kích thước mục tiêu
summary: 'Time to hit a target grows with distance and shrinks with size: make frequent targets big and close.'
summary_vi: 'Thời gian chạm mục tiêu tăng theo khoảng cách và giảm theo kích thước: mục hay dùng phải to và gần.'
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- ux
- touch
- target
use_when:
- đặt nút, menu, vùng chạm
avoid_when:
- —
related:
- a11y.target-size
- cmp.button
- cmp.tab-bar
anti_patterns:
- anti.tiny-touch-target
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Fitts's Law in UX
  url: https://www.nngroup.com/articles/fitts-law/
  type: research
  accessed: '2026-11-28'
  note: Mục tiêu lớn hơn và gần hơn; mép màn hình là mục tiêu vô hạn với chuột.
maintainers:
- '@bynne2602'
principle: Mục tiêu quan trọng lớn hơn, gần điểm bắt đầu thao tác hơn; mép và góc màn hình là mục tiêu “vô hạn” với chuột.
evidence: Paul Fitts (1954), mô hình được kiểm chứng rộng rãi trong HCI.
apply_checklist:
- nút chính trong vùng ngón cái trên phone
- vùng chạm ≥ 44–48px (touch)
- menu ngữ cảnh mở gần con trỏ
- tách xa hành động phá hủy khỏi hành động thường
checklist:
- Vùng chạm đủ lớn
---

# Fitts's Law · Định luật Fitts

## Tổng quan

Thời gian chạm mục tiêu tăng theo khoảng cách và giảm theo kích thước: mục hay dùng phải to và gần.

## Khi nào dùng / không dùng

**Dùng khi**

- đặt nút, menu, vùng chạm

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Nguyên lý:** Mục tiêu quan trọng lớn hơn, gần điểm bắt đầu thao tác hơn; mép và góc màn hình là mục tiêu “vô hạn” với chuột.

**Cơ sở:** Paul Fitts (1954), mô hình được kiểm chứng rộng rãi trong HCI.

**Áp dụng:**
- nút chính trong vùng ngón cái trên phone
- vùng chạm ≥ 44–48px (touch)
- menu ngữ cảnh mở gần con trỏ
- tách xa hành động phá hủy khỏi hành động thường

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Vùng chạm đủ lớn

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ux.fitts-law --all`.
