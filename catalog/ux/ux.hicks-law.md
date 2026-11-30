---
id: ux.hicks-law
kind: ux
name: Hick's Law
name_vi: Định luật Hick
aliases:
- hick-hyman
- choice overload
- quá nhiều lựa chọn
summary: Decision time grows with the number and complexity of choices; reduce, group and recommend.
summary_vi: Thời gian quyết định tăng theo số lượng và độ phức tạp của lựa chọn; hãy giảm, nhóm và gợi ý.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- ux
- decision
- cognitive
use_when:
- menu, bảng giá, onboarding, bộ lọc
avoid_when:
- —
related:
- ux.progressive-disclosure
- ptn.pricing
- ptn.search-filter
- ux.cognitive-load
anti_patterns:
- anti.multiple-primary-cta
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Laws of UX — Hick's Law
  url: https://lawsofux.com/hicks-law/
  type: article
  accessed: '2026-11-28'
  note: Giảm số lựa chọn khi cần nhanh, chia bước, làm nổi lựa chọn khuyến nghị.
maintainers:
- '@bynne2602'
principle: Ít lựa chọn hơn, có gợi ý mặc định, nhóm theo chủ đề, tiết lộ dần.
evidence: Hick & Hyman (1952–53).
apply_checklist:
- bảng giá 3 gói + 1 nổi bật
- menu chính ≤ 7 mục
- mặc định thông minh
- tìm kiếm cho danh sách dài
checklist:
- Có lựa chọn mặc định
---

# Hick's Law · Định luật Hick

## Tổng quan

Thời gian quyết định tăng theo số lượng và độ phức tạp của lựa chọn; hãy giảm, nhóm và gợi ý.

## Khi nào dùng / không dùng

**Dùng khi**

- menu, bảng giá, onboarding, bộ lọc

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Nguyên lý:** Ít lựa chọn hơn, có gợi ý mặc định, nhóm theo chủ đề, tiết lộ dần.

**Cơ sở:** Hick & Hyman (1952–53).

**Áp dụng:**
- bảng giá 3 gói + 1 nổi bật
- menu chính ≤ 7 mục
- mặc định thông minh
- tìm kiếm cho danh sách dài

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Có lựa chọn mặc định

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ux.hicks-law --all`.
