---
id: anti.ai-generic-look
kind: anti-pattern
name: Generic AI Look
name_vi: Giao diện “chất AI” chung chung
aliases:
- ai slop
- template look
- chất AI phèn
summary: Default-looking UI with purple gradients, three identical icon cards, vague headlines and fake metrics.
summary_vi: 'Giao diện mặc định kiểu AI: gradient tím-hồng, 3 card icon giống hệt nhau, tiêu đề sáo rỗng, số liệu bịa.'
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- visual
- marketing
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.section-hero
- ptn.section-bento
- ux.visual-hierarchy
sources:
- title: webapp-ui-design — visual rubric
  url: own:skill/references/visual-rubric.md
  type: own
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
symptom: Gradient tím/hồng làm nền hero; 3–6 card icon-tiêu đề-mô tả đồng dạng là toàn bộ nội dung; tiêu đề “Nâng tầm/Unlock/Elevate”; số tròn
  10x/99%; avatar testimonial ngẫu nhiên; emoji làm icon; mọi thứ căn giữa.
why_bad: Không phân biệt được thương hiệu, không cho thấy sản phẩm, khách không tin; người dùng đã quen nhận ra và bỏ qua.
detect:
  method: manual
  note: uid critique + rubric câu 5 (tiết chế màu) và câu 1 (tiêu điểm 3 giây); so với references/design-directions.md
fix:
- ptn.section-hero
- ptn.section-bento
- ux.visual-hierarchy
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Generic AI Look · Giao diện “chất AI” chung chung

## Tổng quan

Giao diện mặc định kiểu AI: gradient tím-hồng, 3 card icon giống hệt nhau, tiêu đề sáo rỗng, số liệu bịa.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Gradient tím/hồng làm nền hero; 3–6 card icon-tiêu đề-mô tả đồng dạng là toàn bộ nội dung; tiêu đề “Nâng tầm/Unlock/Elevate”; số tròn 10x/99%; avatar testimonial ngẫu nhiên; emoji làm icon; mọi thứ căn giữa.

**Vì sao tệ:** Không phân biệt được thương hiệu, không cho thấy sản phẩm, khách không tin; người dùng đã quen nhận ra và bỏ qua.

**Phát hiện:** manual (uid critique + rubric câu 5 (tiết chế màu) và câu 1 (tiêu điểm 3 giây); so với references/design-directions.md)

**Sửa bằng:** `ptn.section-hero`, `ptn.section-bento`, `ux.visual-hierarchy`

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

Chưa có reference đã duyệt. Thử `uid refs anti.ai-generic-look --all`.
