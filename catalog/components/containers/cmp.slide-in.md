---
id: cmp.slide-in
kind: component
name: Slide-in Panel
name_vi: Khung trượt góc
aliases:
- corner popup
- slide in box
- toaster popup
- flyout promo
summary: Non-blocking card that slides in from a corner after engagement to offer related content or signup.
summary_vi: Card không chặn trượt vào từ góc sau khi người dùng đã đọc, gợi ý nội dung liên quan hoặc đăng ký.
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
- overlay
- marketing
- non-modal
use_when:
- 'blog/tài liệu: gợi ý bài tiếp, đăng ký nhận tin sau khi đọc ~50%'
avoid_when:
- phone nhỏ (che nội dung) → inline block
- nội dung bắt buộc
related:
- cmp.toast
- ptn.lead-capture-popup
- cmp.dialog
anti_patterns:
- anti.popup-on-load
- anti.motion-without-reduced-fallback
tokens:
- shadow.3
- radius.lg
- motion.duration.moderate
a11y:
- không cướp focus
- đóng nhớ ≥ 24h
references:
- ref-000100
sources:
- title: Getsitecontrol — Popup design examples
  url: https://getsitecontrol.com/blog/popup-design-examples/
  type: article
  accessed: '2026-11-28'
  note: thời điểm/tần suất hiển thị
- title: Wisepops — Types of popups
  url: https://wisepops.com/blog/types-of-popups
  type: article
  accessed: '2026-11-28'
  note: số chuyển đổi do nhà cung cấp tự công bố
maintainers:
- '@bynne2602'
anatomy:
- card ≤ 360px
- tiêu đề
- 1 câu
- 1 CTA
- nút đóng
variants:
- content recommendation
- newsletter
- chat prompt
- teaser tab (thu nhỏ thành tab ở cạnh)
states:
- hidden
- entering
- visible
- minimized
- dismissed
behavior:
  role: aside/region (popover=manual), không lấy focus
  keyboard:
  - Tab tới được; Esc đóng khi focus bên trong
checklist:
- Kích hoạt theo cuộn/thời gian đọc, không ngay khi vào
- 1 lần/phiên
implementations:
  kit: '<aside class="ui-slidein" id="slide" popover="manual" data-ui-popup="" data-trigger="scroll:60" aria-labelledby="slide-h"> <button class="ui-btn ui-btn--ghost ui-btn--icon ui-dialog__close" data-ui-dismiss="" aria-label="Đóng gợi ý"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-close"></use></svg></button> <h3 id="slide-h">Đọc tiếp: Chọn gỗ cho nhà nồm ẩm</h3><p class="lede" style="margin:0;font-size:var(--font-size-sm)">Gỗ nào ít cong vênh khi độ ẩm trên 80%? 6 phút đọc.</p> <a class="ui-btn ui-btn--outline ui-btn--sm ui-btn--arrow" href="#">Đọc bài <svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-arrow-right"></use></svg></a> </aside>'
native_equivalent:
  html-css: div[popover=manual]
  note: chỉ web marketing
---

# Slide-in Panel · Khung trượt góc

## Tổng quan

Card không chặn trượt vào từ góc sau khi người dùng đã đọc, gợi ý nội dung liên quan hoặc đăng ký.

## Khi nào dùng / không dùng

**Dùng khi**

- blog/tài liệu: gợi ý bài tiếp, đăng ký nhận tin sau khi đọc ~50%

**Không dùng khi**

- phone nhỏ (che nội dung) → inline block
- nội dung bắt buộc

## Giải phẫu & biến thể

**Giải phẫu:** card ≤ 360px · tiêu đề · 1 câu · 1 CTA · nút đóng

**Biến thể:**
- content recommendation
- newsletter
- chat prompt
- teaser tab (thu nhỏ thành tab ở cạnh)

**Hành vi:** role `aside/region (popover=manual), không lấy focus`. Bàn phím: Tab tới được; Esc đóng khi focus bên trong

## Theo nền tảng

**Tương đương native:** html-css: `div[popover=manual]`; note: `chỉ web marketing`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `hidden`
- `entering`
- `visible`
- `minimized`
- `dismissed`

## Accessibility

- không cướp focus
- đóng nhớ ≥ 24h

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<aside class="ui-slidein" id="slide" popover="manual" data-ui-popup="" data-trigger="scroll:60" aria-labelledby="slide-h"> <button class="ui-btn ui-btn--ghost ui-btn--icon ui-dialog__close" data-ui-dismiss="" aria-label="Đóng gợi ý"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-close"></use></svg></button> <h3 id="slide-h">Đọc tiếp: Chọn gỗ cho nhà nồm ẩm</h3><p class="lede" style="margin:0;font-size:var(--font-size-sm)">Gỗ nào ít cong vênh khi độ ẩm trên 80%? 6 phút đọc.</p> <a class="ui-btn ui-btn--outline ui-btn--sm ui-btn--arrow" href="#">Đọc bài <svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-arrow-right"></use></svg></a> </aside>
```

## Checklist

- [ ] Kích hoạt theo cuộn/thời gian đọc, không ngay khi vào
- [ ] 1 lần/phiên

## Reference tiêu biểu

- `ref-000100` — Ben & Jerry's — promo sản phẩm nhỏ ở góc, không chặn
