---
id: ptn.checkout
kind: pattern
name: Checkout
name_vi: Thanh toán
aliases:
- payment flow
- cart
- giỏ hàng
- đặt hàng
summary: Short, trustworthy path from cart to paid order with guest checkout, clear totals and local payment methods.
summary_vi: 'Con đường ngắn và đáng tin từ giỏ hàng tới đơn đã thanh toán: mua không cần tài khoản, tổng tiền rõ, phương thức thanh toán địa phương.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
- web-app
- pwa
- native-app
- desktop-app
platforms:
- any
form_factors:
- any
input_modes:
- touch
- pointer
- keyboard
industries:
- ecommerce
- travel
- food-beverage
- any
themes:
- light
- dark
- high-contrast
tags:
- ecommerce
- payment
- conversion
use_when:
- bán hàng, đặt dịch vụ, nạp tiền
avoid_when:
- —
related:
- ind.ecommerce
- ptn.form-validation
- ux.cognitive-load
- cmp.timeline
anti_patterns:
- anti.forced-account-creation
- anti.hidden-costs
- anti.confirmshaming
platform_overrides:
  ios:
    notes:
    - Apple Pay button theo quy định thương hiệu; hàng số hóa trong app phải dùng In-App Purchase
  android:
    notes:
    - Google Pay; hàng số hóa dùng Play Billing
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Baymard — Cart & Checkout Usability Research
  url: https://baymard.com/research/checkout-usability
  type: research
  accessed: '2026-11-28'
  note: Bỏ giỏ khoảng 70%; giảm ma sát ở luồng thanh toán, nhất là số trường form.
maintainers:
- '@bynne2602'
problem: Bỏ giỏ hàng vì phí bất ngờ, bắt tạo tài khoản, form dài, thiếu phương thức thanh toán quen thuộc.
solution: Hiện tổng chi phí (ship, thuế) sớm, cho mua khách, tự điền địa chỉ, ví/QR phổ biến lên đầu, tóm tắt đơn dính bên cạnh, xác nhận rõ ràng.
steps:
- Giỏ hàng (sửa số lượng, mã giảm giá)
- Thông tin nhận hàng (autocomplete địa chỉ)
- Giao hàng (phí + ngày dự kiến)
- Thanh toán (thẻ, ví, QR chuyển khoản, COD)
- Xác nhận + mã đơn + theo dõi (cmp.timeline)
components:
- cmp.text-field
- cmp.select
- cmp.button
- cmp.timeline
- cmp.banner
variants:
- 1 trang
- nhiều bước có stepper
- express checkout (Apple Pay/Google Pay)
copy_guidelines:
- 'giá VND: 1.250.000 ₫'
- 'nút cuối nêu số tiền: “Thanh toán 1.250.000 ₫”'
metrics:
- tỉ lệ hoàn tất checkout
- bỏ giỏ theo bước
checklist:
- Không bắt tạo tài khoản
- Phí hiện trước bước thanh toán
- Nút nêu số tiền
- Có COD/QR nếu thị trường VN
---

# Checkout · Thanh toán

## Tổng quan

Con đường ngắn và đáng tin từ giỏ hàng tới đơn đã thanh toán: mua không cần tài khoản, tổng tiền rõ, phương thức thanh toán địa phương.

## Khi nào dùng / không dùng

**Dùng khi**

- bán hàng, đặt dịch vụ, nạp tiền

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Bỏ giỏ hàng vì phí bất ngờ, bắt tạo tài khoản, form dài, thiếu phương thức thanh toán quen thuộc.

**Giải pháp:** Hiện tổng chi phí (ship, thuế) sớm, cho mua khách, tự điền địa chỉ, ví/QR phổ biến lên đầu, tóm tắt đơn dính bên cạnh, xác nhận rõ ràng.

**Các bước:**
1. Giỏ hàng (sửa số lượng, mã giảm giá)
2. Thông tin nhận hàng (autocomplete địa chỉ)
3. Giao hàng (phí + ngày dự kiến)
4. Thanh toán (thẻ, ví, QR chuyển khoản, COD)
5. Xác nhận + mã đơn + theo dõi (cmp.timeline)

**Component:** `cmp.text-field`, `cmp.select`, `cmp.button`, `cmp.timeline`, `cmp.banner`

**Biến thể:**
- 1 trang
- nhiều bước có stepper
- express checkout (Apple Pay/Google Pay)

**Viết nội dung:**
- giá VND: 1.250.000 ₫
- nút cuối nêu số tiền: “Thanh toán 1.250.000 ₫”

**Đo hiệu quả:** tỉ lệ hoàn tất checkout; bỏ giỏ theo bước

## Theo nền tảng

- **iOS / iPadOS**: Apple Pay button theo quy định thương hiệu; hàng số hóa trong app phải dùng In-App Purchase
- **Android**: Google Pay; hàng số hóa dùng Play Billing

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Không bắt tạo tài khoản
- [ ] Phí hiện trước bước thanh toán
- [ ] Nút nêu số tiền
- [ ] Có COD/QR nếu thị trường VN

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.checkout --all`.
