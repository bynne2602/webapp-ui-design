---
id: plt.web
kind: platform
name: Web Platform
name_vi: Nền tảng Web
aliases:
- browser
- web standards
- html
summary: Semantic HTML, progressive enhancement, responsive by capability, URL as state, performance budgets.
summary_vi: HTML ngữ nghĩa, tăng cường dần, responsive theo khả năng thiết bị, URL là trạng thái, ngân sách hiệu năng.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
- web-app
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
- core
use_when:
- mọi website/web app
avoid_when:
- —
related:
- plt.pwa
- a11y.wcag-22-aa
- fnd.grid-12-col
- int.hover-vs-touch
anti_patterns:
- anti.disabled-zoom
- anti.div-as-button
- anti.layout-shift-on-load
sources:
- title: web.dev — Core Web Vitals
  url: https://web.dev/articles/vitals
  type: guideline
- title: MDN Web Docs
  url: https://developer.mozilla.org/
  type: guideline
maintainers:
- '@bynne2602'
version_covered: Baseline 2024–2025 (Chrome, Safari, Firefox, Edge hiện hành)
navigation_model: Trang + URL; back của trình duyệt phải hoạt động; deep link mọi trạng thái quan trọng (tab, bộ lọc, trang).
system_components:
- <button>
- <a>
- <dialog>
- <details>
- <select>
- <input> các type
- popover attribute
- View Transitions
- container queries
metrics:
  vùng chạm: ≥ 24px (WCAG 2.5.8), 44px+ cho touch
  body: ≥ 16px trên mobile (tránh iOS tự zoom ô nhập)
  Core Web Vitals: LCP < 2.5s, INP < 200ms, CLS < 0.1
  viewport kiểm: 390 / 768 / 1280 / 1440
typography_system: 'font stack hệ thống hoặc web font variable, font-display: swap'
must_follow:
- dùng phần tử HTML đúng nghĩa trước ARIA
- back/forward và mở tab mới hoạt động đúng
- responsive theo container/khả năng nhập (hover, pointer), không chỉ theo width
- không chặn zoom
- tôn trọng prefers-color-scheme / reduced-motion / contrast
- trạng thái quan trọng nằm trong URL
checklist:
- CWV đạt
- Back hoạt động
- Không chặn zoom
---

# Web Platform · Nền tảng Web

## Tổng quan

HTML ngữ nghĩa, tăng cường dần, responsive theo khả năng thiết bị, URL là trạng thái, ngân sách hiệu năng.

Tóm tắt bằng lời của repo, không trích nguyên văn; đọc bản gốc ở mục nguồn.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi website/web app

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Phiên bản:** Baseline 2024–2025 (Chrome, Safari, Firefox, Edge hiện hành)

**Mô hình điều hướng:** Trang + URL; back của trình duyệt phải hoạt động; deep link mọi trạng thái quan trọng (tab, bộ lọc, trang).

**Component hệ thống:** <button>, <a>, <dialog>, <details>, <select>, <input> các type, popover attribute, View Transitions, container queries

**Số đo:**
- vùng chạm: ≥ 24px (WCAG 2.5.8), 44px+ cho touch
- body: ≥ 16px trên mobile (tránh iOS tự zoom ô nhập)
- Core Web Vitals: LCP < 2.5s, INP < 200ms, CLS < 0.1
- viewport kiểm: 390 / 768 / 1280 / 1440

**Typography:** font stack hệ thống hoặc web font variable, font-display: swap

**Bắt buộc tuân theo:**
- dùng phần tử HTML đúng nghĩa trước ARIA
- back/forward và mở tab mới hoạt động đúng
- responsive theo container/khả năng nhập (hover, pointer), không chỉ theo width
- không chặn zoom
- tôn trọng prefers-color-scheme / reduced-motion / contrast
- trạng thái quan trọng nằm trong URL

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] CWV đạt
- [ ] Back hoạt động
- [ ] Không chặn zoom

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs plt.web --all`.
