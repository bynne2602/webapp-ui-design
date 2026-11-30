# Retrieval

1. **Chuẩn hoá**: bỏ dấu (`fold`), alias facet (`glass` → `glassmorphism`).
2. **Mở rộng**: `taxonomy/synonyms.yaml` thêm từ + đánh dấu ID ưu tiên.
3. **Lọc facet**: entity không khớp (và không phải `any`) bị loại; khớp qua `any` được 0.5.
4. **BM25**: SQLite FTS5 (`unicode61 remove_diacritics 2`), trọng số cột id/name/aliases/summary/tags/body; không có FTS5 → BM25 thuần Python.
5. **Semantic** (tuỳ chọn): `uid build --vector`.
6. **Xếp hạng**:
```
score = 0.45·BM25_norm + 0.30·semantic + 0.15·facet + 0.05·status + 0.05·ref_quality − 0.5·deprecated
```
Không có vector → trọng số semantic dồn cho BM25 (0.75).

## Giới hạn thật
- “Semantic” mặc định là **hashing vector** (n-gram băm, 2048 chiều) — chỉ bắt trùng từ/âm tiết, **không** hiểu nghĩa. Muốn embedding thật: `pip install ".[embed]"` và `UID_EMBED_MODEL=…` (chưa đo trong repo này).
- `refs-like` dùng **dHash** 64-bit — tìm ảnh gần giống bố cục/sáng tối, không hiểu nội dung (không phải CLIP).
- Eval retrieval phần lớn do chính người viết catalog soạn → có thiên lệch; bộ “unseen” 13 câu đạt 11/13. Catalog còn thiếu: context menu, stepper/wizard, gallery grid.
