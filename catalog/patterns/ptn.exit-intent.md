---
id: ptn.exit-intent
kind: pattern
name: Exit-intent Overlay
name_vi: Popup khi sắp rời trang
aliases:
- exit popup
- exit intent
- giữ chân khi thoát
summary: Overlay shown when the pointer heads to leave the page (desktop only), offering help or a reason to stay.
summary_vi: Lớp phủ hiện khi con trỏ đi ra khỏi trang (chỉ desktop), đề nghị trợ giúp hoặc lý do ở lại.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
platforms:
- web
form_factors:
- desktop
input_modes:
- pointer
themes:
- light
- dark
- high-contrast
tags:
- overlay
- marketing
- ecommerce
use_when:
- giỏ hàng có hàng, trang giá, form dài bỏ dở
avoid_when:
- mobile (không có tín hiệu chuột; giả lập bằng cuộn lên nhanh hay gây phiền)
- đã có popup trong phiên
related:
- ptn.popup-strategy
- ptn.checkout
anti_patterns:
- anti.fake-urgency
- anti.confirmshaming
sources:
- title: Wisepops — Types of popups
  url: https://wisepops.com/blog/types-of-popups
  type: article
  accessed: '2026-11-28'
  note: số chuyển đổi do nhà cung cấp tự công bố
- title: Getsitecontrol — Popup design examples
  url: https://getsitecontrol.com/blog/popup-design-examples/
  type: article
  accessed: '2026-11-28'
  note: thời điểm/tần suất hiển thị
maintainers:
- '@bynne2602'
problem: Khách bỏ đi khi còn băn khoăn (phí ship, giá).
solution: Bắt sự kiện mouseout lên mép trên viewport, hiện một lần với nội dung trả lời băn khoăn (miễn ship, lưu giỏ, chat), không đếm ngược giả.
steps:
- document mouseout với clientY ≤ 0, chỉ sau ≥ 10s trên trang
- 1 lần/phiên
- 'nội dung: lưu giỏ qua email / ưu đãi thật / gọi tư vấn'
components:
- cmp.dialog
- cmp.button
variants:
- save cart
- last offer
- help/chat
- survey “Vì sao bạn chưa mua?”
copy_guidelines:
- không gây tội lỗi
metrics:
- '% khôi phục giỏ'
checklist:
- Desktop only
- 1 lần/phiên
implementations:
  kit: <dialog class="ui-dialog ui-lead" id="lead" aria-labelledby="lead-h" data-ui-popup="" data-trigger="exit" data-remember-days="7"> <div class="ui-lead__art"><svg viewBox="0 0 400 500" role="img" aria-label="" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><circle cx="200" cy="260" r="150" fill="var(--color-surface-raised)"></circle><circle cx="200" cy="260" r="110" fill="var(--color-data-3)"></circle><circle cx="160" cy="230" r="28" fill="var(--color-data-4)"></circle><circle cx="240" cy="290" r="22" fill="var(--color-data-6)"></circle><circle cx="230" cy="215" r="14" fill="var(--color-data-2)"></circle></svg></div> <div class="ui-dialog__body" data-ui-steps=""> <button class="ui-btn ui-btn--ghost ui-btn--icon ui-dialog__close" data-ui-dismiss="" aria-label="Đóng"><svg class="ui-icon" aria-hidden="true"><use href="#i-close"></use></svg></button> <div class="ui-lead__step"><h2 id="lead-h">Bạn đang tìm đồ cho phòng nào?</h2><p
    class="lede" style="margin:0">Chúng tôi gửi đúng mẫu bạn quan tâm, kèm mã giảm 10% cho đơn đầu.</p> <div class="ui-chips"><button class="ui-chip" aria-pressed="false">Phòng khách</button><button class="ui-chip" aria-pressed="false">Phòng ngủ</button><button class="ui-chip" aria-pressed="false">Bếp</button></div> <button class="ui-btn ui-btn--primary" data-next-step="">Tiếp tục</button></div> <div class="ui-lead__step" hidden=""><form data-lead="" class="ui-dialog__body" style="padding:0"> <h2>Nhận mã giảm 10%</h2><label class="field">Email<input type="email" required="" autocomplete="email"></label> <label class="chk"><input type="checkbox"> Tôi đồng ý nhận email về sản phẩm mới. Xem <a href="#">chính sách quyền riêng tư</a>.</label> <button class="ui-btn ui-btn--primary">Gửi mã cho tôi</button><button type="button" class="ui-btn ui-btn--ghost" data-ui-dismiss="">Không, cảm ơn</button></form></div> <div class="ui-lead__step" hidden=""><h2>Mã của bạn</h2><div class="ui-code"><span id="code">GOMOC10</span><button
    class="ui-btn ui-btn--sm" data-ui-copy="code"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-copy"></use></svg> Sao chép</button></div> <p class="lede" style="margin:0">Dùng cho đơn đầu tiên tới hết 31/12/2026.</p><button class="ui-btn" data-ui-dismiss="">Tiếp tục mua sắm</button></div> </div> </dialog>
---

# Exit-intent Overlay · Popup khi sắp rời trang

## Tổng quan

Lớp phủ hiện khi con trỏ đi ra khỏi trang (chỉ desktop), đề nghị trợ giúp hoặc lý do ở lại.

## Khi nào dùng / không dùng

**Dùng khi**

- giỏ hàng có hàng, trang giá, form dài bỏ dở

**Không dùng khi**

- mobile (không có tín hiệu chuột; giả lập bằng cuộn lên nhanh hay gây phiền)
- đã có popup trong phiên

## Giải phẫu & biến thể

**Vấn đề:** Khách bỏ đi khi còn băn khoăn (phí ship, giá).

**Giải pháp:** Bắt sự kiện mouseout lên mép trên viewport, hiện một lần với nội dung trả lời băn khoăn (miễn ship, lưu giỏ, chat), không đếm ngược giả.

**Các bước:**
1. document mouseout với clientY ≤ 0, chỉ sau ≥ 10s trên trang
2. 1 lần/phiên
3. nội dung: lưu giỏ qua email / ưu đãi thật / gọi tư vấn

**Component:** `cmp.dialog`, `cmp.button`

**Biến thể:**
- save cart
- last offer
- help/chat
- survey “Vì sao bạn chưa mua?”

**Viết nội dung:**
- không gây tội lỗi

**Đo hiệu quả:** % khôi phục giỏ

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<dialog class="ui-dialog ui-lead" id="lead" aria-labelledby="lead-h" data-ui-popup="" data-trigger="exit" data-remember-days="7"> <div class="ui-lead__art"><svg viewBox="0 0 400 500" role="img" aria-label="" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><circle cx="200" cy="260" r="150" fill="var(--color-surface-raised)"></circle><circle cx="200" cy="260" r="110" fill="var(--color-data-3)"></circle><circle cx="160" cy="230" r="28" fill="var(--color-data-4)"></circle><circle cx="240" cy="290" r="22" fill="var(--color-data-6)"></circle><circle cx="230" cy="215" r="14" fill="var(--color-data-2)"></circle></svg></div> <div class="ui-dialog__body" data-ui-steps=""> <button class="ui-btn ui-btn--ghost ui-btn--icon ui-dialog__close" data-ui-dismiss="" aria-label="Đóng"><svg class="ui-icon" aria-hidden="true"><use href="#i-close"></use></svg></button> <div class="ui-lead__step"><h2 id="lead-h">Bạn đang tìm đồ cho phòng nào?</h2><p class="lede" style="margin:0">Chúng tôi gửi đúng mẫu bạn quan tâm, kèm mã giảm 10% cho đơn đầu.</p> <div class="ui-chips"><button class="ui-chip" aria-pressed="false">Phòng khách</button><button class="ui-chip" aria-pressed="false">Phòng ngủ</button><button class="ui-chip" aria-pressed="false">Bếp</button></div> <button class="ui-btn ui-btn--primary" data-next-step="">Tiếp tục</button></div> <div class="ui-lead__step" hidden=""><form data-lead="" class="ui-dialog__body" style="padding:0"> <h2>Nhận mã giảm 10%</h2><label class="field">Email<input type="email" required="" autocomplete="email"></label> <label class="chk"><input type="checkbox"> Tôi đồng ý nhận email về sản phẩm mới. Xem <a href="#">chính sách quyền riêng tư</a>.</label> <button class="ui-btn ui-btn--primary">Gửi mã cho tôi</button><button type="button" class="ui-btn ui-btn--ghost" data-ui-dismiss="">Không, cảm ơn</button></form></div> <div class="ui-lead__step" hidden=""><h2>Mã của bạn</h2><div class="ui-code"><span id="code">GOMOC10</span><button class="ui-btn ui-btn--sm" data-ui-copy="code"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-copy"></use></svg> Sao chép</button></div> <p class="lede" style="margin:0">Dùng cho đơn đầu tiên tới hết 31/12/2026.</p><button class="ui-btn" data-ui-dismiss="">Tiếp tục mua sắm</button></div> </div> </dialog>
```

## Checklist

- [ ] Desktop only
- [ ] 1 lần/phiên

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.exit-intent --all`.
