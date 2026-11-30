---
id: ptn.form-validation
kind: pattern
name: Form Validation
name_vi: Kiểm tra dữ liệu form
aliases:
- validation
- inline validation
- form errors
- lỗi form
summary: Validate at the right moment, explain fixes inline, keep data, and summarise errors on submit.
summary_vi: Kiểm tra đúng lúc, nói cách sửa ngay tại ô, giữ dữ liệu, và tổng hợp lỗi khi gửi.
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
- input
- error
- core
use_when:
- mọi form
avoid_when:
- —
related:
- cmp.text-field
- ptn.error-state
- a11y.wcag-22-aa
- ux.nielsen-heuristics
anti_patterns:
- anti.placeholder-as-label
- anti.color-only-status
- anti.disabled-button-no-reason
a11y:
- aria-invalid + aria-describedby
- '3.3.1/3.3.3: mô tả lỗi và gợi ý sửa'
- không chặn dán
references:
- ref-000007
- ref-000008
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: GOV.UK Design System — Recover from validation errors
  url: https://design-system.service.gov.uk/patterns/validation/
  type: guideline
  accessed: '2026-11-28'
  note: Kiểm khi bấm tiếp tục (không khi rời ô), luôn kiểm phía máy chủ, error summary đầu trang.
maintainers:
- '@bynne2602'
problem: Báo lỗi khi đang gõ dở, xóa dữ liệu sau lỗi, hoặc chỉ tô đỏ không giải thích.
solution: Validate khi rời ô (blur) hoặc khi submit; sau lần lỗi đầu thì validate khi gõ để báo đã sửa; lỗi = icon + chữ cách sửa; submit lỗi → tóm tắt đầu form + focus ô lỗi đầu tiên.
steps:
- Đánh dấu bắt buộc/tùy chọn (ghi “tùy chọn” cho ít ô hơn)
- Validate on blur
- Lỗi inline + aria-describedby
- 'Submit: error summary + focus'
- 'Thành công: xác nhận rõ'
components:
- cmp.text-field
- cmp.select
- cmp.checkbox
- cmp.banner
- cmp.button
variants:
- inline
- error summary
- server-side async (kiểm tên đã tồn tại)
copy_guidelines:
- “Số điện thoại cần 10 chữ số, bắt đầu bằng 0”
- không dùng “Không hợp lệ” trơn
metrics:
- số lần submit lỗi
- thời gian hoàn tất
checklist:
- Không báo lỗi khi đang gõ lần đầu
- Giữ dữ liệu
- Focus ô lỗi đầu
implementations:
  html-css: '<div class="summary" role="alert" tabindex="-1"><h2>Có 1 lỗi cần sửa</h2><ul><li><a href="#phone">Nhập số điện thoại 10 số, ví dụ 0903 123 456</a></li></ul></div>

    <label for="phone">Số điện thoại</label><p id="phone-err" class="err-msg">Nhập số điện thoại 10 số, ví dụ 0903 123 456</p>

    <input id="phone" type="tel" autocomplete="tel" aria-invalid="true" aria-describedby="phone-err">

    <style>.summary{border:var(--border-width-thick) solid var(--color-status-danger);padding:var(--space-4)}.err-msg{color:var(--color-status-danger-text);font-weight:var(--font-weight-semibold)}

    [aria-invalid=true]{border-color:var(--color-status-danger);border-width:var(--border-width-thick)}</style>

    <!-- Kiểm khi rời ô hoặc khi gửi, không khi đang gõ; focus vào summary sau khi gửi lỗi -->'
---

# Form Validation · Kiểm tra dữ liệu form

## Tổng quan

Kiểm tra đúng lúc, nói cách sửa ngay tại ô, giữ dữ liệu, và tổng hợp lỗi khi gửi.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi form

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Báo lỗi khi đang gõ dở, xóa dữ liệu sau lỗi, hoặc chỉ tô đỏ không giải thích.

**Giải pháp:** Validate khi rời ô (blur) hoặc khi submit; sau lần lỗi đầu thì validate khi gõ để báo đã sửa; lỗi = icon + chữ cách sửa; submit lỗi → tóm tắt đầu form + focus ô lỗi đầu tiên.

**Các bước:**
1. Đánh dấu bắt buộc/tùy chọn (ghi “tùy chọn” cho ít ô hơn)
2. Validate on blur
3. Lỗi inline + aria-describedby
4. Submit: error summary + focus
5. Thành công: xác nhận rõ

**Component:** `cmp.text-field`, `cmp.select`, `cmp.checkbox`, `cmp.banner`, `cmp.button`

**Biến thể:**
- inline
- error summary
- server-side async (kiểm tên đã tồn tại)

**Viết nội dung:**
- “Số điện thoại cần 10 chữ số, bắt đầu bằng 0”
- không dùng “Không hợp lệ” trơn

**Đo hiệu quả:** số lần submit lỗi; thời gian hoàn tất

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- aria-invalid + aria-describedby
- 3.3.1/3.3.3: mô tả lỗi và gợi ý sửa
- không chặn dán

## Code mẫu

**html-css**

```html
<div class="summary" role="alert" tabindex="-1"><h2>Có 1 lỗi cần sửa</h2><ul><li><a href="#phone">Nhập số điện thoại 10 số, ví dụ 0903 123 456</a></li></ul></div>
<label for="phone">Số điện thoại</label><p id="phone-err" class="err-msg">Nhập số điện thoại 10 số, ví dụ 0903 123 456</p>
<input id="phone" type="tel" autocomplete="tel" aria-invalid="true" aria-describedby="phone-err">
<style>.summary{border:var(--border-width-thick) solid var(--color-status-danger);padding:var(--space-4)}.err-msg{color:var(--color-status-danger-text);font-weight:var(--font-weight-semibold)}
[aria-invalid=true]{border-color:var(--color-status-danger);border-width:var(--border-width-thick)}</style>
<!-- Kiểm khi rời ô hoặc khi gửi, không khi đang gõ; focus vào summary sau khi gửi lỗi -->
```

## Checklist

- [ ] Không báo lỗi khi đang gõ lần đầu
- [ ] Giữ dữ liệu
- [ ] Focus ô lỗi đầu

## Reference tiêu biểu

- `ref-000007` — Thư viện form: floating label, input đặc biệt
- `ref-000008` — Thư viện form, mobile
