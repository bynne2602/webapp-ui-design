---
id: ind.productivity
kind: industry
name: Productivity Tools
name_vi: Công cụ năng suất
aliases:
- tools
- workspace
- notes app
- project management
- quản lý công việc
summary: 'Speed and flow: keyboard-first, instant feedback, undo everywhere, dense but quiet UI, offline-safe.'
summary_vi: 'Tốc độ và mạch làm việc: ưu tiên bàn phím, phản hồi tức thì, hoàn tác ở mọi nơi, UI dày nhưng yên tĩnh, an toàn khi offline.'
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
industries:
- productivity
tags:
- industry
- productivity
- desktop
use_when:
- ghi chú, quản lý dự án, email, lịch, editor
avoid_when:
- —
related:
- lay.ide-like
- lay.desktop-editor
- int.keyboard-shortcuts
- fnd.density
anti_patterns:
- anti.infinite-spinner
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
user_expectations:
- phím tắt + command palette
- tự lưu, không mất dữ liệu
- đồng bộ đa thiết bị
- tùy chỉnh mật độ, dark mode
trust_signals:
- trạng thái lưu/đồng bộ hiển thị
- xuất dữ liệu
- lịch sử phiên bản
data_density: compact
color_semantics:
  nhãn: màu nhãn người dùng chọn kèm tên
must_have_patterns:
- ptn.command-palette
- ptn.undo
- ptn.empty-state
- ptn.settings
forbidden:
- modal xác nhận cho mọi thao tác nhỏ
- animation chậm hơn 250ms cho phản hồi
industry_constraints:
  motion:
    notes:
    - phản hồi UI ≤ 200ms, ưu tiên tức thì
checklist:
- Phím tắt
- Tự lưu
- Hoàn tác
---

# Productivity Tools · Công cụ năng suất

## Tổng quan

Tốc độ và mạch làm việc: ưu tiên bàn phím, phản hồi tức thì, hoàn tác ở mọi nơi, UI dày nhưng yên tĩnh, an toàn khi offline.

## Khi nào dùng / không dùng

**Dùng khi**

- ghi chú, quản lý dự án, email, lịch, editor

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- phím tắt + command palette
- tự lưu, không mất dữ liệu
- đồng bộ đa thiết bị
- tùy chỉnh mật độ, dark mode

**Tín hiệu tin cậy:**
- trạng thái lưu/đồng bộ hiển thị
- xuất dữ liệu
- lịch sử phiên bản

**Mật độ dữ liệu:** compact

**Ngữ nghĩa màu:** nhãn: màu nhãn người dùng chọn kèm tên

**Pattern bắt buộc:** `ptn.command-palette`, `ptn.undo`, `ptn.empty-state`, `ptn.settings`

**Cấm:**
- modal xác nhận cho mọi thao tác nhỏ
- animation chậm hơn 250ms cho phản hồi

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Phím tắt
- [ ] Tự lưu
- [ ] Hoàn tác

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.productivity --all`.
