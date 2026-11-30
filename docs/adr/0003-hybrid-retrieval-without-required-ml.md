# ADR 0003 — Tìm kiếm lai, không bắt buộc ML

**Trạng thái:** chấp nhận · 2026-11-28

## Quyết định
BM25 (SQLite FTS5, fallback Python) + facet + synonym là lõi; semantic là tuỳ chọn (hashing vector mặc định, sentence-transformers nếu cài). Công thức xếp hạng cố định trong `retrieval/ranking.py`.

## Lý do
Skill phải chạy trên máy người dùng và môi trường agent chỉ có Python chuẩn. Catalog vài trăm entity → BM25 + synonym đủ tốt (Recall@3 eval nội bộ 96,7%, bộ unseen 11/13), rẻ và giải thích được.

## Hệ quả
Câu hỏi diễn đạt khác hẳn từ vựng catalog có thể trượt → bù bằng `synonyms.yaml` và eval câu thật. Khi catalog > ~2.000 entity hoặc eval thật < 85% thì xem lại (P2).
