---
id: ind.fintech
kind: industry
name: Fintech / Banking
name_vi: Tài chính / ngân hàng
aliases:
- banking
- finance
- payments
- ví điện tử
- chứng khoán
summary: 'Trust first: precise numbers, explicit confirmation of money movement, security cues, calm color semantics.'
summary_vi: 'Tin cậy trước hết: số chính xác, xác nhận rõ khi chuyển tiền, tín hiệu bảo mật, màu có ngữ nghĩa điềm tĩnh.'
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
industries:
- fintech
tags:
- industry
- fintech
- trust
use_when:
- ngân hàng, ví, đầu tư, cho vay, bảo hiểm
avoid_when:
- —
related:
- sty.corporate-trust
- cmp.data-table
- cmp.chart
- cmp.otp-input
- fnd.data-viz-color
anti_patterns:
- anti.color-only-status
- anti.hidden-costs
- anti.confirmshaming
tokens:
- color.finance.gain
- color.finance.loss
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
user_expectations:
- số dư và giao dịch hiện ngay, chính xác tới đồng
- chuyển tiền có màn xác nhận (người nhận, số tiền, phí) trước khi thực hiện
- đăng nhập nhanh bằng sinh trắc học
- ẩn số dư khi cần (riêng tư nơi công cộng)
trust_signals:
- giấy phép / cơ quan quản lý
- 'bảo mật: khóa, sinh trắc, OTP'
- lịch sử giao dịch đầy đủ, xuất sao kê
- hỗ trợ 24/7 dễ tìm
regulations:
- KYC/eKYC theo quy định ngân hàng nhà nước (VN)
- PCI DSS cho dữ liệu thẻ
- Nghị định 13/2023 bảo vệ dữ liệu cá nhân
data_density: comfortable
color_semantics:
  tăng/giảm (quốc tế): xanh lá tăng, đỏ giảm
  bảng giá chứng khoán VN: xanh tăng, đỏ giảm, vàng tham chiếu, tím trần, xanh lam sàn (token color.finance.*)
  Trung Quốc: 'ngược: đỏ tăng, xanh giảm — đọc đúng thị trường'
  lỗi vs giảm giá: không dùng cùng đỏ cho lỗi hệ thống và số âm cạnh nhau
must_have_patterns:
- ptn.authentication
- ptn.form-validation
- ptn.undo
- ptn.error-state
- ptn.notifications
forbidden:
- chuyển tiền một chạm không có xác nhận
- làm tròn số tiền hiển thị trong giao dịch
- dark pattern ép mua bảo hiểm/khoản vay kèm
- màu tăng/giảm chỉ bằng màu (phải có ▲▼ và dấu +/−)
industry_constraints:
  component:
    notes:
    - số dùng tabular-nums, căn phải; tiền VND đủ chữ số và ký hiệu ₫
  cmp.button:
    notes:
    - 'nút xác nhận chuyển tiền nêu số tiền: “Chuyển 2.000.000 ₫”'
  pattern:
    notes:
    - hành động tiền tệ không hoàn tác được → xác nhận + sinh trắc, không dùng toast hoàn tác
checklist:
- Xác nhận trước khi chuyển tiền
- Số tabular
- Màu tăng/giảm đúng thị trường + có mũi tên
---

# Fintech / Banking · Tài chính / ngân hàng

## Tổng quan

Tin cậy trước hết: số chính xác, xác nhận rõ khi chuyển tiền, tín hiệu bảo mật, màu có ngữ nghĩa điềm tĩnh.

## Khi nào dùng / không dùng

**Dùng khi**

- ngân hàng, ví, đầu tư, cho vay, bảo hiểm

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- số dư và giao dịch hiện ngay, chính xác tới đồng
- chuyển tiền có màn xác nhận (người nhận, số tiền, phí) trước khi thực hiện
- đăng nhập nhanh bằng sinh trắc học
- ẩn số dư khi cần (riêng tư nơi công cộng)

**Tín hiệu tin cậy:**
- giấy phép / cơ quan quản lý
- bảo mật: khóa, sinh trắc, OTP
- lịch sử giao dịch đầy đủ, xuất sao kê
- hỗ trợ 24/7 dễ tìm

**Quy định cần biết:**
- KYC/eKYC theo quy định ngân hàng nhà nước (VN)
- PCI DSS cho dữ liệu thẻ
- Nghị định 13/2023 bảo vệ dữ liệu cá nhân

**Mật độ dữ liệu:** comfortable

**Ngữ nghĩa màu:** tăng/giảm (quốc tế): xanh lá tăng, đỏ giảm; bảng giá chứng khoán VN: xanh tăng, đỏ giảm, vàng tham chiếu, tím trần, xanh lam sàn (token color.finance.*); Trung Quốc: ngược: đỏ tăng, xanh giảm — đọc đúng thị trường; lỗi vs giảm giá: không dùng cùng đỏ cho lỗi hệ thống và số âm cạnh nhau

**Pattern bắt buộc:** `ptn.authentication`, `ptn.form-validation`, `ptn.undo`, `ptn.error-state`, `ptn.notifications`

**Cấm:**
- chuyển tiền một chạm không có xác nhận
- làm tròn số tiền hiển thị trong giao dịch
- dark pattern ép mua bảo hiểm/khoản vay kèm
- màu tăng/giảm chỉ bằng màu (phải có ▲▼ và dấu +/−)

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Xác nhận trước khi chuyển tiền
- [ ] Số tabular
- [ ] Màu tăng/giảm đúng thị trường + có mũi tên

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.fintech --all`.
