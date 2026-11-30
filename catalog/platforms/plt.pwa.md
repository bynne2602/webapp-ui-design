---
id: plt.pwa
kind: platform
name: Progressive Web App
name_vi: Ứng dụng web tiến bộ
aliases:
- pwa
- installable web app
- web app manifest
summary: 'Installable web app: manifest, service worker offline shell, app-like navigation, safe areas, honest permissions.'
summary_vi: 'Web app cài được: manifest, service worker có vỏ offline, điều hướng như app, safe area, xin quyền đúng mực.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- pwa
platforms:
- web
form_factors:
- phone
- tablet
- desktop
input_modes:
- touch
- pointer
- keyboard
tags:
- platform
- web
- mobile
use_when:
- muốn cài lên màn hình chính, offline, push
avoid_when:
- cần API native sâu (Bluetooth nền, widget hệ thống)
related:
- plt.web
- ptn.permission-request
- cmp.tab-bar
- ptn.error-state
anti_patterns:
- anti.permission-on-launch
sources:
- title: web.dev — Progressive Web Apps
  url: https://web.dev/explore/progressive-web-apps
  type: guideline
maintainers:
- '@bynne2602'
version_covered: Chrome/Edge/Safari hiện hành (iOS hỗ trợ push cho PWA đã cài từ 16.4)
navigation_model: 'display: standalone → không có thanh trình duyệt nên app phải tự có nút back/điều hướng; tab bar dưới trên mobile.'
system_components:
- Web App Manifest
- Service Worker
- Cache Storage
- Push API
- Badging API
- Web Share
- File System Access (desktop)
metrics:
  safe area: env(safe-area-inset-*) + viewport-fit=cover
  offline: vỏ app + trang offline có ích
must_follow:
- manifest có icon maskable, theme_color, start_url
- trang offline thân thiện
- có điều hướng back trong app khi standalone
- push chỉ xin sau thao tác người dùng
- tôn trọng safe area
checklist:
- Manifest đủ
- Offline page
- Back trong app
---

# Progressive Web App · Ứng dụng web tiến bộ

## Tổng quan

Web app cài được: manifest, service worker có vỏ offline, điều hướng như app, safe area, xin quyền đúng mực.

Tóm tắt bằng lời của repo, không trích nguyên văn; đọc bản gốc ở mục nguồn.

## Khi nào dùng / không dùng

**Dùng khi**

- muốn cài lên màn hình chính, offline, push

**Không dùng khi**

- cần API native sâu (Bluetooth nền, widget hệ thống)

## Giải phẫu & biến thể

**Phiên bản:** Chrome/Edge/Safari hiện hành (iOS hỗ trợ push cho PWA đã cài từ 16.4)

**Mô hình điều hướng:** display: standalone → không có thanh trình duyệt nên app phải tự có nút back/điều hướng; tab bar dưới trên mobile.

**Component hệ thống:** Web App Manifest, Service Worker, Cache Storage, Push API, Badging API, Web Share, File System Access (desktop)

**Số đo:**
- safe area: env(safe-area-inset-*) + viewport-fit=cover
- offline: vỏ app + trang offline có ích

**Bắt buộc tuân theo:**
- manifest có icon maskable, theme_color, start_url
- trang offline thân thiện
- có điều hướng back trong app khi standalone
- push chỉ xin sau thao tác người dùng
- tôn trọng safe area

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Manifest đủ
- [ ] Offline page
- [ ] Back trong app

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs plt.pwa --all`.
