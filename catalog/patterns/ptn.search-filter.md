---
id: ptn.search-filter
kind: pattern
name: Search & Filter
name_vi: Tìm kiếm và lọc
aliases:
- faceted search
- filters
- bộ lọc
- sort
summary: Combine query, facets, sort and result count so users narrow large sets quickly and can undo filters.
summary_vi: Kết hợp truy vấn, bộ lọc, sắp xếp và số kết quả để thu hẹp tập lớn nhanh và gỡ lọc dễ.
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
- search
- data
- ecommerce
use_when:
- danh mục sản phẩm, bảng quản trị, thư viện nội dung
avoid_when:
- < 20 mục
related:
- cmp.search-field
- ptn.empty-state
- ptn.command-palette
- ind.ecommerce
- ux.hicks-law
anti_patterns:
- anti.blank-screen-no-guidance
form_factor_overrides:
  phone:
    notes:
    - bộ lọc trong bottom sheet, nút “Xem 128 kết quả” dính đáy
  desktop:
    notes:
    - sidebar trái cố định, áp dụng ngay không cần nút
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Filters vs. Facets
  url: https://www.nngroup.com/articles/filters-vs-facets/
  type: research
  accessed: '2026-11-28'
  note: Facet mạnh nhưng tốn công; chỉ đầu tư khi người dùng thật sự cần.
maintainers:
- '@bynne2602'
problem: Người dùng không tìm được thứ cần trong tập lớn, hoặc lọc xong ra 0 kết quả mà không biết vì sao.
solution: Ô tìm + bộ lọc theo facet có số lượng, chip bộ lọc đang áp dụng (gỡ từng cái), sort rõ ràng, trạng thái lọc lưu trong URL.
steps:
- Nhập truy vấn (gợi ý sau 2 ký tự)
- Chọn facet (hiện số lượng)
- Xem chip đang lọc + số kết quả
- Sắp xếp
- 0 kết quả → gợi ý nới lọc
components:
- cmp.search-field
- cmp.checkbox
- cmp.badge
- cmp.select
- cmp.sheet
- cmp.data-table
- cmp.slider
variants:
- sidebar filters (desktop)
- bottom sheet filters (mobile)
- inline chips
- saved views
copy_guidelines:
- “128 kết quả”
- “Xóa tất cả bộ lọc”
metrics:
- tỉ lệ tìm ra (click kết quả)
- '% tìm kiếm 0 kết quả'
checklist:
- Trạng thái lọc trong URL
- Có chip gỡ lọc
- Có trạng thái 0 kết quả
---

# Search & Filter · Tìm kiếm và lọc

## Tổng quan

Kết hợp truy vấn, bộ lọc, sắp xếp và số kết quả để thu hẹp tập lớn nhanh và gỡ lọc dễ.

## Khi nào dùng / không dùng

**Dùng khi**

- danh mục sản phẩm, bảng quản trị, thư viện nội dung

**Không dùng khi**

- < 20 mục

## Giải phẫu & biến thể

**Vấn đề:** Người dùng không tìm được thứ cần trong tập lớn, hoặc lọc xong ra 0 kết quả mà không biết vì sao.

**Giải pháp:** Ô tìm + bộ lọc theo facet có số lượng, chip bộ lọc đang áp dụng (gỡ từng cái), sort rõ ràng, trạng thái lọc lưu trong URL.

**Các bước:**
1. Nhập truy vấn (gợi ý sau 2 ký tự)
2. Chọn facet (hiện số lượng)
3. Xem chip đang lọc + số kết quả
4. Sắp xếp
5. 0 kết quả → gợi ý nới lọc

**Component:** `cmp.search-field`, `cmp.checkbox`, `cmp.badge`, `cmp.select`, `cmp.sheet`, `cmp.data-table`, `cmp.slider`

**Biến thể:**
- sidebar filters (desktop)
- bottom sheet filters (mobile)
- inline chips
- saved views

**Viết nội dung:**
- “128 kết quả”
- “Xóa tất cả bộ lọc”

**Đo hiệu quả:** tỉ lệ tìm ra (click kết quả); % tìm kiếm 0 kết quả

## Theo nền tảng

- **phone**: bộ lọc trong bottom sheet, nút “Xem 128 kết quả” dính đáy
- **desktop**: sidebar trái cố định, áp dụng ngay không cần nút

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Trạng thái lọc trong URL
- [ ] Có chip gỡ lọc
- [ ] Có trạng thái 0 kết quả

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.search-filter --all`.
