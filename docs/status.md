# Trạng thái thật (29/11/2026, bản v6)

## Mới trong v6
| Phần | Bằng chứng |
|---|---|
| Luật sáng/tối `15-theming-dark-light.md` (THM-01…13) | `tools/audit_themes.py`: 10 preset × 3 theme, 1287/1287 cặp contrast đạt, không nền đen tuyền, không chữ trắng tuyền trên nền tối, không nhấn neon; `tests/test_theme_audit.py` |
| Luật responsive `16-responsive.md` (RSP-01…13) | Bảng đổi bố cục 14 component; số đo 3 khung 1440/820/390 từ site thật (khối RESPONSIVE-DATA) |
| Luật hành vi người dùng `17-user-behavior.md` (BHV-01…14) | Nguồn nghiên cứu có DOI/URL; link đã kiểm (xem mục Nguồn) |
| Thư viện component `18-component-library.md` + `docs/dataset/components/*.csv` | Chụp trên máy người dùng bằng `pipeline/collect/component_capture.py` (tôn trọng robots.txt); số mẫu thật mỗi loại ghi trong file, loại nào dưới 500 thì ghi rõ, không bù bằng mẫu giả |
| Sửa xuất token | Màu sáng rò sang dark/high-contrast (39 cặp) đã sửa trong `tokens_export.load_tree` |
| Catalog | 236 entity `reviewed`, 3 `stable` theo yêu cầu người dùng ("lấy hết, không cần nháp"); người dùng duyệt, nội dung vẫn do Claude viết |

## Giới hạn của dataset component
- Ảnh cắt component chỉ nằm trên máy người dùng, không đưa vào repo hay zip; repo chỉ chứa số đo và thuộc tính cấu trúc.
- Nhận diện component bằng heuristic DOM (role, thẻ, class), có thể nhầm loại; site chặn robots hoặc lỗi HTTP bị bỏ.
- Chế độ tối đo bằng `prefers-color-scheme: dark`; site chỉ có nút đổi theme bằng JS mà không theo hệ thống sẽ ghi là "không hỗ trợ".

---

# Bản v4 (28/11/2026)

## Chạy được và đã kiểm
| Phần | Bằng chứng |
|---|---|
| Taxonomy + 18 file JSON Schema (12 kind + base, defs, reference, annotation, token, eval-case) | `uid validate --strict` → 0 lỗi, 0 cảnh báo |
| Catalog 239 entity (60 component, 44 pattern, 39 anti-pattern, 16 industry, 15 foundation, 12 style, 12 layout, 11 platform, 10 motion, 7 interaction, 7 ux, 6 a11y) | validate --strict + test dữ liệu |
| Engine: build, search (FTS5/BM25 + facet + synonym), show/resolve, related, refs, list, stats | 51 test pytest |
| Token DTCG 3 tầng, 10 preset (thêm editorial, warm-commerce, dark-tech, playful, clinical, luxe) × light/dark, contrast mọi cặp đạt | `uid check contrast` mọi preset |
| Export css, tailwind v3/v4, swiftui, compose, flutter, figma, json | test xuất file; tên biến hợp lệ |
| `uid tokens generate` từ màu brand (tự chọn bậc đạt 4.5:1) | test |
| `uid check ux` (12 luật HTML tĩnh → anti.*) | eval audit recall 100% trên fixture |
| `uid brief` + prompt image/builder | eval generation |
| Skill (SKILL.md 95 dòng, 15 workflow, 8 references, 2 prompts) + 8 adapter | `uid sync-skill --check` |
| npx installer `init/doctor` | chạy thử vào thư mục tạm |
| Catalog browser tĩnh | Playwright 1280/390, 0 lỗi JS |
| Pipeline 6 bước | chạy thử batch giả |
| 3 example web | `check ux` sạch, Playwright 1280/390 không tràn |
| `uid render`, `uid critique`, `uid check polish` (Playwright Python) | test tích hợp trang tốt/xấu; example 01 = 98, gallery = 99 |
| Bộ kit `skill/kit/` (kit.css, kit.js, 33 icon tự vẽ): nút 10 biến thể, navbar/mega menu/menu, dialog/sheet/drawer/lightbox, popup có tần suất, cookie, toast, CTA bar, stepper, footer… | 7 test hành vi Playwright (bàn phím, Esc, focus, lưu tần suất) |
| 8 golden screen theo ngành (`examples/golden/`) | critique 98–100, đã tự nhìn ảnh và sửa; `evals --suite visual` 10/10 |

## Chạy được nhưng chưa kiểm đủ
- `check a11y|responsive|target-size` cần Playwright **Python** (`pip install playwright`) — môi trường tạo repo chỉ có Playwright Node, nên các lệnh này mới thử nhánh “thiếu phụ thuộc → exit 2”.
- `uid build --vector` với `UID_EMBED_MODEL` (sentence-transformers) — chưa chạy.
- `web_capture / state_capture / motion_capture` với trang thật; `import_figma.py` chưa test với token thật.
- Plugin `.claude-plugin/` — định dạng trường `skills` cần kiểm trên Claude Code.
- Example Compose: **đã biên dịch** bằng Compose Multiplatform desktop (`examples/04-clinic-booking-android/compile-check/`, bắt và sửa 1 lỗi import thật); **chưa build Android** vì không tới được Google Maven. Example SwiftUI: **chưa compile** (cần máy Apple/Xcode).
- GitHub Actions — chưa chạy trên GitHub (repo chưa push).

## Stub / giới hạn
- “Semantic search” mặc định = hashing vector, không phải embedding.
- `refs-like` = dHash, không phải CLIP.
- `analyze screenshot`: palette, theme, cột — **không** nhận diện component (`regions: []`).
- `analyze motion`: chỉ đọc metadata bằng ffprobe; không đo easing/duration.
- `check motion`: luật tĩnh CSS, không đo runtime.

## Nội dung
- 239 entity **draft**, do Claude viết. Bản v4 thêm **121 nguồn ngoài đã kiểm link sống** (WAI-ARIA APG, WCAG 2.2 Understanding, W3C tutorials, NN/g, GOV.UK Design System, Material 3, Apple HIG, Microsoft Learn, web.dev, MDN, Baymard, deceptive.design), mỗi nguồn kèm 1 câu tóm tắt bằng lời mình; 62 entity thêm code mẫu (kit, HTML/CSS, hoặc trỏ tới trang golden), 24 component thêm `native_equivalent`. Còn lại (`python tools/content_lint.py -v`): 36 entity chỉ có nguồn "own" (chủ yếu style, industry, vài anti-pattern tự đặt), 32 component/pattern chưa có code. Trạng thái vẫn `draft` vì chỉ người mới được nâng lên `reviewed`. 59 entity mới (navbar, mega menu, footer, popup, section, 7 ngành, 6 anti-pattern) dựa trên bài đã đọc thật (NN/g, Baymard, Smashing, web.dev/Chrome, GOV.UK…), có URL trong `sources` và tóm tắt ở `docs/research/`. Chưa có người duyệt.
- 108 reference: 18 ảnh tự chụp từ demo tự viết, 13 link guideline, 77 **link-only** tới site thật theo ngành (không lưu ảnh, `redistributable: false`). 77 ref này **đã đối chiếu trang chủ thật** (fetch tĩnh, 28/11/2026): 10 xác nhận (q4), 38 một phần (q3), 18 không còn thấy và 11 không truy cập được (q2 hoặc q1, ẩn khỏi `uid refs` mặc định). Chi tiết: `docs/research/ref-verification.md`. Fetch tĩnh không chạy JS/cuộn nên hành vi dính, hover, popup vẫn cần người mở bằng trình duyệt.
- Golden screen và gallery: tên doanh nghiệp, số liệu, địa chỉ là giả định cho ví dụ.
- Visual eval chỉ đo lỗi máy; A/B có/không skill: xem `evals/visual/ab-results.md`.
- Eval do cùng tác giả viết → điểm cao có thiên lệch. Bộ “unseen” 13 câu: 11/13. Đã thêm context menu, stepper, gallery grid; 2 câu unseen vẫn trượt (không chỉnh để khớp eval).
