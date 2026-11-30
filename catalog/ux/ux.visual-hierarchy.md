---
id: ux.visual-hierarchy
kind: ux
name: Visual Hierarchy
name_vi: Phân cấp thị giác
aliases:
- hierarchy
- emphasis
- thứ bậc thị giác
summary: Order elements by importance using size, weight, contrast, position and space so the eye lands on the right thing first.
summary_vi: Sắp xếp theo độ quan trọng bằng kích thước, độ đậm, tương phản, vị trí và khoảng trống để mắt nhìn đúng chỗ trước.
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
- core
use_when:
- mọi màn hình; trục chấm 1 của audit
avoid_when:
- —
related:
- ux.gestalt
- fnd.type-scale
- lay.landing-page
- anti.multiple-primary-cta
anti_patterns:
- anti.multiple-primary-cta
- anti.low-contrast-text
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Visual Hierarchy in UX
  url: https://www.nngroup.com/articles/visual-hierarchy-ux-definition/
  type: research
  accessed: '2026-11-28'
  note: Dẫn mắt bằng tương phản, kích thước, nhóm; giới hạn số màu.
maintainers:
- '@bynne2602'
principle: Mỗi màn hình có đúng một điểm vào; mọi thứ khác lùi lại theo bậc.
evidence: Nghiên cứu eye-tracking cho thấy người dùng lướt theo mẫu F/Z trên trang nhiều chữ; nghiên cứu template bán chạy (webflow-research) cho thấy H1 lớn, 1 CTA, nhịp section rõ.
apply_checklist:
- 'squint test: nheo mắt vẫn thấy tiêu đề và CTA'
- ≤ 3 cấp nhấn mạnh trên một màn
- một nút primary
- khoảng trắng tách nhóm trước khi dùng đường kẻ
checklist:
- Squint test
---

# Visual Hierarchy · Phân cấp thị giác

## Tổng quan

Sắp xếp theo độ quan trọng bằng kích thước, độ đậm, tương phản, vị trí và khoảng trống để mắt nhìn đúng chỗ trước.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi màn hình; trục chấm 1 của audit

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Nguyên lý:** Mỗi màn hình có đúng một điểm vào; mọi thứ khác lùi lại theo bậc.

**Cơ sở:** Nghiên cứu eye-tracking cho thấy người dùng lướt theo mẫu F/Z trên trang nhiều chữ; nghiên cứu template bán chạy (webflow-research) cho thấy H1 lớn, 1 CTA, nhịp section rõ.

**Áp dụng:**
- squint test: nheo mắt vẫn thấy tiêu đề và CTA
- ≤ 3 cấp nhấn mạnh trên một màn
- một nút primary
- khoảng trắng tách nhóm trước khi dùng đường kẻ

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Squint test

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ux.visual-hierarchy --all`.
