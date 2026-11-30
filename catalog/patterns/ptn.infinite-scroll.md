---
id: ptn.infinite-scroll
kind: pattern
name: Infinite Scroll
name_vi: Cuộn vô hạn
aliases:
- endless scroll
- load more
- lazy list
summary: Append results as the user nears the end; best for feeds, risky for goal-directed lists.
summary_vi: Nạp thêm kết quả khi người dùng gần cuối; hợp với feed, rủi ro với danh sách cần tìm mục cụ thể.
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
- data
- feed
- performance
use_when:
- feed khám phá, ảnh, video ngắn
avoid_when:
- cần footer, cần quay lại vị trí, bảng quản trị → cmp.pagination / “Tải thêm”
related:
- cmp.pagination
- ptn.loading-state
- lay.feed
anti_patterns:
- anti.infinite-spinner
- anti.scroll-jacking
a11y:
- thông báo số mục mới qua aria-live
- bàn phím vẫn tới được footer
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Infinite Scrolling Is Not for Every Website
  url: https://www.nngroup.com/articles/infinite-scrolling/
  type: research
  accessed: '2026-11-28'
  note: Cuộn vô hạn cho duyệt nội dung phẳng; tìm kiếm có mục tiêu dùng phân trang.
maintainers:
- '@bynne2602'
problem: Phân trang làm gián đoạn việc lướt nội dung giải trí.
solution: Nạp trước khi chạm đáy, giữ vị trí khi quay lại, ảo hóa danh sách dài, có nút “Tải thêm” khi cần footer.
steps:
- Sentinel IntersectionObserver gần đáy
- Skeleton cho trang kế
- Lỗi → nút thử lại tại chỗ
- Hết dữ liệu → thông báo cuối
components:
- cmp.list
- cmp.card
- cmp.skeleton
- cmp.pagination
variants:
- auto
- load-more button
- hybrid (auto 3 trang rồi nút)
metrics:
- thời gian phiên
- tỉ lệ quay lại đúng vị trí
checklist:
- Giữ vị trí khi back
- Có thông báo hết dữ liệu
- Footer vẫn tới được
implementations:
  html-css: '<ul id="feed">…</ul>

    <button id="more" class="ui-btn ui-btn--outline">Xem thêm 20 bài</button>

    <script>/* Tự tải khi nút vào màn hình (IntersectionObserver) nhưng vẫn giữ nút cho bàn phím; giữ vị trí khi quay lại; có footer thì dùng nút thay vì cuộn vô hạn */</script>'
---

# Infinite Scroll · Cuộn vô hạn

## Tổng quan

Nạp thêm kết quả khi người dùng gần cuối; hợp với feed, rủi ro với danh sách cần tìm mục cụ thể.

## Khi nào dùng / không dùng

**Dùng khi**

- feed khám phá, ảnh, video ngắn

**Không dùng khi**

- cần footer, cần quay lại vị trí, bảng quản trị → cmp.pagination / “Tải thêm”

## Giải phẫu & biến thể

**Vấn đề:** Phân trang làm gián đoạn việc lướt nội dung giải trí.

**Giải pháp:** Nạp trước khi chạm đáy, giữ vị trí khi quay lại, ảo hóa danh sách dài, có nút “Tải thêm” khi cần footer.

**Các bước:**
1. Sentinel IntersectionObserver gần đáy
2. Skeleton cho trang kế
3. Lỗi → nút thử lại tại chỗ
4. Hết dữ liệu → thông báo cuối

**Component:** `cmp.list`, `cmp.card`, `cmp.skeleton`, `cmp.pagination`

**Biến thể:**
- auto
- load-more button
- hybrid (auto 3 trang rồi nút)

**Đo hiệu quả:** thời gian phiên; tỉ lệ quay lại đúng vị trí

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- thông báo số mục mới qua aria-live
- bàn phím vẫn tới được footer

## Code mẫu

**html-css**

```html
<ul id="feed">…</ul>
<button id="more" class="ui-btn ui-btn--outline">Xem thêm 20 bài</button>
<script>/* Tự tải khi nút vào màn hình (IntersectionObserver) nhưng vẫn giữ nút cho bàn phím; giữ vị trí khi quay lại; có footer thì dùng nút thay vì cuộn vô hạn */</script>
```

## Checklist

- [ ] Giữ vị trí khi back
- [ ] Có thông báo hết dữ liệu
- [ ] Footer vẫn tới được

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.infinite-scroll --all`.
