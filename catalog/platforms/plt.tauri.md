---
id: plt.tauri
kind: platform
name: Tauri
name_vi: Tauri
aliases:
- tauri app
- rust desktop
summary: Lightweight desktop (and mobile) apps using the OS webview + Rust core; same native-feel rules as Electron, plus webview differences.
summary_vi: App desktop (và mobile) nhẹ dùng webview của OS + lõi Rust; cùng luật “cảm giác native” như Electron, thêm khác biệt giữa các webview.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- desktop-app
platforms:
- windows
- macos
- linux
form_factors:
- desktop
input_modes:
- pointer
- keyboard
tags:
- platform
- desktop
- cross-platform
use_when:
- cần bundle nhỏ, khởi động nhanh
avoid_when:
- cần đúng một engine render trên mọi OS
related:
- plt.electron
- cmp.window
- plt.windows-fluent
- plt.macos
anti_patterns:
- anti.web-chrome-in-desktop-app
sources:
- title: Tauri Documentation
  url: https://v2.tauri.app/
  type: guideline
maintainers:
- '@bynne2602'
version_covered: Tauri 2.x
navigation_model: Như ứng dụng desktop theo OS đích.
system_components:
- menu API
- WebviewWindow
- dialog/fs plugins
- tray
- notification plugin
metrics:
  webview: WebView2 (Windows), WKWebView (macOS), WebKitGTK (Linux) — test CSS trên cả ba
must_follow:
- test giao diện trên cả 3 webview (khác biệt CSS/font)
- menu native + phím tắt theo OS
- cấu hình capabilities/permissions tối thiểu
- không UI trình duyệt
checklist:
- Test 3 webview
- Permissions tối thiểu
---

# Tauri · Tauri

## Tổng quan

App desktop (và mobile) nhẹ dùng webview của OS + lõi Rust; cùng luật “cảm giác native” như Electron, thêm khác biệt giữa các webview.

Tóm tắt bằng lời của repo, không trích nguyên văn; đọc bản gốc ở mục nguồn.

## Khi nào dùng / không dùng

**Dùng khi**

- cần bundle nhỏ, khởi động nhanh

**Không dùng khi**

- cần đúng một engine render trên mọi OS

## Giải phẫu & biến thể

**Phiên bản:** Tauri 2.x

**Mô hình điều hướng:** Như ứng dụng desktop theo OS đích.

**Component hệ thống:** menu API, WebviewWindow, dialog/fs plugins, tray, notification plugin

**Số đo:**
- webview: WebView2 (Windows), WKWebView (macOS), WebKitGTK (Linux) — test CSS trên cả ba

**Bắt buộc tuân theo:**
- test giao diện trên cả 3 webview (khác biệt CSS/font)
- menu native + phím tắt theo OS
- cấu hình capabilities/permissions tối thiểu
- không UI trình duyệt

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Test 3 webview
- [ ] Permissions tối thiểu

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs plt.tauri --all`.
