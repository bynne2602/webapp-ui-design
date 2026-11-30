# Workflow: redesign-ui — làm lại UI cũ mà không phá luồng

**Input:** UI hiện có (ảnh/URL/code) + mục tiêu · **Engine:** `audit-ui` → `brief` → `tokens generate` · **Output:** bản trước/sau, token mới, code, danh sách thay đổi

## Bước

1. **Audit trước** (`audit-ui.md`) — redesign không có audit là đổi màu cho vui.
2. **Giữ lại gì:** liệt kê luồng, vị trí điều hướng, từ ngữ quen thuộc mà người dùng đã học. Thay đổi những thứ này cần lý do.
3. **Mục tiêu đo được:** ví dụ “giảm 1 bước checkout”, “đạt AA”, “KPI chính thấy ngay trên 1280×800”.
4. **Chọn style** theo ngành + brand: `uid search "style cho <ngành>" --kind style`. Kiểm `a11y_risks` và `performance_cost` của style.
5. **Token trước, màn hình sau:**
   ```bash
   $S tokens generate --brand-color "#2563eb" --name acme --preset minimal
   $S check contrast --preset acme
   ```
6. **Map cũ → mới** từng vùng: `header cũ → cmp.top-app-bar`, `bảng → cmp.data-table + ptn.search-filter`… Mỗi map một dòng.
7. **Sinh code** theo `generate-ui.md`, từng màn hình, đủ states.
8. **Bảng thay đổi:** vùng · trước · sau · lý do (ID entity) · rủi ro.
9. Chạy lại `check ux` + `check contrast`; điểm 6 trục phải tăng ở trục mục tiêu và không giảm trục khác.

## Tránh
Đổi vị trí điều hướng chính không báo; xóa tính năng ít dùng mà không hỏi; thêm motion trang trí (`anti.scroll-jacking`, `mot.parallax` quá mức); `anti.nested-cards` khi “làm cho hiện đại”.
