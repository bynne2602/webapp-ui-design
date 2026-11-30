# Viết entity tốt

1. `uid search` trước — tránh trùng. Gần giống → bổ sung `aliases` thay vì tạo mới.
2. `uid new <kind> <slug>` → điền mọi `TODO`.
3. **Viết bằng lời của bạn.** Guideline nền tảng: tóm tắt + link `sources`, không dán nguyên văn.
4. `summary_vi` một câu, nói nó *làm gì*, không phải nó *là gì*.
5. `use_when` / `avoid_when` cụ thể, kiểm được.
6. `platform_overrides` chỉ ghi phần **khác** base.
7. Code mẫu tự viết, dùng token, đủ states, có a11y.
8. Liên kết: `related`, `anti_patterns`, `tokens` phải trỏ ID/token tồn tại (validator kiểm).
9. `uid validate --strict && pytest -q && python evals/run.py`.

## Lên `reviewed` / `stable`
- `reviewed`: một người (không phải tác giả, không phải AI) đọc và xác nhận đúng.
- `stable`: + ≥2 reference chất lượng ≥3 và code ≥2 framework.
Hiện **toàn bộ 180 entity là `draft`** (do Claude viết) — việc duyệt là ưu tiên số 1.
