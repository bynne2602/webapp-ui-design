# ADR 0001 — Markdown + YAML frontmatter là nguồn sự thật

**Trạng thái:** chấp nhận · 2026-11-28

## Bối cảnh
Tri thức UI cần (a) người viết/duyệt dễ qua PR, (b) máy đọc được để tìm/resolve, (c) AI đọc trực tiếp khi không có engine.

## Quyết định
Mỗi entity = 1 file `catalog/<dir>/<id>.md`: frontmatter YAML (dữ liệu có cấu trúc, kiểm bằng JSON Schema) + thân Markdown 9 mục cố định. `dist/` (JSON, SQLite) là sản phẩm build, không commit.

## Hệ quả
+ Diff đọc được, review bằng PR, AI đọc file thô được.
+ Schema bắt lỗi sớm trong CI.
− Phải build trước khi truy vấn; trùng lặp nhẹ giữa frontmatter và thân.
Loại bỏ: database làm nguồn (khó review), JSON thuần (khó viết văn bản dài).
