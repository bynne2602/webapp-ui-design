---
id: ux.cognitive-load
kind: ux
name: Cognitive Load
name_vi: Tải nhận thức
aliases:
- mental effort
- memory load
- quá tải thông tin
summary: 'Minimise what users must remember or compute: chunk content, keep context visible, use defaults.'
summary_vi: 'Giảm thứ người dùng phải nhớ hoặc tính: chia nhỏ nội dung, giữ ngữ cảnh hiển thị, dùng mặc định.'
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- ux
- cognitive
- core
use_when:
- flow nhiều bước, dashboard, form
avoid_when:
- —
related:
- ux.hicks-law
- ptn.checkout
- ux.nielsen-heuristics
anti_patterns:
- anti.hidden-costs
- anti.chart-junk
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Minimize Cognitive Load
  url: https://www.nngroup.com/articles/minimize-cognitive-load/
  type: research
  accessed: '2026-11-28'
  note: Bỏ trang trí thừa, dùng mô hình quen thuộc, giảm phải nhớ và quyết định.
maintainers:
- '@bynne2602'
principle: 'Bộ nhớ làm việc có hạn: chia nhóm 3–5, hiện thông tin cần ngay tại chỗ cần, không bắt nhớ giữa các màn.'
evidence: Lý thuyết tải nhận thức (Sweller, 1988); “recognition over recall” (Nielsen).
apply_checklist:
- tóm tắt đơn hàng luôn hiện khi checkout
- 'chia số dài: 0912 345 678'
- mặc định hợp lý
- một việc mỗi màn trên mobile
checklist:
- Không bắt nhớ giữa các màn
---

# Cognitive Load · Tải nhận thức

## Tổng quan

Giảm thứ người dùng phải nhớ hoặc tính: chia nhỏ nội dung, giữ ngữ cảnh hiển thị, dùng mặc định.

## Khi nào dùng / không dùng

**Dùng khi**

- flow nhiều bước, dashboard, form

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Nguyên lý:** Bộ nhớ làm việc có hạn: chia nhóm 3–5, hiện thông tin cần ngay tại chỗ cần, không bắt nhớ giữa các màn.

**Cơ sở:** Lý thuyết tải nhận thức (Sweller, 1988); “recognition over recall” (Nielsen).

**Áp dụng:**
- tóm tắt đơn hàng luôn hiện khi checkout
- chia số dài: 0912 345 678
- mặc định hợp lý
- một việc mỗi màn trên mobile

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Không bắt nhớ giữa các màn

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ux.cognitive-load --all`.
