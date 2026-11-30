---
id: ptn.pricing
kind: pattern
name: Pricing Table
name_vi: Bảng giá
aliases:
- plans
- pricing page
- gói cước
- bảng giá
summary: Compare 2–4 plans with one highlighted, billing toggle, feature comparison and FAQ.
summary_vi: So sánh 2–4 gói, làm nổi một gói, có toggle tháng/năm, bảng so sánh tính năng và FAQ.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
- web-app
platforms:
- any
form_factors:
- any
input_modes:
- touch
- pointer
- keyboard
industries:
- saas
- any
themes:
- light
- dark
- high-contrast
tags:
- marketing
- saas
- conversion
use_when:
- sản phẩm có nhiều gói
avoid_when:
- giá theo báo giá riêng → CTA “Liên hệ”
related:
- lay.landing-page
- ind.saas
- cmp.accordion
anti_patterns:
- anti.multiple-primary-cta
- anti.hidden-costs
references:
- ref-000001
- ref-000012
- ref-000054
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
problem: Người dùng không biết gói nào hợp với mình và lo phí ẩn.
solution: 3 cột với gói khuyến nghị nổi bật, giá + chu kỳ rõ ràng, 3–5 lợi ích chính mỗi gói, bảng so sánh đầy đủ bên dưới, FAQ về thanh toán/hủy.
steps:
- Toggle tháng/năm (hiện % tiết kiệm)
- 'Thẻ gói: tên, đối tượng, giá, CTA, lợi ích'
- Bảng so sánh chi tiết
- FAQ + đảm bảo hoàn tiền
components:
- cmp.card
- cmp.segmented-control
- cmp.button
- cmp.accordion
- cmp.badge
variants:
- 3 gói
- freemium + pro
- usage-based slider
copy_guidelines:
- 'giá kèm đơn vị: “199.000 ₫/tháng, thanh toán theo năm”'
- 'CTA theo gói: “Dùng miễn phí”, “Dùng thử Pro 14 ngày”'
metrics:
- chuyển đổi theo gói
- '% chọn năm'
checklist:
- Một gói nổi bật
- Nêu rõ chu kỳ thanh toán
- Có FAQ hủy/hoàn tiền
---

# Pricing Table · Bảng giá

## Tổng quan

So sánh 2–4 gói, làm nổi một gói, có toggle tháng/năm, bảng so sánh tính năng và FAQ.

## Khi nào dùng / không dùng

**Dùng khi**

- sản phẩm có nhiều gói

**Không dùng khi**

- giá theo báo giá riêng → CTA “Liên hệ”

## Giải phẫu & biến thể

**Vấn đề:** Người dùng không biết gói nào hợp với mình và lo phí ẩn.

**Giải pháp:** 3 cột với gói khuyến nghị nổi bật, giá + chu kỳ rõ ràng, 3–5 lợi ích chính mỗi gói, bảng so sánh đầy đủ bên dưới, FAQ về thanh toán/hủy.

**Các bước:**
1. Toggle tháng/năm (hiện % tiết kiệm)
2. Thẻ gói: tên, đối tượng, giá, CTA, lợi ích
3. Bảng so sánh chi tiết
4. FAQ + đảm bảo hoàn tiền

**Component:** `cmp.card`, `cmp.segmented-control`, `cmp.button`, `cmp.accordion`, `cmp.badge`

**Biến thể:**
- 3 gói
- freemium + pro
- usage-based slider

**Viết nội dung:**
- giá kèm đơn vị: “199.000 ₫/tháng, thanh toán theo năm”
- CTA theo gói: “Dùng miễn phí”, “Dùng thử Pro 14 ngày”

**Đo hiệu quả:** chuyển đổi theo gói; % chọn năm

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Một gói nổi bật
- [ ] Nêu rõ chu kỳ thanh toán
- [ ] Có FAQ hủy/hoàn tiền

## Reference tiêu biểu

- `ref-000001` — Lumen — landing SaaS AI (demo tự viết)
- `ref-000012` — Section landing: lưới tính năng có icon
- `ref-000054` — Maples Solicitors — 3 lối vào theo loại khách và phí công khai
