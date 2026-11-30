---
id: ptn.section-configurator
kind: pattern
name: Product Configurator
name_vi: Bộ cấu hình sản phẩm
aliases:
- configurator
- build your own
- tuỳ chỉnh sản phẩm
summary: Product Configurator section.
summary_vi: Chọn tuỳ chọn sản phẩm với ảnh lớn cập nhật và giá trực tiếp.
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
themes:
- light
- dark
- high-contrast
tags:
- section
- marketing
- ecommerce
use_when:
- ô tô, nội thất, kính, xe đạp, đồ may đo
avoid_when:
- —
related:
- lay.landing-page
- ind.automotive
anti_patterns:
- anti.ai-generic-look
references:
- ref-000076
- ref-000078
- ref-000079
- ref-000080
- ref-000081
sources:
- title: Smashing Magazine — Designing a perfect responsive configurator
  url: https://www.smashingmagazine.com/2018/02/designing-a-perfect-responsive-configurator/
  type: article
  accessed: '2026-11-28'
- title: ColorWhistle — Automotive brand websites
  url: https://colorwhistle.com/automotive-brand-websites/
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Quá nhiều tuỳ chọn, giá chỉ biết ở cuối.
solution: Bắt đầu từ preset, ảnh lớn, ≤ 2 cấp điều hướng, giá cập nhật dính.
steps:
- preset mặc định
- ảnh lớn đổi theo chọn
- tóm tắt giá dính
- lưu/chia sẻ cấu hình
components:
- cmp.segmented-control
- cmp.chip
- cmp.image
- cmp.sticky-cta-bar
variants:
- step-by-step
- all-options side panel
- presets by use case
- hotspots on image
- 'Ví dụ thật: Tesla (giá cập nhật khi cấu hình)'
- 'Ví dụ thật: Ford, Ray-Ban, Bugaboo (preset theo nhu cầu)'
- 'Ví dụ thật: BMW (prev/next dưới đáy trên mobile)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
implementations:
  html-css:
    path: examples/golden/07-auto-configurator-darktech/index.html
    lang: html
---

# Product Configurator · Bộ cấu hình sản phẩm

## Tổng quan

Chọn tuỳ chọn sản phẩm với ảnh lớn cập nhật và giá trực tiếp.

## Khi nào dùng / không dùng

**Dùng khi**

- ô tô, nội thất, kính, xe đạp, đồ may đo

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Quá nhiều tuỳ chọn, giá chỉ biết ở cuối.

**Giải pháp:** Bắt đầu từ preset, ảnh lớn, ≤ 2 cấp điều hướng, giá cập nhật dính.

**Các bước:**
1. preset mặc định
2. ảnh lớn đổi theo chọn
3. tóm tắt giá dính
4. lưu/chia sẻ cấu hình

**Component:** `cmp.segmented-control`, `cmp.chip`, `cmp.image`, `cmp.sticky-cta-bar`

**Biến thể:**
- step-by-step
- all-options side panel
- presets by use case
- hotspots on image
- Ví dụ thật: Tesla (giá cập nhật khi cấu hình)
- Ví dụ thật: Ford, Ray-Ban, Bugaboo (preset theo nhu cầu)
- Ví dụ thật: BMW (prev/next dưới đáy trên mobile)

**Viết nội dung:**
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**html-css** — xem `examples/golden/07-auto-configurator-darktech/index.html`

## Checklist

- [ ] Nội dung thật, không số liệu bịa
- [ ] Ổn ở 390px

## Reference tiêu biểu

- `ref-000076` — Tesla — giá cập nhật trực tiếp khi cấu hình, giao diện tối giản
- `ref-000078` — Kia India — xem xe 360°, so sánh giá
- `ref-000079` — Ford configurator — preset theo năm/thị trường/công suất/ngân sách
- `ref-000080` — Bugaboo — mặc định đề xuất; tab dọc trên màn hẹp
- `ref-000081` — Timbuk2 — drawer + stepper trước/sau
