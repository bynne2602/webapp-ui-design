---
id: ptn.multi-step-form
kind: pattern
name: Multi-step Form
name_vi: Form nhiều bước
aliases:
- wizard
- stepped form
- one question per page
- form từng bước
summary: Splits a long form into short steps with progress, saving, review and confirmation.
summary_vi: Chia form dài thành bước ngắn có tiến độ, lưu tạm, xem lại và xác nhận.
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
themes:
- light
- dark
- high-contrast
tags:
- form
- flow
- core
use_when:
- đăng ký dịch vụ, vay, bảo hiểm, đặt lịch khám, khai báo
avoid_when:
- form ≤ 5 ô → một trang
related:
- ptn.form-validation
- cmp.stepper
- ptn.checkout
- ind.government
anti_patterns:
- anti.placeholder-as-label
- anti.disabled-button-no-reason
a11y:
- focus vào tiêu đề bước mới
- error summary nhận focus khi có lỗi
references:
- ref-000053
- ref-000057
- ref-000105
sources:
- title: GOV.UK Design System
  url: https://design-system.service.gov.uk/
  type: guideline
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Form dài làm người dùng bỏ dở và sai nhiều.
solution: 'Mỗi bước một chủ đề (GOV.UK: một câu hỏi mỗi trang khi phức tạp), có bước Kiểm tra câu trả lời và trang xác nhận.'
steps:
- 'Trang bắt đầu: cần chuẩn bị gì, mất bao lâu'
- Các bước câu hỏi (cmp.stepper)
- Kiểm tra câu trả lời (summary list + nút Sửa)
- Gửi → trang xác nhận có mã tham chiếu
components:
- cmp.stepper
- cmp.text-field
- cmp.button
- cmp.banner
variants:
- one-question-per-page
- grouped steps
- task list (nhiều phần làm theo thứ tự bất kỳ)
copy_guidelines:
- nút “Tiếp tục”, cuối cùng “Gửi hồ sơ”
- báo lỗi bằng error summary đầu trang + lỗi inline
metrics:
- tỉ lệ hoàn thành theo bước
checklist:
- Có Quay lại không mất dữ liệu
- Có bước Kiểm tra
- Lưu tạm
implementations:
  kit: <div class="ui-dialog__body" data-ui-steps=""> <button class="ui-btn ui-btn--ghost ui-btn--icon ui-dialog__close" data-ui-dismiss="" aria-label="Đóng"><svg class="ui-icon" aria-hidden="true"><use href="#i-close"></use></svg></button> <div class="ui-lead__step"><h2 id="lead-h">Bạn đang tìm đồ cho phòng nào?</h2><p class="lede" style="margin:0">Chúng tôi gửi đúng mẫu bạn quan tâm, kèm mã giảm 10% cho đơn đầu.</p> <div class="ui-chips"><button class="ui-chip" aria-pressed="false">Phòng khách</button><button class="ui-chip" aria-pressed="false">Phòng ngủ</button><button class="ui-chip" aria-pressed="false">Bếp</button></div> <button class="ui-btn ui-btn--primary" data-next-step="">Tiếp tục</button></div> <div class="ui-lead__step" hidden=""><form data-lead="" class="ui-dialog__body" style="padding:0"> <h2>Nhận mã giảm 10%</h2><label class="field">Email<input type="email" required="" autocomplete="email"></label> <label class="chk"><input type="checkbox"> Tôi đồng ý nhận email về sản phẩm
    mới. Xem <a href="#">chính sách quyền riêng tư</a>.</label> <button class="ui-btn ui-btn--primary">Gửi mã cho tôi</button><button type="button" class="ui-btn ui-btn--ghost" data-ui-dismiss="">Không, cảm ơn</button></form></div> <div class="ui-lead__step" hidden=""><h2>Mã của bạn</h2><div class="ui-code"><span id="code">GOMOC10</span><button class="ui-btn ui-btn--sm" data-ui-copy="code"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-copy"></use></svg> Sao chép</button></div> <p class="lede" style="margin:0">Dùng cho đơn đầu tiên tới hết 31/12/2026.</p><button class="ui-btn" data-ui-dismiss="">Tiếp tục mua sắm</button></div> </div>
---

# Multi-step Form · Form nhiều bước

## Tổng quan

Chia form dài thành bước ngắn có tiến độ, lưu tạm, xem lại và xác nhận.

## Khi nào dùng / không dùng

**Dùng khi**

- đăng ký dịch vụ, vay, bảo hiểm, đặt lịch khám, khai báo

**Không dùng khi**

- form ≤ 5 ô → một trang

## Giải phẫu & biến thể

**Vấn đề:** Form dài làm người dùng bỏ dở và sai nhiều.

**Giải pháp:** Mỗi bước một chủ đề (GOV.UK: một câu hỏi mỗi trang khi phức tạp), có bước Kiểm tra câu trả lời và trang xác nhận.

**Các bước:**
1. Trang bắt đầu: cần chuẩn bị gì, mất bao lâu
2. Các bước câu hỏi (cmp.stepper)
3. Kiểm tra câu trả lời (summary list + nút Sửa)
4. Gửi → trang xác nhận có mã tham chiếu

**Component:** `cmp.stepper`, `cmp.text-field`, `cmp.button`, `cmp.banner`

**Biến thể:**
- one-question-per-page
- grouped steps
- task list (nhiều phần làm theo thứ tự bất kỳ)

**Viết nội dung:**
- nút “Tiếp tục”, cuối cùng “Gửi hồ sơ”
- báo lỗi bằng error summary đầu trang + lỗi inline

**Đo hiệu quả:** tỉ lệ hoàn thành theo bước

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- focus vào tiêu đề bước mới
- error summary nhận focus khi có lỗi

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<div class="ui-dialog__body" data-ui-steps=""> <button class="ui-btn ui-btn--ghost ui-btn--icon ui-dialog__close" data-ui-dismiss="" aria-label="Đóng"><svg class="ui-icon" aria-hidden="true"><use href="#i-close"></use></svg></button> <div class="ui-lead__step"><h2 id="lead-h">Bạn đang tìm đồ cho phòng nào?</h2><p class="lede" style="margin:0">Chúng tôi gửi đúng mẫu bạn quan tâm, kèm mã giảm 10% cho đơn đầu.</p> <div class="ui-chips"><button class="ui-chip" aria-pressed="false">Phòng khách</button><button class="ui-chip" aria-pressed="false">Phòng ngủ</button><button class="ui-chip" aria-pressed="false">Bếp</button></div> <button class="ui-btn ui-btn--primary" data-next-step="">Tiếp tục</button></div> <div class="ui-lead__step" hidden=""><form data-lead="" class="ui-dialog__body" style="padding:0"> <h2>Nhận mã giảm 10%</h2><label class="field">Email<input type="email" required="" autocomplete="email"></label> <label class="chk"><input type="checkbox"> Tôi đồng ý nhận email về sản phẩm mới. Xem <a href="#">chính sách quyền riêng tư</a>.</label> <button class="ui-btn ui-btn--primary">Gửi mã cho tôi</button><button type="button" class="ui-btn ui-btn--ghost" data-ui-dismiss="">Không, cảm ơn</button></form></div> <div class="ui-lead__step" hidden=""><h2>Mã của bạn</h2><div class="ui-code"><span id="code">GOMOC10</span><button class="ui-btn ui-btn--sm" data-ui-copy="code"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-copy"></use></svg> Sao chép</button></div> <p class="lede" style="margin:0">Dùng cho đơn đầu tiên tới hết 31/12/2026.</p><button class="ui-btn" data-ui-dismiss="">Tiếp tục mua sắm</button></div> </div>
```

## Checklist

- [ ] Có Quay lại không mất dữ liệu
- [ ] Có bước Kiểm tra
- [ ] Lưu tạm

## Reference tiêu biểu

- `ref-000053` — Winckworth Sherwood — một ô mô tả nhu cầu pháp lý + tab truyền thống
- `ref-000057` — Irish Red Cross — kêu gọi khẩn trên trang chủ; form quyên góp 3 bước
- `ref-000105` — GOV.UK Design System — question pages, check answers, task list, cookie banner, phase banner
