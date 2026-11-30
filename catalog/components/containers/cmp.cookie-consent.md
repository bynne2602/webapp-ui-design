---
id: cmp.cookie-consent
kind: component
name: Cookie Consent
name_vi: Đồng ý cookie
aliases:
- cookie banner
- consent banner
- gdpr banner
- cmp
summary: Asks permission for non-essential cookies with equal-weight Accept and Reject and a way to change later.
summary_vi: Xin phép dùng cookie không thiết yếu, nút Chấp nhận và Từ chối ngang hàng, đổi lại được sau.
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
- legal
- privacy
- overlay
use_when:
- có cookie phân tích/quảng cáo (GDPR, NĐ 13/2023 VN)
avoid_when:
- chỉ cookie thiết yếu → không cần hỏi, chỉ ghi ở chính sách
related:
- cmp.banner
- cmp.dialog
- ptn.permission-request
anti_patterns:
- anti.confirmshaming
- anti.popup-on-load
tokens:
- color.surface.raised
- shadow.3
a11y:
- không che nút chính của trang trên phone > 30% chiều cao
- ghi nhớ lựa chọn; link “Cài đặt cookie” ở footer
references:
- ref-000101
- ref-000105
sources:
- title: GOV.UK Design System
  url: https://design-system.service.gov.uk/
  type: guideline
  accessed: '2026-11-28'
- title: Hidde de Vries — Dialogs, modals and popovers
  url: https://hidde.blog/dialog-modal-popover-differences/
  type: article
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
anatomy:
- tiêu đề + 1–2 câu
- Chấp nhận tất cả
- Từ chối (cùng độ nổi bật)
- Tuỳ chỉnh → bảng nhóm cookie
- link chính sách
variants:
- name: bottom banner
  use: mặc định, không chặn nội dung (GOV.UK)
- name: modal
  use: chỉ khi luật yêu cầu chặn trước (Patagonia dùng dạng này)
- name: preferences panel
  use: bật/tắt từng nhóm
states:
- first-visit
- preferences-open
- accepted
- rejected
behavior:
  role: region aria-label=Cookie (banner) hoặc dialog (modal)
  keyboard:
  - focus vào banner không bắt buộc; Tab tới được ngay sau skip link
content_rules:
- nút “Chấp nhận cookie phân tích” / “Từ chối cookie phân tích” (GOV.UK)
- không “Đồng ý” vs “Tìm hiểu thêm” (lừa)
checklist:
- Từ chối = Chấp nhận về độ nổi bật
- Không tick sẵn
- Đổi lại được
implementations:
  kit: <div class="ui-cookie" data-ui-cookie="" role="region" aria-label="Cài đặt cookie"> <p>Chúng tôi dùng cookie thiết yếu để trang hoạt động. Bạn có muốn bật thêm cookie phân tích để chúng tôi biết trang nào cần cải thiện? <a href="#">Chính sách cookie</a></p> <div class="ui-cookie__actions"><button class="ui-btn ui-btn--outline" data-consent="reject">Từ chối cookie phân tích</button><button class="ui-btn ui-btn--outline" data-consent="accept">Chấp nhận cookie phân tích</button></div> </div>
native_equivalent:
  html-css: section[aria-label] / dialog
  note: chỉ web (luật cookie); app dùng hộp xin quyền theo dõi của hệ thống, ví dụ App Tracking Transparency trên iOS
---

# Cookie Consent · Đồng ý cookie

## Tổng quan

Xin phép dùng cookie không thiết yếu, nút Chấp nhận và Từ chối ngang hàng, đổi lại được sau.

## Khi nào dùng / không dùng

**Dùng khi**

- có cookie phân tích/quảng cáo (GDPR, NĐ 13/2023 VN)

**Không dùng khi**

- chỉ cookie thiết yếu → không cần hỏi, chỉ ghi ở chính sách

## Giải phẫu & biến thể

**Giải phẫu:** tiêu đề + 1–2 câu · Chấp nhận tất cả · Từ chối (cùng độ nổi bật) · Tuỳ chỉnh → bảng nhóm cookie · link chính sách

**Biến thể:**
- `bottom banner` — mặc định, không chặn nội dung (GOV.UK)
- `modal` — chỉ khi luật yêu cầu chặn trước (Patagonia dùng dạng này)
- `preferences panel` — bật/tắt từng nhóm

**Nội dung:**
- nút “Chấp nhận cookie phân tích” / “Từ chối cookie phân tích” (GOV.UK)
- không “Đồng ý” vs “Tìm hiểu thêm” (lừa)

**Hành vi:** role `region aria-label=Cookie (banner) hoặc dialog (modal)`. Bàn phím: focus vào banner không bắt buộc; Tab tới được ngay sau skip link

## Theo nền tảng

**Tương đương native:** html-css: `section[aria-label] / dialog`; note: `chỉ web (luật cookie); app dùng hộp xin quyền theo dõi của hệ thống, ví dụ App Tracking Transparency trên iOS`

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

- `first-visit`
- `preferences-open`
- `accepted`
- `rejected`

## Accessibility

- không che nút chính của trang trên phone > 30% chiều cao
- ghi nhớ lựa chọn; link “Cài đặt cookie” ở footer

## Code mẫu

**kit** (cần `skill/kit/kit.css` + `kit.js`)

```html
<div class="ui-cookie" data-ui-cookie="" role="region" aria-label="Cài đặt cookie"> <p>Chúng tôi dùng cookie thiết yếu để trang hoạt động. Bạn có muốn bật thêm cookie phân tích để chúng tôi biết trang nào cần cải thiện? <a href="#">Chính sách cookie</a></p> <div class="ui-cookie__actions"><button class="ui-btn ui-btn--outline" data-consent="reject">Từ chối cookie phân tích</button><button class="ui-btn ui-btn--outline" data-consent="accept">Chấp nhận cookie phân tích</button></div> </div>
```

## Checklist

- [ ] Từ chối = Chấp nhận về độ nổi bật
- [ ] Không tick sẵn
- [ ] Đổi lại được

## Reference tiêu biểu

- `ref-000101` — Patagonia — consent cookie dạng modal mờ nền
- `ref-000105` — GOV.UK Design System — question pages, check answers, task list, cookie banner, phase banner
