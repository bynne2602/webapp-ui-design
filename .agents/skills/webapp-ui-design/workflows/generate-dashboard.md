# Workflow: generate-dashboard — mật độ dữ liệu, chart, filter, table

**Input:** dữ liệu, KPI, người dùng · **Engine:** `show lay.saas-dashboard`, `cmp.chart`, `cmp.data-table` · **Output:** layout dày + chart + bảng + states

## Bước

1. **Câu hỏi trước biểu đồ:** người dùng mở dashboard để trả lời câu gì? Viết 3–5 câu. Mỗi câu → một widget.
2. `uid show lay.saas-dashboard lay.admin-panel --form-factor desktop` → regions + grid 12 cột.
3. **KPI** (`cmp.stat-tile`): 4–6 cái, mỗi cái có kỳ so sánh, delta có ▲▼ + %, không chỉ màu.
4. **Chart** (`cmp.chart`, `fnd.data-viz-color`): chọn theo câu hỏi — xu hướng = line, so sánh = bar, tỷ trọng ≤ 5 = stacked bar. Tiêu đề là kết luận. Màu `color.data.1–6`.
5. **Bảng** (`cmp.data-table`): số căn phải tabular, tiền `1.250.000 ₫`, ngày `dd/MM/yyyy`, sort, filter (`ptn.search-filter`), bulk action, pagination, sticky header.
6. **Density:** `fnd.density` — compact cho vận hành, comfortable cho SaaS chung. Touch vẫn ≥ 44px.
7. **Bộ lọc thời gian toàn cục** ở topbar, lưu trong URL.
8. **States từng widget:** loading (`cmp.skeleton`), empty (`ptn.empty-state`), error có thử lại (`ptn.error-state`), không quyền.
9. **Tablet:** sidebar → `cmp.navigation-rail`, KPI 2×2, bảng ẩn cột phụ. Phone: đổi bảng thành `cmp.list`.
10. Kiểm + checklist.

## Tránh
`anti.chart-junk`, `anti.color-only-status`, `anti.infinite-spinner`, `anti.hamburger-on-desktop`.

## Ngành
fintech → `ind.fintech` (màu tăng/giảm theo thị trường, token `color.finance.*`, preset `fintech-trust`); ecommerce → `ind.ecommerce`.
