---
id: anti.layout-shift-on-load
kind: anti-pattern
name: Layout Shift on Load
name_vi: Nhảy bố cục khi tải
summary: Content jumps as images, fonts, ads or async data load.
summary_vi: Nội dung nhảy khi ảnh, font, quảng cáo hoặc dữ liệu tải xong.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- performance
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- cmp.image
- cmp.skeleton
- plt.web
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: web.dev — Cumulative Layout Shift
  url: https://web.dev/articles/cls
  type: guideline
  accessed: '2026-11-28'
  note: CLS ≤ 0,1 ở p75; giữ chỗ cho ảnh, video, font, quảng cáo.
maintainers:
- '@bynne2602'
symptom: CLS > 0.1, ảnh không width/height, banner chèn trên đầu.
why_bad: Bấm nhầm, khó đọc, giảm điểm Core Web Vitals.
detect:
  method: visual
  rule: cls
fix:
- cmp.image
- cmp.skeleton
- plt.web
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Layout Shift on Load · Nhảy bố cục khi tải

## Tổng quan

Nội dung nhảy khi ảnh, font, quảng cáo hoặc dữ liệu tải xong.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** CLS > 0.1, ảnh không width/height, banner chèn trên đầu.

**Vì sao tệ:** Bấm nhầm, khó đọc, giảm điểm Core Web Vitals.

**Phát hiện:** visual — luật `cls`

**Sửa bằng:** `cmp.image`, `cmp.skeleton`, `plt.web`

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

Chưa có reference đã duyệt. Thử `uid refs anti.layout-shift-on-load --all`.
