---
id: anti.forced-account-creation
kind: anti-pattern
name: Forced Account Creation
name_vi: Bắt tạo tài khoản
summary: Requiring sign-up before showing value or completing purchase.
summary_vi: Bắt đăng ký trước khi thấy giá trị hoặc mua hàng.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- conversion
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.checkout
- ptn.authentication
- ptn.onboarding
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Deceptive Patterns — Forced action
  url: https://www.deceptive.design/types/forced-action
  type: research
  accessed: '2026-11-28'
  note: Không ép làm thêm việc để đổi lấy điều người dùng cần; cho từ chối rõ ràng.
maintainers:
- '@bynne2602'
symptom: Checkout không có “mua không cần tài khoản”.
why_bad: Tăng bỏ giỏ; Apple có thể từ chối app bắt đăng nhập không cần thiết.
detect:
  method: manual
fix:
- ptn.checkout
- ptn.authentication
- ptn.onboarding
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Forced Account Creation · Bắt tạo tài khoản

## Tổng quan

Bắt đăng ký trước khi thấy giá trị hoặc mua hàng.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Checkout không có “mua không cần tài khoản”.

**Vì sao tệ:** Tăng bỏ giỏ; Apple có thể từ chối app bắt đăng nhập không cần thiết.

**Phát hiện:** manual

**Sửa bằng:** `ptn.checkout`, `ptn.authentication`, `ptn.onboarding`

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

Chưa có reference đã duyệt. Thử `uid refs anti.forced-account-creation --all`.
