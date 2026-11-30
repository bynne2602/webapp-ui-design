---
id: ux.nielsen-heuristics
kind: ux
name: Nielsen's 10 Heuristics
name_vi: 10 nguyên tắc Nielsen
aliases:
- usability heuristics
- heuristic evaluation
- 10 heuristics
summary: Ten broad usability rules (status visibility, real-world match, control, consistency, error prevention…) used for audits.
summary_vi: Mười nguyên tắc khả dụng tổng quát (hiển thị trạng thái, khớp thế giới thực, quyền kiểm soát, nhất quán, ngăn lỗi…) dùng khi audit.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- ux
- audit
- core
use_when:
- audit-ui, review thiết kế
avoid_when:
- —
related:
- ptn.undo
- ptn.form-validation
- ptn.error-state
- ux.cognitive-load
anti_patterns:
- anti.blank-screen-no-guidance
- anti.infinite-spinner
sources:
- title: 10 Usability Heuristics for User Interface Design
  url: https://www.nngroup.com/articles/ten-usability-heuristics/
  type: article
maintainers:
- '@bynne2602'
principle: 'Tóm tắt bằng lời của repo: (1) luôn cho biết đang xảy ra gì; (2) dùng ngôn ngữ người dùng; (3) có lối thoát và hoàn tác; (4) nhất
  quán với nền tảng; (5) ngăn lỗi trước khi báo lỗi; (6) cho nhận ra thay vì bắt nhớ; (7) có lối tắt cho người thành thạo; (8) tối giản thứ không
  cần; (9) thông báo lỗi giúp sửa; (10) trợ giúp đúng ngữ cảnh.'
evidence: Jakob Nielsen (1994), Nielsen Norman Group.
apply_checklist:
- mỗi thao tác có phản hồi trạng thái
- có Hoàn tác / Hủy
- thuật ngữ thống nhất
- lỗi nêu cách sửa
- phím tắt cho thao tác lặp
checklist:
- Chấm đủ 10 mục khi audit
---

# Nielsen's 10 Heuristics · 10 nguyên tắc Nielsen

## Tổng quan

Mười nguyên tắc khả dụng tổng quát (hiển thị trạng thái, khớp thế giới thực, quyền kiểm soát, nhất quán, ngăn lỗi…) dùng khi audit.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review thiết kế

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Nguyên lý:** Tóm tắt bằng lời của repo: (1) luôn cho biết đang xảy ra gì; (2) dùng ngôn ngữ người dùng; (3) có lối thoát và hoàn tác; (4) nhất quán với nền tảng; (5) ngăn lỗi trước khi báo lỗi; (6) cho nhận ra thay vì bắt nhớ; (7) có lối tắt cho người thành thạo; (8) tối giản thứ không cần; (9) thông báo lỗi giúp sửa; (10) trợ giúp đúng ngữ cảnh.

**Cơ sở:** Jakob Nielsen (1994), Nielsen Norman Group.

**Áp dụng:**
- mỗi thao tác có phản hồi trạng thái
- có Hoàn tác / Hủy
- thuật ngữ thống nhất
- lỗi nêu cách sửa
- phím tắt cho thao tác lặp

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Chấm đủ 10 mục khi audit

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ux.nielsen-heuristics --all`.
