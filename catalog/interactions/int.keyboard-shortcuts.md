---
id: int.keyboard-shortcuts
kind: interaction
name: Keyboard Shortcuts
name_vi: Phím tắt
aliases:
- hotkeys
- accelerators
- shortcuts
summary: Platform-correct shortcuts for frequent commands, discoverable in menus/tooltips and remappable for single keys.
summary_vi: Phím tắt đúng quy ước nền tảng cho lệnh hay dùng, hiển thị trong menu/tooltip, cho đổi nếu là phím đơn.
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
- web
- windows
- macos
- linux
form_factors:
- desktop
- tablet
input_modes:
- keyboard
tags:
- keyboard
- productivity
- desktop
use_when:
- web app, desktop app, editor
avoid_when:
- chiếm phím tắt của trình duyệt/OS (Ctrl+W, ⌘Q)
related:
- ptn.command-palette
- cmp.menu-bar
- int.focus-management
- lay.ide-like
anti_patterns:
- anti.hover-only-disclosure
platform_overrides:
  macos:
    notes:
    - ⌘ là modifier chính; ⌥ cho biến thể; hiển thị ký hiệu ⌘⇧⌥⌃
  windows:
    notes:
    - Ctrl; Alt cho menu; F-keys phổ biến (F2 đổi tên)
a11y:
- '2.1.4 Character Key Shortcuts: phím đơn phải tắt/đổi được'
- không phá IME khi đang gõ (kiểm isComposing)
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WCAG 2.2 — 2.1.4 Character Key Shortcuts
  url: https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html
  type: spec
  accessed: '2026-11-28'
  note: Phím tắt một ký tự phải tắt/đổi được hoặc chỉ khi có focus.
maintainers:
- '@bynne2602'
gesture: 'tổ hợp phím: ⌘ (macOS) / Ctrl (Windows/Linux); phím đơn (j/k, /) chỉ khi không focus ô nhập'
affordance: hiện phím tắt cạnh lệnh trong menu, tooltip; màn ? liệt kê tất cả
feedback:
  visual: lệnh chạy + toast nếu không thấy kết quả ngay
conflicts:
- phím tắt trình duyệt, IME tiếng Việt (Telex dùng phím chữ)
discoverability: trung bình — cần bảng phím tắt (?)
checklist:
- Đúng modifier theo OS
- Có bảng phím tắt
- Không chặn IME
---

# Keyboard Shortcuts · Phím tắt

## Tổng quan

Phím tắt đúng quy ước nền tảng cho lệnh hay dùng, hiển thị trong menu/tooltip, cho đổi nếu là phím đơn.

## Khi nào dùng / không dùng

**Dùng khi**

- web app, desktop app, editor

**Không dùng khi**

- chiếm phím tắt của trình duyệt/OS (Ctrl+W, ⌘Q)

## Giải phẫu & biến thể

**Thao tác:** tổ hợp phím: ⌘ (macOS) / Ctrl (Windows/Linux); phím đơn (j/k, /) chỉ khi không focus ô nhập

**Gợi ý thao tác (affordance):** hiện phím tắt cạnh lệnh trong menu, tooltip; màn ? liệt kê tất cả

**Phản hồi:** visual: lệnh chạy + toast nếu không thấy kết quả ngay

**Xung đột:**
- phím tắt trình duyệt, IME tiếng Việt (Telex dùng phím chữ)

**Khả năng khám phá:** trung bình — cần bảng phím tắt (?)

## Theo nền tảng

- **macOS**: ⌘ là modifier chính; ⌥ cho biến thể; hiển thị ký hiệu ⌘⇧⌥⌃
- **Windows**: Ctrl; Alt cho menu; F-keys phổ biến (F2 đổi tên)

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- 2.1.4 Character Key Shortcuts: phím đơn phải tắt/đổi được
- không phá IME khi đang gõ (kiểm isComposing)

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Đúng modifier theo OS
- [ ] Có bảng phím tắt
- [ ] Không chặn IME

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs int.keyboard-shortcuts --all`.
