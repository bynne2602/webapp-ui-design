---
id: ptn.empty-state
kind: pattern
name: Empty State
name_vi: Trạng thái rỗng
aliases:
- no data
- zero state
- blank slate
- không có dữ liệu
summary: 'What a view shows when there is nothing yet: explain, then offer the next action.'
summary_vi: 'Màn hình hiển thị gì khi chưa có dữ liệu: giải thích rồi đưa hành động tiếp theo.'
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
- state
- onboarding
- core
use_when:
- mọi danh sách, bảng, dashboard, kết quả tìm kiếm
avoid_when:
- —
related:
- ptn.error-state
- ptn.loading-state
- ptn.onboarding
- cmp.data-table
- cmp.list
anti_patterns:
- anti.blank-screen-no-guidance
a11y:
- nội dung là text thật, ảnh minh họa alt rỗng
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Designing Empty States
  url: https://www.nngroup.com/articles/empty-state-interface-design/
  type: research
  accessed: '2026-11-28'
  note: 'Không để trống trơn: nói trạng thái, gợi ý cách lấp, link tới tác vụ chính.'
maintainers:
- '@bynne2602'
problem: Màn hình trắng khiến người dùng tưởng lỗi hoặc không biết làm gì.
solution: Phân biệt 3 loại rỗng (lần đầu, không có kết quả, đã xử lý hết) và đưa đúng thông điệp + hành động cho từng loại.
steps:
- Minh họa/icon nhẹ
- Tiêu đề nói trạng thái
- 1 câu giải thích
- CTA chính (Tạo…, Xóa bộ lọc)
components:
- cmp.button
- cmp.image
variants:
- first-use (mời tạo)
- no-results (gợi ý sửa truy vấn, xóa bộ lọc)
- 'cleared (chúc mừng: “Hết việc rồi!”)'
- no-permission
copy_guidelines:
- “Chưa có hóa đơn nào” + “Tạo hóa đơn đầu tiên”
- không đổ lỗi người dùng
metrics:
- '% người bấm CTA từ empty state'
checklist:
- Có CTA
- Phân biệt 3 loại rỗng
implementations:
  html-css: '<section class="empty" aria-labelledby="e1"><svg class="ui-icon" aria-hidden="true"><use href="#i-inbox"/></svg><h2 id="e1">Chưa có đơn hàng nào</h2><p>Đơn mới sẽ hiện ở đây ngay khi khách đặt.</p><a class="ui-btn ui-btn--primary" href="/san-pham/moi">Thêm sản phẩm đầu tiên</a></section>

    <style>.empty{display:grid;justify-items:center;gap:var(--space-3);padding:var(--space-12) var(--space-4);text-align:center;color:var(--color-text-muted)}.empty h2{color:var(--color-text-default);font-size:var(--font-size-xl)}</style>'
---

# Empty State · Trạng thái rỗng

## Tổng quan

Màn hình hiển thị gì khi chưa có dữ liệu: giải thích rồi đưa hành động tiếp theo.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi danh sách, bảng, dashboard, kết quả tìm kiếm

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Vấn đề:** Màn hình trắng khiến người dùng tưởng lỗi hoặc không biết làm gì.

**Giải pháp:** Phân biệt 3 loại rỗng (lần đầu, không có kết quả, đã xử lý hết) và đưa đúng thông điệp + hành động cho từng loại.

**Các bước:**
1. Minh họa/icon nhẹ
2. Tiêu đề nói trạng thái
3. 1 câu giải thích
4. CTA chính (Tạo…, Xóa bộ lọc)

**Component:** `cmp.button`, `cmp.image`

**Biến thể:**
- first-use (mời tạo)
- no-results (gợi ý sửa truy vấn, xóa bộ lọc)
- cleared (chúc mừng: “Hết việc rồi!”)
- no-permission

**Viết nội dung:**
- “Chưa có hóa đơn nào” + “Tạo hóa đơn đầu tiên”
- không đổ lỗi người dùng

**Đo hiệu quả:** % người bấm CTA từ empty state

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- nội dung là text thật, ảnh minh họa alt rỗng

## Code mẫu

**html-css**

```html
<section class="empty" aria-labelledby="e1"><svg class="ui-icon" aria-hidden="true"><use href="#i-inbox"/></svg><h2 id="e1">Chưa có đơn hàng nào</h2><p>Đơn mới sẽ hiện ở đây ngay khi khách đặt.</p><a class="ui-btn ui-btn--primary" href="/san-pham/moi">Thêm sản phẩm đầu tiên</a></section>
<style>.empty{display:grid;justify-items:center;gap:var(--space-3);padding:var(--space-12) var(--space-4);text-align:center;color:var(--color-text-muted)}.empty h2{color:var(--color-text-default);font-size:var(--font-size-xl)}</style>
```

## Checklist

- [ ] Có CTA
- [ ] Phân biệt 3 loại rỗng

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.empty-state --all`.
