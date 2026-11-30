---
id: ptn.section-donation
kind: pattern
name: Donation Form
name_vi: Khối quyên góp
aliases:
- donate
- quyên góp
summary: Donation Form section.
summary_vi: Form quyên góp ngắn có mức gợi ý, định kỳ/một lần, minh bạch tác động.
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
- nonprofit
use_when:
- phi lợi nhuận, quỹ, cộng đồng
avoid_when:
- —
related:
- lay.landing-page
- ind.nonprofit
anti_patterns:
- anti.ai-generic-look
references:
- ref-000056
- ref-000057
- ref-000059
sources:
- title: Donorbox — Best nonprofit websites
  url: https://donorbox.org/nonprofit-blog/great-nonprofit-websites
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Quyên góp nhiều bước, không biết tiền đi đâu.
solution: Mức gợi ý kèm tác động (“200.000 ₫ = 1 bữa ăn cho 10 em”), một lần/hằng tháng, ≤ 3 bước.
steps:
- chọn tần suất
- mức gợi ý + tự nhập
- thanh toán
- cảm ơn + chia sẻ
components:
- cmp.segmented-control
- cmp.text-field
- cmp.button
variants:
- inline hero form
- 3-step
- goal progress
- 'Ví dụ thật: Charity: water (form ở trang chủ)'
- 'Ví dụ thật: Irish Red Cross (3 bước)'
- 'Ví dụ thật: Make-A-Wish (mức gợi ý)'
copy_guidelines:
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung
checklist:
- Nội dung thật, không số liệu bịa
- Ổn ở 390px
implementations:
  html-css:
    path: examples/golden/04-nonprofit-playful/index.html
    lang: html
---

# Donation Form · Khối quyên góp

## Tổng quan

Form quyên góp ngắn có mức gợi ý, định kỳ/một lần, minh bạch tác động.

## Khi nào dùng / không dùng

**Dùng khi**

- phi lợi nhuận, quỹ, cộng đồng

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Quyên góp nhiều bước, không biết tiền đi đâu.

**Giải pháp:** Mức gợi ý kèm tác động (“200.000 ₫ = 1 bữa ăn cho 10 em”), một lần/hằng tháng, ≤ 3 bước.

**Các bước:**
1. chọn tần suất
2. mức gợi ý + tự nhập
3. thanh toán
4. cảm ơn + chia sẻ

**Component:** `cmp.segmented-control`, `cmp.text-field`, `cmp.button`

**Biến thể:**
- inline hero form
- 3-step
- goal progress
- Ví dụ thật: Charity: water (form ở trang chủ)
- Ví dụ thật: Irish Red Cross (3 bước)
- Ví dụ thật: Make-A-Wish (mức gợi ý)

**Viết nội dung:**
- tiêu đề nói kết quả cho khách, không nói tính năng chung chung

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**html-css** — xem `examples/golden/04-nonprofit-playful/index.html`

## Checklist

- [ ] Nội dung thật, không số liệu bịa
- [ ] Ổn ở 390px

## Reference tiêu biểu

- `ref-000056` — charity: water — form quyên góp ngay trang chủ, kèm video
- `ref-000057` — Irish Red Cross — kêu gọi khẩn trên trang chủ; form quyên góp 3 bước
- `ref-000059` — Make-A-Wish International — mức quyên góp gợi ý; trang tác động riêng
