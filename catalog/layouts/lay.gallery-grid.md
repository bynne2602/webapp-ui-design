---
id: lay.gallery-grid
kind: layout
name: Gallery Grid
name_vi: Bố cục lưới ảnh
aliases:
- photo grid
- masonry
- lưới ảnh
summary: Responsive grid of media items with consistent aspect ratios, lazy loading and a lightbox.
summary_vi: Lưới ảnh/video responsive, tỉ lệ thống nhất, tải lười và mở lightbox.
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
- web-app
- pwa
- native-app
platforms:
- any
form_factors:
- phone
- tablet
- desktop
industries:
- any
themes:
- light
- dark
tags:
- media
- layout
- gallery
use_when:
- thư viện ảnh, portfolio, BĐS, sản phẩm thời trang, ảnh người dùng
avoid_when:
- dữ liệu cần so sánh thuộc tính → cmp.data-table
related:
- cmp.lightbox
- cmp.image
- ptn.section-gallery
- ptn.infinite-scroll
anti_patterns:
- anti.layout-shift-on-load
- anti.missing-alt-text
tokens:
- space.2
- radius.sm
a11y:
- alt cho ảnh nội dung
- điều hướng lưới bằng phím mũi tên trong app (role=grid) — website dùng link thường
sources:
- title: webapp-ui-design — ghi chú nghiên cứu
  url: own:docs/research/navigation-sticky-footer.md
  type: own
  accessed: '2026-11-28'
- title: One Page Love — Bento Grid Section Examples
  url: https://onepagelove.com/section/bento-grid
  type: article
  accessed: '2026-11-28'
  note: 97 landing thật dùng bento; học cách chia ô theo nhóm nội dung.
maintainers:
- '@bynne2602'
regions:
- toolbar (lọc/sắp xếp/đổi chế độ)
- grid
- lightbox
grid:
  columns: repeat(auto-fill, minmax(160px, 1fr)) (phone 2 cột, desktop 4–6)
  gap: space.2–space.4
  areas:
  - toolbar
  - grid
breakpoints:
  phone: 2–3 cột, gap 4–8px
  tablet: 3–4 cột
  desktop: 4–6 cột hoặc masonry
sections:
- 'Toolbar: đổi lưới/danh sách, lọc'
- 'Lưới: aspect-ratio cố định (1:1, 4:5) hoặc masonry'
- 'Chọn nhiều (app): checkbox góc khi hover/long-press'
content_priority:
- ảnh
- tiêu đề/giá ngắn
scroll_behavior: infinite scroll hoặc phân trang; giữ vị trí khi quay về từ lightbox
checklist:
- aspect-ratio đặt trước (không CLS)
- lazy load
- alt
---

# Gallery Grid · Bố cục lưới ảnh

## Tổng quan

Lưới ảnh/video responsive, tỉ lệ thống nhất, tải lười và mở lightbox.

## Khi nào dùng / không dùng

**Dùng khi**

- thư viện ảnh, portfolio, BĐS, sản phẩm thời trang, ảnh người dùng

**Không dùng khi**

- dữ liệu cần so sánh thuộc tính → cmp.data-table

## Giải phẫu & biến thể

**Vùng:** toolbar (lọc/sắp xếp/đổi chế độ) · grid · lightbox

**Lưới:** columns: repeat(auto-fill, minmax(160px, 1fr)) (phone 2 cột, desktop 4–6); gap: space.2–space.4

**Breakpoint:** phone: 2–3 cột, gap 4–8px; tablet: 3–4 cột; desktop: 4–6 cột hoặc masonry

**Thứ tự section:**
1. Toolbar: đổi lưới/danh sách, lọc
2. Lưới: aspect-ratio cố định (1:1, 4:5) hoặc masonry
3. Chọn nhiều (app): checkbox góc khi hover/long-press

**Ưu tiên nội dung:** ảnh > tiêu đề/giá ngắn

**Cuộn:** infinite scroll hoặc phân trang; giữ vị trí khi quay về từ lightbox

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- alt cho ảnh nội dung
- điều hướng lưới bằng phím mũi tên trong app (role=grid) — website dùng link thường

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] aspect-ratio đặt trước (không CLS)
- [ ] lazy load
- [ ] alt

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs lay.gallery-grid --all`.
