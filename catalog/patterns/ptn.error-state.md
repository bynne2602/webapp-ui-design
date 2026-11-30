---
id: ptn.error-state
kind: pattern
name: Error State
name_vi: Trạng thái lỗi
aliases:
- error page
- '404'
- '500'
- offline
- lỗi
summary: Explain what went wrong in plain language, preserve user work, and offer recovery.
summary_vi: Giải thích lỗi bằng lời thường, giữ lại dữ liệu người dùng đã nhập và đưa cách khôi phục.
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
- state
- error
- core
use_when:
- lỗi mạng, lỗi server, không có quyền, không tìm thấy
avoid_when:
- lỗi nhập liệu từng ô → ptn.form-validation
related:
- ptn.empty-state
- cmp.banner
- ptn.loading-state
anti_patterns:
- anti.toast-for-errors
- anti.blank-screen-no-guidance
a11y:
- role=alert cho lỗi chặn
- focus chuyển tới thông báo lỗi trang
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Error-Message Guidelines
  url: https://www.nngroup.com/articles/error-message-guidelines/
  type: research
  accessed: '2026-11-28'
  note: Lỗi đặt gần chỗ sai, lời dễ hiểu, có cách sửa, không đổ lỗi.
maintainers:
- '@bynne2602'
problem: Thông báo kỹ thuật (“Error 500”) làm người dùng bế tắc và mất dữ liệu.
solution: Nói chuyện gì xảy ra, có phải lỗi của họ không, làm gì tiếp (Thử lại, Liên hệ), và tự thử lại khi hợp lý.
steps:
- 'Xác định phạm vi: ô / khối / trang / toàn app'
- Giữ dữ liệu đã nhập
- Thông điệp + hành động khôi phục
- Ghi mã lỗi nhỏ để hỗ trợ
components:
- cmp.banner
- cmp.button
- cmp.toast
variants:
- inline block error
- page error (404/500)
- offline banner
- permission denied
copy_guidelines:
- “Không tải được danh sách. Kiểm tra kết nối rồi thử lại.”
- tránh “Oops!” trong app tài chính/y tế
metrics:
- tỉ lệ khôi phục sau lỗi
checklist:
- Có Thử lại
- Giữ dữ liệu
- Không hiện stack trace
implementations:
  html-css: '<div class="err" role="alert"><h2>Không tải được danh sách đơn</h2><p>Mất kết nối tới máy chủ. Dữ liệu bạn đã nhập vẫn được giữ.</p><button class="ui-btn ui-btn--primary" onclick="reload()">Thử lại</button> <a href="/ho-tro">Báo lỗi</a></div>

    <style>.err{padding:var(--space-5);border-inline-start:var(--border-width-thick) solid var(--color-status-danger);background:var(--color-status-danger-bg);color:var(--color-status-danger-text);display:grid;gap:var(--space-2)}</style>'
---

# Error State · Trạng thái lỗi

## Tổng quan

Giải thích lỗi bằng lời thường, giữ lại dữ liệu người dùng đã nhập và đưa cách khôi phục.

## Khi nào dùng / không dùng

**Dùng khi**

- lỗi mạng, lỗi server, không có quyền, không tìm thấy

**Không dùng khi**

- lỗi nhập liệu từng ô → ptn.form-validation

## Giải phẫu & biến thể

**Vấn đề:** Thông báo kỹ thuật (“Error 500”) làm người dùng bế tắc và mất dữ liệu.

**Giải pháp:** Nói chuyện gì xảy ra, có phải lỗi của họ không, làm gì tiếp (Thử lại, Liên hệ), và tự thử lại khi hợp lý.

**Các bước:**
1. Xác định phạm vi: ô / khối / trang / toàn app
2. Giữ dữ liệu đã nhập
3. Thông điệp + hành động khôi phục
4. Ghi mã lỗi nhỏ để hỗ trợ

**Component:** `cmp.banner`, `cmp.button`, `cmp.toast`

**Biến thể:**
- inline block error
- page error (404/500)
- offline banner
- permission denied

**Viết nội dung:**
- “Không tải được danh sách. Kiểm tra kết nối rồi thử lại.”
- tránh “Oops!” trong app tài chính/y tế

**Đo hiệu quả:** tỉ lệ khôi phục sau lỗi

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- role=alert cho lỗi chặn
- focus chuyển tới thông báo lỗi trang

## Code mẫu

**html-css**

```html
<div class="err" role="alert"><h2>Không tải được danh sách đơn</h2><p>Mất kết nối tới máy chủ. Dữ liệu bạn đã nhập vẫn được giữ.</p><button class="ui-btn ui-btn--primary" onclick="reload()">Thử lại</button> <a href="/ho-tro">Báo lỗi</a></div>
<style>.err{padding:var(--space-5);border-inline-start:var(--border-width-thick) solid var(--color-status-danger);background:var(--color-status-danger-bg);color:var(--color-status-danger-text);display:grid;gap:var(--space-2)}</style>
```

## Checklist

- [ ] Có Thử lại
- [ ] Giữ dữ liệu
- [ ] Không hiện stack trace

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.error-state --all`.
