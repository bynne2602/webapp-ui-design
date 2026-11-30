---
id: ptn.command-palette
kind: pattern
name: Command Palette
name_vi: Bảng lệnh
aliases:
- cmd+k
- ctrl+k
- quick open
- spotlight
- omnibox
summary: Keyboard-invoked searchable list of commands and destinations (⌘K / Ctrl+K).
summary_vi: Danh sách lệnh và điểm đến tìm được, gọi bằng bàn phím (⌘K / Ctrl+K).
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- web-app
- desktop-app
platforms:
- web
- windows
- macos
- linux
form_factors:
- desktop
- tablet
input_modes:
- keyboard
- pointer
themes:
- light
- dark
- high-contrast
tags:
- search
- keyboard
- productivity
- desktop
use_when:
- web app / desktop có nhiều lệnh, người dùng thường xuyên
avoid_when:
- website marketing
- app mobile
related:
- int.keyboard-shortcuts
- cmp.search-field
- cmp.menu-bar
- lay.ide-like
anti_patterns:
- anti.hover-only-disclosure
a11y:
- mẫu combobox + listbox
- phím tắt có thể đổi (2.1.4 nếu là phím đơn)
references:
- ref-000009
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WAI-ARIA APG — Combobox Pattern
  url: https://www.w3.org/WAI/ARIA/apg/patterns/combobox/
  type: spec
  accessed: '2026-11-28'
  note: Focus ở ô nhập, aria-activedescendant, ↓ mở, Esc đóng.
maintainers:
- '@bynne2602'
problem: Người dùng thành thạo mất thời gian đi qua menu nhiều cấp.
solution: Một ô tìm toàn cục gọi bằng phím tắt, khớp mờ (fuzzy), nhóm theo loại, hiện phím tắt từng lệnh, gần đây lên đầu.
steps:
- ⌘K / Ctrl+K mở
- gõ → lọc fuzzy
- ↑↓ chọn, Enter chạy
- Esc đóng, focus về chỗ cũ
components:
- cmp.dialog
- cmp.search-field
- cmp.list
variants:
- lệnh + điều hướng
- có tham số (lệnh 2 bước)
- scoped (trong tài liệu)
metrics:
- '% lệnh chạy qua palette ở người dùng thường xuyên'
checklist:
- Phím tắt đúng OS
- Hiện phím tắt cạnh lệnh
- Fuzzy match có dấu/không dấu
---

# Command Palette · Bảng lệnh

## Tổng quan

Danh sách lệnh và điểm đến tìm được, gọi bằng bàn phím (⌘K / Ctrl+K).

## Khi nào dùng / không dùng

**Dùng khi**

- web app / desktop có nhiều lệnh, người dùng thường xuyên

**Không dùng khi**

- website marketing
- app mobile

## Giải phẫu & biến thể

**Vấn đề:** Người dùng thành thạo mất thời gian đi qua menu nhiều cấp.

**Giải pháp:** Một ô tìm toàn cục gọi bằng phím tắt, khớp mờ (fuzzy), nhóm theo loại, hiện phím tắt từng lệnh, gần đây lên đầu.

**Các bước:**
1. ⌘K / Ctrl+K mở
2. gõ → lọc fuzzy
3. ↑↓ chọn, Enter chạy
4. Esc đóng, focus về chỗ cũ

**Component:** `cmp.dialog`, `cmp.search-field`, `cmp.list`

**Biến thể:**
- lệnh + điều hướng
- có tham số (lệnh 2 bước)
- scoped (trong tài liệu)

**Đo hiệu quả:** % lệnh chạy qua palette ở người dùng thường xuyên

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- mẫu combobox + listbox
- phím tắt có thể đổi (2.1.4 nếu là phím đơn)

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Phím tắt đúng OS
- [ ] Hiện phím tắt cạnh lệnh
- [ ] Fuzzy match có dấu/không dấu

## Reference tiêu biểu

- `ref-000009` — Overlay: context menu, command palette
