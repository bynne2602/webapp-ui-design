# Reference & license

## License của repo
| Phần | License |
|---|---|
| Code (engine, tools, adapters, pipeline, examples) | MIT (`LICENSE`) |
| Catalog, tokens, skill text, docs | CC-BY-4.0 (`LICENSE-CONTENT.md`) |
| Media reference tự chụp (`license: own`) | CC-BY-4.0 |
| Guideline Apple / Google / Microsoft | **không chép** — chỉ tóm tắt bằng lời của dự án + link nguồn trong `sources` |

## Reference
- Manifest: `references/manifests/{web,ios,android,desktop,motion}.jsonl`, mỗi dòng một `ref-NNNNNN` (schema `reference.schema.json`).
- Annotation vùng: `references/annotations/<ref>.json`. Bộ sưu tập: `references/collections/*.yaml`.
- Media không ở trong git (`references/media/` gitignored, đường dẫn theo sha256) — xem `references/STORAGE.md`.

Hiện có 31 reference: **18 ảnh tự chụp** từ demo tự viết (license `own`) và **13 link-only** tới trang guideline chính thức (không lưu media). Tất cả do Claude gán nhãn và tự duyệt — cần người kiểm lại.

## Quy tắc
1. `license: unknown` → build fail.
2. Media chỉ được nhúng/publish khi license `redistributable: true` (own, CC-BY, CC0, MIT).
3. Thu thập tôn trọng robots.txt + ToS; không đăng nhập, không vượt paywall, không dữ liệu cá nhân.
4. Reference-to-code học **cấu trúc** (bố cục, phân cấp, khoảng cách), không lấy logo, tên, ảnh, câu chữ, màu thương hiệu đặc trưng.
