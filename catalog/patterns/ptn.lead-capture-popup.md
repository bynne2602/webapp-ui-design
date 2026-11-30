---
id: ptn.lead-capture-popup
kind: pattern
name: Lead Capture Popup
name_vi: Popup thu email / ưu đãi
aliases:
- newsletter popup
- email popup
- discount popup
- welcome popup
- popup giảm giá
summary: Opt-in overlay offering a clear benefit for an email/phone, ideally opened from a teaser or after engagement.
summary_vi: Lớp phủ mời để lại email/SĐT đổi lấy lợi ích rõ ràng, tốt nhất mở từ teaser hoặc sau khi đã xem trang.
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
- overlay
- marketing
- conversion
- ecommerce
use_when:
- TMĐT, blog, sự kiện có lợi ích thật (mã giảm, tài liệu)
avoid_when:
- B2B nặng nghiệp vụ, y tế, chính phủ
- chưa có lợi ích cụ thể
related:
- ptn.popup-strategy
- cmp.dialog
- ptn.section-newsletter
anti_patterns:
- anti.popup-on-load
- anti.confirmshaming
a11y:
- label thật cho ô email
- lỗi inline
references:
- ref-000099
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
problem: Popup đòi email ngay khi vào, nhiều ô, nút từ chối mỉa mai.
solution: Một lợi ích, một ô nhập, hai bước khi cần cá nhân hoá, từ chối dễ và lịch sự.
steps:
- 'Teaser nhỏ ở cạnh/góc: “Giảm 10% đơn đầu”'
- 'Bước 1 (tuỳ chọn): hỏi sở thích bằng 2–3 nút'
- 'Bước 2: 1 ô email (hoặc SĐT + điều khoản)'
- 'Thành công: hiện mã + nút sao chép, không đóng ngay'
components:
- cmp.dialog
- cmp.text-field
- cmp.button
- cmp.chip
variants:
- welcome
- discount
- content upgrade / lead magnet
- waitlist
- SMS (cần đồng ý rõ)
copy_guidelines:
- tiêu đề = lợi ích + con số thật
- ô đồng ý nhận tin chưa tick sẵn + link quyền riêng tư
metrics:
- '% đăng ký trên lượt hiển thị'
- '% dùng mã'
checklist:
- 1 ô nhập
- Từ chối lịch sự
- Mã sao chép được
implementations:
  kit: <dialog class="ui-dialog ui-lead" id="lead" aria-labelledby="lead-h" data-ui-popup="" data-trigger="teaser" data-remember-days="7"> <div class="ui-lead__art"><svg viewBox="0 0 400 500" role="img" aria-label="" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><circle cx="200" cy="260" r="150" fill="var(--color-surface-raised)"></circle><circle cx="200" cy="260" r="110" fill="var(--color-data-3)"></circle><circle cx="160" cy="230" r="28" fill="var(--color-data-4)"></circle><circle cx="240" cy="290" r="22" fill="var(--color-data-6)"></circle><circle cx="230" cy="215" r="14" fill="var(--color-data-2)"></circle></svg></div> <div class="ui-dialog__body" data-ui-steps=""> <button class="ui-btn ui-btn--ghost ui-btn--icon ui-dialog__close" data-ui-dismiss="" aria-label="Đóng"><svg class="ui-icon" aria-hidden="true"><use href="#i-close"></use></svg></button> <div class="ui-lead__step"><h2 id="lead-h">Bạn đang tìm đồ cho phòng nào?</h2><p
    class="lede" style="margin:0">Chúng tôi gửi đúng mẫu bạn quan tâm, kèm mã giảm 10% cho đơn đầu.</p> <div class="ui-chips"><button class="ui-chip" aria-pressed="false">Phòng khách</button><button class="ui-chip" aria-pressed="false">Phòng ngủ</button><button class="ui-chip" aria-pressed="false">Bếp</button></div> <button class="ui-btn ui-btn--primary" data-next-step="">Tiếp tục</button></div> <div class="ui-lead__step" hidden=""><form data-lead="" class="ui-dialog__body" style="padding:0"> <h2>Nhận mã giảm 10%</h2><label class="field">Email<input type="email" required="" autocomplete="email"></label> <label class="chk"><input type="checkbox"> Tôi đồng ý nhận email về sản phẩm mới. Xem <a href="#">chính sách quyền riêng tư</a>.</label> <button class="ui-btn ui-btn--primary">Gửi mã cho tôi</button><button type="button" class="ui-btn ui-btn--ghost" data-ui-dismiss="">Không, cảm ơn</button></form></div> <div class="ui-lead__step" hidden=""><h2>Mã của bạn</h2><div class="ui-code"><span id="code">GOMOC10</span><button
    class="ui-btn ui-btn--sm" data-ui-copy="code"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-copy"></use></svg> Sao chép</button></div> <p class="lede" style="margin:0">Dùng cho đơn đầu tiên tới hết 31/12/2026.</p><button class="ui-btn" data-ui-dismiss="">Tiếp tục mua sắm</button></div> </div> </dialog>
---

# Lead Capture Popup · Popup thu email / ưu đãi

## Tổng quan

Lớp phủ mời để lại email/SĐT đổi lấy lợi ích rõ ràng, tốt nhất mở từ teaser hoặc sau khi đã xem trang.

## Khi nào dùng / không dùng

**Dùng khi**

- TMĐT, blog, sự kiện có lợi ích thật (mã giảm, tài liệu)

**Không dùng khi**

- B2B nặng nghiệp vụ, y tế, chính phủ
- chưa có lợi ích cụ thể

## Giải phẫu & biến thể

**Vấn đề:** Popup đòi email ngay khi vào, nhiều ô, nút từ chối mỉa mai.

**Giải pháp:** Một lợi ích, một ô nhập, hai bước khi cần cá nhân hoá, từ chối dễ và lịch sự.

**Các bước:**
1. Teaser nhỏ ở cạnh/góc: “Giảm 10% đơn đầu”
2. Bước 1 (tuỳ chọn): hỏi sở thích bằng 2–3 nút
3. Bước 2: 1 ô email (hoặc SĐT + điều khoản)
4. Thành công: hiện mã + nút sao chép, không đóng ngay

**Component:** `cmp.dialog`, `cmp.text-field`, `cmp.button`, `cmp.chip`

**Biến thể:**
- welcome
- discount
- content upgrade / lead magnet
- waitlist
- SMS (cần đồng ý rõ)

**Viết nội dung:**
- tiêu đề = lợi ích + con số thật
- ô đồng ý nhận tin chưa tick sẵn + link quyền riêng tư

**Đo hiệu quả:** % đăng ký trên lượt hiển thị; % dùng mã

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- label thật cho ô email
- lỗi inline

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<dialog class="ui-dialog ui-lead" id="lead" aria-labelledby="lead-h" data-ui-popup="" data-trigger="teaser" data-remember-days="7"> <div class="ui-lead__art"><svg viewBox="0 0 400 500" role="img" aria-label="" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="var(--color-surface-sunken)"></rect><circle cx="200" cy="260" r="150" fill="var(--color-surface-raised)"></circle><circle cx="200" cy="260" r="110" fill="var(--color-data-3)"></circle><circle cx="160" cy="230" r="28" fill="var(--color-data-4)"></circle><circle cx="240" cy="290" r="22" fill="var(--color-data-6)"></circle><circle cx="230" cy="215" r="14" fill="var(--color-data-2)"></circle></svg></div> <div class="ui-dialog__body" data-ui-steps=""> <button class="ui-btn ui-btn--ghost ui-btn--icon ui-dialog__close" data-ui-dismiss="" aria-label="Đóng"><svg class="ui-icon" aria-hidden="true"><use href="#i-close"></use></svg></button> <div class="ui-lead__step"><h2 id="lead-h">Bạn đang tìm đồ cho phòng nào?</h2><p class="lede" style="margin:0">Chúng tôi gửi đúng mẫu bạn quan tâm, kèm mã giảm 10% cho đơn đầu.</p> <div class="ui-chips"><button class="ui-chip" aria-pressed="false">Phòng khách</button><button class="ui-chip" aria-pressed="false">Phòng ngủ</button><button class="ui-chip" aria-pressed="false">Bếp</button></div> <button class="ui-btn ui-btn--primary" data-next-step="">Tiếp tục</button></div> <div class="ui-lead__step" hidden=""><form data-lead="" class="ui-dialog__body" style="padding:0"> <h2>Nhận mã giảm 10%</h2><label class="field">Email<input type="email" required="" autocomplete="email"></label> <label class="chk"><input type="checkbox"> Tôi đồng ý nhận email về sản phẩm mới. Xem <a href="#">chính sách quyền riêng tư</a>.</label> <button class="ui-btn ui-btn--primary">Gửi mã cho tôi</button><button type="button" class="ui-btn ui-btn--ghost" data-ui-dismiss="">Không, cảm ơn</button></form></div> <div class="ui-lead__step" hidden=""><h2>Mã của bạn</h2><div class="ui-code"><span id="code">GOMOC10</span><button class="ui-btn ui-btn--sm" data-ui-copy="code"><svg class="ui-icon ui-icon--sm" aria-hidden="true"><use href="#i-copy"></use></svg> Sao chép</button></div> <p class="lede" style="margin:0">Dùng cho đơn đầu tiên tới hết 31/12/2026.</p><button class="ui-btn" data-ui-dismiss="">Tiếp tục mua sắm</button></div> </div> </dialog>
```

## Checklist

- [ ] 1 ô nhập
- [ ] Từ chối lịch sự
- [ ] Mã sao chép được

## Reference tiêu biểu

- `ref-000099` — Emma Sleep — popup welcome nhiều bước rẽ nhánh (nhà cung cấp báo +50% đăng ký)
