---
id: anti.web-chrome-in-desktop-app
kind: anti-pattern
name: Web Chrome in Desktop App
name_vi: Lộ chất web trong app desktop
summary: 'Desktop app behaves like a web page: no native menu, browser context menu, selectable UI text.'
summary_vi: 'App desktop cư xử như trang web: không có menu native, context menu trình duyệt, chữ UI bôi đen được.'
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- desktop
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- plt.electron
- plt.tauri
- cmp.window
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
symptom: Menu HTML giả, kéo được ảnh logo ra ngoài, Ctrl+R reload app.
why_bad: Cảm giác rẻ, sai quy ước OS, phím tắt hệ thống không chạy.
detect:
  method: manual
fix:
- plt.electron
- plt.tauri
- cmp.window
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Web Chrome in Desktop App · Lộ chất web trong app desktop

## Tổng quan

App desktop cư xử như trang web: không có menu native, context menu trình duyệt, chữ UI bôi đen được.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Menu HTML giả, kéo được ảnh logo ra ngoài, Ctrl+R reload app.

**Vì sao tệ:** Cảm giác rẻ, sai quy ước OS, phím tắt hệ thống không chạy.

**Phát hiện:** manual

**Sửa bằng:** `plt.electron`, `plt.tauri`, `cmp.window`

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

Chưa có reference đã duyệt. Thử `uid refs anti.web-chrome-in-desktop-app --all`.
