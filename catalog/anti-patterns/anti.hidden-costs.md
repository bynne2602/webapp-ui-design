---
id: anti.hidden-costs
kind: anti-pattern
name: Hidden Costs
name_vi: Chi phí ẩn
summary: Fees revealed only at the last checkout step.
summary_vi: Phí chỉ lộ ra ở bước thanh toán cuối.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- dark-pattern
- ecommerce
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.checkout
- ptn.pricing
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Deceptive Patterns — Hidden costs
  url: https://www.deceptive.design/types/hidden-costs
  type: research
  accessed: '2026-11-28'
  note: Hiện đủ phí ngay từ đầu, không dồn tới bước cuối.
maintainers:
- '@bynne2602'
symptom: Giá sản phẩm khác xa tổng tiền; phí dịch vụ xuất hiện cuối.
why_bad: Dark pattern hàng đầu gây bỏ giỏ; vi phạm quy định niêm yết giá ở nhiều nước.
detect:
  method: manual
fix:
- ptn.checkout
- ptn.pricing
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Hidden Costs · Chi phí ẩn

## Tổng quan

Phí chỉ lộ ra ở bước thanh toán cuối.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Giá sản phẩm khác xa tổng tiền; phí dịch vụ xuất hiện cuối.

**Vì sao tệ:** Dark pattern hàng đầu gây bỏ giỏ; vi phạm quy định niêm yết giá ở nhiều nước.

**Phát hiện:** manual

**Sửa bằng:** `ptn.checkout`, `ptn.pricing`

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

Chưa có reference đã duyệt. Thử `uid refs anti.hidden-costs --all`.
