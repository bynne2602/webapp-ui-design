---
id: ptn.popup-strategy
kind: pattern
name: Popup Strategy
name_vi: Chiến lược popup
aliases:
- popup
- pop-up
- modal marketing
- overlay marketing
- lightbox popup
- các loại popup
summary: Choosing the right overlay type, trigger, frequency and dismissal for marketing and system messages.
summary_vi: Chọn đúng loại lớp phủ, thời điểm, tần suất và cách đóng cho popup marketing và thông báo hệ thống.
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
use_when:
- cần thu email, ưu đãi, khảo sát, thông báo quan trọng
avoid_when:
- chặn nội dung ngay khi vào trang
- 'phone: modal che > 30% màn'
related:
- ptn.lead-capture-popup
- ptn.exit-intent
- cmp.dialog
- cmp.slide-in
anti_patterns:
- anti.popup-on-load
- anti.modal-on-modal
- anti.confirmshaming
- anti.fake-urgency
a11y:
- focus vào popup modal, trả về khi đóng
- popup không modal không cướp focus
- nội dung không chỉ đọc được bằng chuột
references:
- ref-000043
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
- title: NN/g — Accidental Overlay Dismissal
  url: https://www.nngroup.com/articles/accidental-overlay-dismissal/
  type: research
  accessed: '2026-11-28'
- title: Chrome for Developers — Dialog guide
  url: https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/dialog
  type: spec
  accessed: '2026-11-28'
- title: webapp-ui-design — ghi chú nghiên cứu popup
  url: own:docs/research/popups-overlays.md
  type: own
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
problem: Popup bật ngay khi vào làm mất niềm tin, che nội dung, chồng lên nhau và khó đóng; Google còn phạt interstitial che nội dung trên mobile.
solution: Chọn loại ít xâm lấn nhất đạt mục tiêu; kích hoạt sau tương tác (cuộn/thời gian/ý định rời đi) hoặc khi người dùng bấm; 1 popup mỗi phiên; đóng dễ và nhớ lựa chọn.
steps:
- 'Bảng chọn: thông tin nhẹ → cmp.toast / cmp.announcement-bar; gợi ý nội dung → cmp.slide-in; thu email → teaser rồi ptn.lead-capture-popup; xác nhận/chặn → cmp.dialog; ảnh → cmp.lightbox; consent → cmp.cookie-consent; rời trang → ptn.exit-intent'
- 'Thời điểm: sau 5–15s hoặc cuộn ~50%; mobile ≥ 3s; ưu tiên kích hoạt bằng click (teaser tab) — chuyển đổi vượt trội so với tự bật (số Wisepops)'
- 'Tần suất: 1 popup/phiên; đóng → ẩn ≥ 24h (đăng ký rồi → không hiện nữa); không hiện trên trang checkout/thanh toán'
- 'Đóng: nút X 44px góc phải trên, Esc, click nền (trừ dialog có dữ liệu), Back của trình duyệt'
- 'HTML: <dialog>.showModal() cho modal; popover=manual cho slide-in/toast; không tự viết focus trap'
components:
- cmp.dialog
- cmp.slide-in
- cmp.toast
- cmp.lightbox
- cmp.cookie-consent
- cmp.announcement-bar
- cmp.coachmark
- cmp.sheet
variants:
- lightbox/modal giữa màn
- slide-in góc
- thanh trên/dưới (bar)
- teaser tab → popup
- full-screen (tránh)
- bottom sheet (phone)
- exit-intent
- multi-step (hỏi sở thích trước, form sau)
- 'spin-to-win (cẩn trọng: dễ thành dark pattern)'
- 'Ví dụ thật: Emma Sleep (welcome nhiều bước), Ben & Jerry''s (promo nhỏ ở góc), reMarkable (gợi ý tài liệu), Asphalte (khảo sát toàn màn), Attitude Hotels (popup video)'
copy_guidelines:
- 'nút từ chối trung tính: “Không, cảm ơn” — không “Tôi không thích tiết kiệm”'
- nói rõ sẽ nhận gì và bao lâu một lần
metrics:
- tỉ lệ chuyển đổi popup
- tỉ lệ thoát trang sau popup
- số lần đóng/hiển thị
checklist:
- Không bật khi vừa vào
- 1/phiên, nhớ 24h
- Đóng bằng X/Esc/Back
- Không trên checkout
implementations:
  html-css:
    path: examples/06-kit-gallery/index.html
    lang: html
---

# Popup Strategy · Chiến lược popup

## Tổng quan

Chọn đúng loại lớp phủ, thời điểm, tần suất và cách đóng cho popup marketing và thông báo hệ thống.

## Khi nào dùng / không dùng

**Dùng khi**

- cần thu email, ưu đãi, khảo sát, thông báo quan trọng

**Không dùng khi**

- chặn nội dung ngay khi vào trang
- phone: modal che > 30% màn

## Giải phẫu & biến thể

**Vấn đề:** Popup bật ngay khi vào làm mất niềm tin, che nội dung, chồng lên nhau và khó đóng; Google còn phạt interstitial che nội dung trên mobile.

**Giải pháp:** Chọn loại ít xâm lấn nhất đạt mục tiêu; kích hoạt sau tương tác (cuộn/thời gian/ý định rời đi) hoặc khi người dùng bấm; 1 popup mỗi phiên; đóng dễ và nhớ lựa chọn.

**Các bước:**
1. Bảng chọn: thông tin nhẹ → cmp.toast / cmp.announcement-bar; gợi ý nội dung → cmp.slide-in; thu email → teaser rồi ptn.lead-capture-popup; xác nhận/chặn → cmp.dialog; ảnh → cmp.lightbox; consent → cmp.cookie-consent; rời trang → ptn.exit-intent
2. Thời điểm: sau 5–15s hoặc cuộn ~50%; mobile ≥ 3s; ưu tiên kích hoạt bằng click (teaser tab) — chuyển đổi vượt trội so với tự bật (số Wisepops)
3. Tần suất: 1 popup/phiên; đóng → ẩn ≥ 24h (đăng ký rồi → không hiện nữa); không hiện trên trang checkout/thanh toán
4. Đóng: nút X 44px góc phải trên, Esc, click nền (trừ dialog có dữ liệu), Back của trình duyệt
5. HTML: <dialog>.showModal() cho modal; popover=manual cho slide-in/toast; không tự viết focus trap

**Component:** `cmp.dialog`, `cmp.slide-in`, `cmp.toast`, `cmp.lightbox`, `cmp.cookie-consent`, `cmp.announcement-bar`, `cmp.coachmark`, `cmp.sheet`

**Biến thể:**
- lightbox/modal giữa màn
- slide-in góc
- thanh trên/dưới (bar)
- teaser tab → popup
- full-screen (tránh)
- bottom sheet (phone)
- exit-intent
- multi-step (hỏi sở thích trước, form sau)
- spin-to-win (cẩn trọng: dễ thành dark pattern)
- Ví dụ thật: Emma Sleep (welcome nhiều bước), Ben & Jerry's (promo nhỏ ở góc), reMarkable (gợi ý tài liệu), Asphalte (khảo sát toàn màn), Attitude Hotels (popup video)

**Viết nội dung:**
- nút từ chối trung tính: “Không, cảm ơn” — không “Tôi không thích tiết kiệm”
- nói rõ sẽ nhận gì và bao lâu một lần

**Đo hiệu quả:** tỉ lệ chuyển đổi popup; tỉ lệ thoát trang sau popup; số lần đóng/hiển thị

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- focus vào popup modal, trả về khi đóng
- popup không modal không cướp focus
- nội dung không chỉ đọc được bằng chuột

## Code mẫu

**html-css** — xem `examples/06-kit-gallery/index.html`

## Checklist

- [ ] Không bật khi vừa vào
- [ ] 1/phiên, nhớ 24h
- [ ] Đóng bằng X/Esc/Back
- [ ] Không trên checkout

## Reference tiêu biểu

- `ref-000043` — Hai Hai — popup hỏi ăn tại chỗ hay mang đi khi vào trang (cân nhắc: popup-on-loa
