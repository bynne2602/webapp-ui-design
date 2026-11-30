---
id: ptn.onboarding
kind: pattern
name: Onboarding
name_vi: Làm quen ban đầu
aliases:
- first run
- welcome
- walkthrough
- hướng dẫn lần đầu
summary: 'Get new users to their first success quickly: ask only what''s needed, teach in context, skip slideshows.'
summary_vi: 'Đưa người mới tới thành công đầu tiên nhanh nhất: chỉ hỏi điều cần, dạy đúng ngữ cảnh, bỏ slideshow.'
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
- onboarding
- activation
use_when:
- app có thiết lập ban đầu (chọn mục tiêu, kết nối dữ liệu)
avoid_when:
- chuỗi 4–5 màn giới thiệu tính năng trước khi dùng
related:
- ptn.empty-state
- ptn.permission-request
- ptn.authentication
- ux.cognitive-load
anti_patterns:
- anti.forced-account-creation
- anti.permission-on-launch
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Mobile-App Onboarding
  url: https://www.nngroup.com/articles/mobile-app-onboarding/
  type: research
  accessed: '2026-11-28'
  note: Hạn chế onboarding; nếu có thì ngắn, bỏ qua được, chỉ nói điều mới.
maintainers:
- '@bynne2602'
problem: Người dùng bỏ đi trước khi thấy giá trị vì phải đọc giới thiệu dài hoặc điền quá nhiều.
solution: Hỏi tối thiểu (1–3 câu cá nhân hóa), dùng dữ liệu mẫu cho trạng thái rỗng, checklist khởi động và gợi ý theo ngữ cảnh.
steps:
- Màn chào 1 câu giá trị + CTA
- 1–3 câu hỏi cá nhân hóa (bỏ qua được)
- Xin quyền đúng lúc (ptn.permission-request)
- Vào app với dữ liệu mẫu hoặc checklist 3–5 việc
components:
- cmp.button
- cmp.progress
- cmp.card
- cmp.list
variants:
- checklist khởi động
- dữ liệu mẫu
- coach mark theo ngữ cảnh
copy_guidelines:
- nói lợi ích, không nói tính năng
- cho “Bỏ qua” ở mọi bước không bắt buộc
metrics:
- tỉ lệ kích hoạt (activation)
- time-to-value
checklist:
- ≤ 3 câu hỏi
- Bỏ qua được
- Không xin quyền ngay khi mở
---

# Onboarding · Làm quen ban đầu

## Tổng quan

Đưa người mới tới thành công đầu tiên nhanh nhất: chỉ hỏi điều cần, dạy đúng ngữ cảnh, bỏ slideshow.

## Khi nào dùng / không dùng

**Dùng khi**

- app có thiết lập ban đầu (chọn mục tiêu, kết nối dữ liệu)

**Không dùng khi**

- chuỗi 4–5 màn giới thiệu tính năng trước khi dùng

## Giải phẫu & biến thể

**Vấn đề:** Người dùng bỏ đi trước khi thấy giá trị vì phải đọc giới thiệu dài hoặc điền quá nhiều.

**Giải pháp:** Hỏi tối thiểu (1–3 câu cá nhân hóa), dùng dữ liệu mẫu cho trạng thái rỗng, checklist khởi động và gợi ý theo ngữ cảnh.

**Các bước:**
1. Màn chào 1 câu giá trị + CTA
2. 1–3 câu hỏi cá nhân hóa (bỏ qua được)
3. Xin quyền đúng lúc (ptn.permission-request)
4. Vào app với dữ liệu mẫu hoặc checklist 3–5 việc

**Component:** `cmp.button`, `cmp.progress`, `cmp.card`, `cmp.list`

**Biến thể:**
- checklist khởi động
- dữ liệu mẫu
- coach mark theo ngữ cảnh

**Viết nội dung:**
- nói lợi ích, không nói tính năng
- cho “Bỏ qua” ở mọi bước không bắt buộc

**Đo hiệu quả:** tỉ lệ kích hoạt (activation); time-to-value

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] ≤ 3 câu hỏi
- [ ] Bỏ qua được
- [ ] Không xin quyền ngay khi mở

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.onboarding --all`.
