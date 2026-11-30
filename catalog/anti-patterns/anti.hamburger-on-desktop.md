---
id: anti.hamburger-on-desktop
kind: anti-pattern
name: Hamburger on Desktop
name_vi: Hamburger trên desktop
summary: Navigation collapsed into a menu icon on wide screens.
summary_vi: Điều hướng thu vào icon menu trên màn hình rộng.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- navigation
- desktop
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- cmp.top-app-bar
- cmp.sidebar
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Hamburger Menus Hurt UX Metrics
  url: https://www.nngroup.com/articles/hamburger-menus/
  type: research
  accessed: '2026-11-28'
  note: Desktop không giấu điều hướng chính; mobile chỉ giấu khi > 4 mục.
maintainers:
- '@bynne2602'
symptom: ≥ 1024px mà link chính vẫn nằm trong ☰.
why_bad: Thêm một cú bấm, giấu cấu trúc site; có chỗ thì hiện ra.
detect:
  method: visual
  rule: responsive
fix:
- cmp.top-app-bar
- cmp.sidebar
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Hamburger on Desktop · Hamburger trên desktop

## Tổng quan

Điều hướng thu vào icon menu trên màn hình rộng.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** ≥ 1024px mà link chính vẫn nằm trong ☰.

**Vì sao tệ:** Thêm một cú bấm, giấu cấu trúc site; có chỗ thì hiện ra.

**Phát hiện:** visual — luật `responsive`

**Sửa bằng:** `cmp.top-app-bar`, `cmp.sidebar`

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

Chưa có reference đã duyệt. Thử `uid refs anti.hamburger-on-desktop --all`.
