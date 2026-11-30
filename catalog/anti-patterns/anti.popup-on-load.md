---
id: anti.popup-on-load
kind: anti-pattern
name: Popup on Load
name_vi: Popup bật ngay khi vào trang
summary: Modal or full-screen popup covering content immediately on arrival.
summary_vi: Popup/modal che nội dung ngay khi vừa vào trang.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- overlay
- marketing
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- ptn.popup-strategy
- cmp.slide-in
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
- title: webapp-ui-design — ghi chú nghiên cứu popup
  url: own:docs/research/popups-overlays.md
  type: own
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
symptom: Dialog marketing mở trong 0–3s đầu, trước khi người dùng tương tác; nhiều popup trong một phiên.
why_bad: Phá niềm tin, tăng thoát trang; Google phạt interstitial xâm lấn trên mobile.
detect:
  method: manual
  note: mở trang ở phone, đếm overlay trong 5s đầu
fix:
- ptn.popup-strategy
- cmp.slide-in
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Popup on Load · Popup bật ngay khi vào trang

## Tổng quan

Popup/modal che nội dung ngay khi vừa vào trang.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Dialog marketing mở trong 0–3s đầu, trước khi người dùng tương tác; nhiều popup trong một phiên.

**Vì sao tệ:** Phá niềm tin, tăng thoát trang; Google phạt interstitial xâm lấn trên mobile.

**Phát hiện:** manual (mở trang ở phone, đếm overlay trong 5s đầu)

**Sửa bằng:** `ptn.popup-strategy`, `cmp.slide-in`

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

Chưa có reference đã duyệt. Thử `uid refs anti.popup-on-load --all`.
