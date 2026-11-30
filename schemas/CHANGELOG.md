# Schema changelog

Schema có version riêng theo semver. Tăng **major** khi đổi tên hoặc xóa trường bắt buộc, **minor** khi thêm trường tùy chọn, **patch** khi sửa mô tả/regex không làm hỏng dữ liệu cũ.

## 2.0.0 — 2026-11-28
- Bản đầu của schema v2: `_defs`, `entity.base` + 12 schema theo kind, `reference`, `annotation`, `token` (DTCG), `eval-case`.
- Kế thừa: `platform_overrides[<platform>].form_factors[<ff>]` cho phép override lồng.
- `status: deprecated` bắt buộc có `replaced_by`.
