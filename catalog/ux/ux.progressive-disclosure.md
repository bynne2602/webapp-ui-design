---
id: ux.progressive-disclosure
kind: ux
name: Progressive Disclosure
name_vi: Tiết lộ dần
aliases:
- advanced options
- show more
- hiện dần
summary: Show the essentials first and reveal advanced options on demand.
summary_vi: Hiện phần cốt lõi trước, mở tùy chọn nâng cao khi người dùng cần.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- ux
- complexity
- content
use_when:
- form nhiều tùy chọn, cài đặt, tính năng nâng cao
avoid_when:
- thông tin bắt buộc để quyết định
related:
- cmp.accordion
- ux.hicks-law
- ptn.onboarding
anti_patterns:
- anti.hover-only-disclosure
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Progressive Disclosure
  url: https://www.nngroup.com/articles/progressive-disclosure/
  type: research
  accessed: '2026-11-28'
  note: Hiện cốt lõi trước, nâng cao ở màn phụ; tối đa 2 cấp.
maintainers:
- '@bynne2602'
principle: '80% người dùng chỉ cần 20% tùy chọn: để phần còn lại sau một bước mở rõ ràng.'
evidence: Nielsen Norman Group; thực hành phổ biến trong các design system lớn.
apply_checklist:
- “Tùy chọn nâng cao” thu gọn
- wizard cho tác vụ dài
- giữ trạng thái mở/đóng
checklist:
- Mặc định đủ dùng
---

# Progressive Disclosure · Tiết lộ dần

## Tổng quan

Hiện phần cốt lõi trước, mở tùy chọn nâng cao khi người dùng cần.

## Khi nào dùng / không dùng

**Dùng khi**

- form nhiều tùy chọn, cài đặt, tính năng nâng cao

**Không dùng khi**

- thông tin bắt buộc để quyết định

## Giải phẫu & biến thể

**Nguyên lý:** 80% người dùng chỉ cần 20% tùy chọn: để phần còn lại sau một bước mở rõ ràng.

**Cơ sở:** Nielsen Norman Group; thực hành phổ biến trong các design system lớn.

**Áp dụng:**
- “Tùy chọn nâng cao” thu gọn
- wizard cho tác vụ dài
- giữ trạng thái mở/đóng

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Mặc định đủ dùng

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ux.progressive-disclosure --all`.
