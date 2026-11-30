---
id: fnd.density
kind: foundation
name: Density
name_vi: Mật độ hiển thị
aliases:
- compact mode
- comfortable
- information density
- mật độ
summary: Compact / comfortable / spacious modes adjusting control height, padding and type size by context.
summary_vi: Chế độ compact / comfortable / spacious điều chỉnh chiều cao control, padding và cỡ chữ theo ngữ cảnh.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
themes:
- light
- dark
- high-contrast
tags:
- spacing
- dashboard
- tokens
use_when:
- dashboard, bảng, app chuyên nghiệp cần nhiều dữ liệu
avoid_when:
- 'touch-first: không xuống dưới 44px vùng chạm'
related:
- fnd.spacing-scale
- cmp.data-table
- lay.saas-dashboard
- a11y.target-size
anti_patterns:
- anti.tiny-touch-target
tokens:
- size.control
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Microsoft Learn — Content layout and spacing
  url: https://learn.microsoft.com/en-us/windows/apps/design/style/spacing
  type: guideline
  accessed: '2026-11-28'
  note: 8 epx giữa nút, 12 epx giữa control và nhãn, 16 epx lề bề mặt.
maintainers:
- '@bynne2602'
scale:
- mode: compact
  control: 32px
  row: 32–36px
  chữ: 13–14px
  hợp: admin, trading, IDE
- mode: comfortable
  control: 40px
  row: 48px
  chữ: 14–16px
  hợp: SaaS mặc định
- mode: spacious
  control: 48px
  row: 56px+
  chữ: 16–18px
  hợp: marketing, consumer, touch
rules:
- density chỉ đổi spacing/size, không đổi màu hay chữ của nhãn
- touch luôn giữ vùng chạm ≥ 44px dù hiển thị compact
- cho người dùng chọn density trong bảng
token_group: size.control
checklist:
- Giữ vùng chạm trên touch
---

# Density · Mật độ hiển thị

## Tổng quan

Chế độ compact / comfortable / spacious điều chỉnh chiều cao control, padding và cỡ chữ theo ngữ cảnh.

## Khi nào dùng / không dùng

**Dùng khi**

- dashboard, bảng, app chuyên nghiệp cần nhiều dữ liệu

**Không dùng khi**

- touch-first: không xuống dưới 44px vùng chạm

## Giải phẫu & biến thể

| mode | control | row | chữ | hợp |
|---|---|---|---|---|
| compact | 32px | 32–36px | 13–14px | admin, trading, IDE |
| comfortable | 40px | 48px | 14–16px | SaaS mặc định |
| spacious | 48px | 56px+ | 16–18px | marketing, consumer, touch |

**Luật:**
- density chỉ đổi spacing/size, không đổi màu hay chữ của nhãn
- touch luôn giữ vùng chạm ≥ 44px dù hiển thị compact
- cho người dùng chọn density trong bảng

**Nhóm token:** `size.control`

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Giữ vùng chạm trên touch

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.density --all`.
