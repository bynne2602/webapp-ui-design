---
id: plt.electron
kind: platform
name: Electron
name_vi: Electron
aliases:
- electron app
- desktop web app
summary: 'Web tech desktop apps that must feel native per OS: real menus, window chrome, shortcuts, file handling, performance.'
summary_vi: 'App desktop bằng công nghệ web nhưng phải có cảm giác native theo từng OS: menu thật, khung cửa sổ, phím tắt, xử lý file, hiệu năng.'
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
- team web làm desktop app
avoid_when:
- app cần nhẹ/khởi động nhanh → cân nhắc plt.tauri
related:
- cmp.window
- plt.macos
- plt.windows-fluent
- lay.desktop-editor
anti_patterns:
- anti.web-chrome-in-desktop-app
sources:
- title: Electron Documentation
  url: https://www.electronjs.org/docs/latest/
  type: guideline
maintainers:
- '@bynne2602'
version_covered: Electron hiện hành (Chromium mới)
navigation_model: 'Theo OS đích: macOS menu bar + ⌘; Windows/Linux menu trong cửa sổ + Ctrl.'
system_components:
- Menu.setApplicationMenu
- BrowserWindow (titleBarStyle, trafficLightPosition)
- dialog (file)
- Notification
- Tray
- nativeTheme
metrics:
  khởi động: hiện cửa sổ khi ready-to-show, tránh màn trắng
  bộ nhớ: theo dõi, tránh nhiều BrowserWindow ẩn
must_follow:
- menu ứng dụng thật theo OS (không menu HTML giả)
- phím tắt theo OS (⌘ vs Ctrl)
- nút cửa sổ đúng phía; custom title bar có vùng kéo (-webkit-app-region)
- theo nativeTheme sáng/tối
- không có UI trình duyệt (thanh URL, context menu mặc định, kéo ảnh ra ngoài)
- 'bảo mật: contextIsolation, không bật nodeIntegration cho nội dung từ xa'
checklist:
- Menu native
- Không màn trắng khi mở
- contextIsolation
---

# Electron · Electron

## Tổng quan

App desktop bằng công nghệ web nhưng phải có cảm giác native theo từng OS: menu thật, khung cửa sổ, phím tắt, xử lý file, hiệu năng.

Tóm tắt bằng lời của repo, không trích nguyên văn; đọc bản gốc ở mục nguồn.

## Khi nào dùng / không dùng

**Dùng khi**

- team web làm desktop app

**Không dùng khi**

- app cần nhẹ/khởi động nhanh → cân nhắc plt.tauri

## Giải phẫu & biến thể

**Phiên bản:** Electron hiện hành (Chromium mới)

**Mô hình điều hướng:** Theo OS đích: macOS menu bar + ⌘; Windows/Linux menu trong cửa sổ + Ctrl.

**Component hệ thống:** Menu.setApplicationMenu, BrowserWindow (titleBarStyle, trafficLightPosition), dialog (file), Notification, Tray, nativeTheme

**Số đo:**
- khởi động: hiện cửa sổ khi ready-to-show, tránh màn trắng
- bộ nhớ: theo dõi, tránh nhiều BrowserWindow ẩn

**Bắt buộc tuân theo:**
- menu ứng dụng thật theo OS (không menu HTML giả)
- phím tắt theo OS (⌘ vs Ctrl)
- nút cửa sổ đúng phía; custom title bar có vùng kéo (-webkit-app-region)
- theo nativeTheme sáng/tối
- không có UI trình duyệt (thanh URL, context menu mặc định, kéo ảnh ra ngoài)
- bảo mật: contextIsolation, không bật nodeIntegration cho nội dung từ xa

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Menu native
- [ ] Không màn trắng khi mở
- [ ] contextIsolation

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs plt.electron --all`.
