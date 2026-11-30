---
id: lay.feed
kind: layout
name: Feed
name_vi: Bảng tin
aliases:
- timeline feed
- news feed
- social feed
- bảng tin
summary: Single-column stream of cards with infinite loading, top app bar and bottom tab bar on phones.
summary_vi: Dòng card một cột, nạp vô hạn, thanh tiêu đề trên và tab bar dưới trên điện thoại.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- native-app
- pwa
- web-app
platforms:
- any
form_factors:
- phone
- tablet
- desktop
industries:
- entertainment
- any
themes:
- light
- dark
tags:
- layout
- mobile
- feed
use_when:
- mạng xã hội, tin tức, video ngắn, hoạt động
avoid_when:
- dữ liệu cần so sánh
related:
- ptn.infinite-scroll
- ptn.pull-to-refresh
- cmp.card
- cmp.tab-bar
anti_patterns:
- anti.stretched-phone-layout
- anti.autoplay-with-sound
form_factor_overrides:
  desktop:
    notes:
    - giữ feed ≤ 640px, thêm cột phụ thay vì kéo giãn card
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: WAI-ARIA APG — Feed Pattern
  url: https://www.w3.org/WAI/ARIA/apg/patterns/feed/
  type: spec
  accessed: '2026-11-28'
  note: role feed với article aria-posinset/setsize; aria-busy khi nạp thêm.
maintainers:
- '@bynne2602'
regions:
- top-app-bar
- main
- tab-bar
grid:
  columns: 1fr (max 640px giữa ở desktop)
  areas:
  - top-app-bar
  - main
  - tab-bar
breakpoints:
  phone: 1 cột toàn chiều ngang
  tablet: 1 cột 640px giữa hoặc 2 cột
  desktop: '3 cột: nav trái, feed giữa, gợi ý phải'
content_priority:
- nội dung mới
- hành động tương tác
- tạo bài
scroll_behavior: app bar ẩn khi cuộn xuống, hiện khi cuộn lên; ptn.pull-to-refresh
checklist:
- Giữ vị trí khi back
- Media tắt tiếng mặc định
---

# Feed · Bảng tin

## Tổng quan

Dòng card một cột, nạp vô hạn, thanh tiêu đề trên và tab bar dưới trên điện thoại.

## Khi nào dùng / không dùng

**Dùng khi**

- mạng xã hội, tin tức, video ngắn, hoạt động

**Không dùng khi**

- dữ liệu cần so sánh

## Giải phẫu & biến thể

**Vùng:** top-app-bar · main · tab-bar

**Lưới:** columns: 1fr (max 640px giữa ở desktop)

**Breakpoint:** phone: 1 cột toàn chiều ngang; tablet: 1 cột 640px giữa hoặc 2 cột; desktop: 3 cột: nav trái, feed giữa, gợi ý phải

**Ưu tiên nội dung:** nội dung mới > hành động tương tác > tạo bài

**Cuộn:** app bar ẩn khi cuộn xuống, hiện khi cuộn lên; ptn.pull-to-refresh

## Theo nền tảng

- **desktop**: giữ feed ≤ 640px, thêm cột phụ thay vì kéo giãn card

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Giữ vị trí khi back
- [ ] Media tắt tiếng mặc định

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs lay.feed --all`.
