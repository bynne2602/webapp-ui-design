# Changelog

Theo [Keep a Changelog](https://keepachangelog.com/). 4 dòng phiên bản độc lập:
**engine** (`ui_intel.__version__`), **schema** (`SCHEMA_VERSION`, chi tiết `schemas/CHANGELOG.md`), **dataset** (số entity/ngày build, `uid version`), **skill** (`skill/SKILL.md`).

## [phân phối 3.1.0] — 2026-11-30
- Cài nhanh: Claude Code plugin (`/plugin marketplace add bynne2602/webapp-ui-design`), `npx github:bynne2602/webapp-ui-design init [--global]`, pip từ repo. README viết lại theo hướng skill.
- Gói PyPI `webapp-ui-design` 3.1.0 kèm sẵn skill và dữ liệu (`tools/build_pypi.py`), lệnh mới `uid install-skill` (`init`) với `--global`. Hướng dẫn đăng: `docs/publishing.md`.
- `init --global` cài vào `~/.claude/skills` và `~/.agents/skills`; chạy qua npx thì dữ liệu chép ra `~/.webapp-ui-design`. Engine `uid` tự tìm dữ liệu ở đó.

## [dataset component v6 2026.11.30] — 2026-11-30
- 1.062 site / 32 ngành (298 VN): 806 ok, 198 robots.txt chặn, 47 lỗi HTTP, 11 lỗi script.
- 92.465 mẫu component thuộc 26 loại, 43.598 mẫu khác nhau. 19 loại có từ 500 mẫu khác nhau trở lên. 7 loại chưa đủ: accordion 204, sidebar 65, ô tìm kiếm 140, modal 361, thanh dưới 361, cookie 401, bảng 457. Không độn mẫu giả.
- `docs/dataset/components/*.csv` + `summary.json`; số đo responsive 3 khung (RSP) và tỷ lệ hỗ trợ chế độ tối (THM) đưa vào luật 15, 16.

## [skill 3.1.0] — 2026-11-29
- 4 file luật mới: `15-theming-dark-light.md` (THM-01…13: vai trò token, nền tối không đen tuyền, nâng cấp bằng tông, đổi sắc nhấn, ma trận contrast, nút 3 trạng thái không nháy, high contrast/forced-colors), `16-responsive.md` (RSP-01…13: size class, reflow 320px, bảng đổi bố cục 14 component, vùng ngón cái, svh/dvh, container query, Core Web Vitals, ma trận test), `17-user-behavior.md` (BHV-01…14: đọc lướt, sự chú ý, mùi thông tin, quyết định, cách cầm máy, niềm tin, form, chờ, mô hình tư duy, lỗi, dark pattern, người dùng Việt, phương pháp nghiên cứu), `18-component-library.md` (thư viện component đo từ site thật).
- 4 ảnh đúng/sai mới (22 ảnh). Checklist review thêm mục THM/RSP/BHV; reflow 320px là mục [CHẶN].
- Kit: `UIKit.setTheme`, nhóm radio `[data-ui-theme]` sáng/tối/theo hệ thống, lưu lựa chọn.
- Catalog: 236 entity lên `reviewed`, 3 entity `stable` (≥ 2 nguồn và ≥ 2 cách làm).

## [engine 0.2.1] — 2026-11-29
- Sửa lỗi xuất token: màu sáng của preset rò sang theme tối và high-contrast (39 cặp hỏng). Sửa viền nút `brutalist` (1.4:1) và màu cảnh báo `luxe` (2.92:1).
- `tools/audit_themes.py`: kiểm mọi preset × theme trên mọi bề mặt (chữ, link, viền, focus, chữ trên nút, trạng thái, inverse) và luật nền tối. 1287/1287 cặp đạt, có test.

## [skill 3.0.0] — 2026-11-29
- Skill thành **bộ quy chuẩn** đọc trực tiếp, không cần chạy lệnh: `skill/rules/` gồm 14 file luật có mã (VIS, TYP, COL, GRD, UX, CMP, MOT, A11Y, CNT, AI, DS, IND, PAL), mỗi luật có lý do, ví dụ đúng/sai và nguồn. 18 ảnh đúng/sai trong `skill/rules/examples/`.
- Nguyên tắc đồ họa (Gestalt, phân cấp, căn lề, cân bằng, tỷ lệ), typography (thang 1.25, tiếng Việt), màu (WCAG 2.2 + APCA, dark mode, giới hạn gradient/neon), lưới/spacing/elevation, 10 heuristic Nielsen và các luật UX, component/pattern, chuyển động, đủ 55 tiêu chí WCAG 2.2 A/AA, nội dung, 20 dấu hiệu "chất AI", checklist có trọng số, quy đổi Material 3 / HIG / Fluent 2 / GOV.UK.
- 32 ngành (`13-industries.md`) với site tham khảo đã chụp thật (có site Việt Nam), số đo và bài học từ ghi chú bằng mắt.
- Kho màu (`14-color-library.md`) dựng lại từ số đo site thật: chỉ nhóm ≥ 3 site, chroma nhấn ≤ 0.16, nền tối không đen tuyền, đạt AA.
- Preset `dark-tech` đổi sang xanh ngọc bão hoà vừa; `sty.aurora-gradient`, `sty.glassmorphism` ghi rõ giới hạn COL-06/COL-07.

## [dataset site thật 2026.11.29] — 2026-11-29
- Danh sách 279 site / 32 ngành (79 site VN, bỏ 5 URL trùng). Chụp được 225; 40 bị robots.txt chặn nên không chụp, 14 lỗi HTTP/mạng. Ảnh chỉ để nghiên cứu nội bộ, không phát hành.
- `docs/dataset/sites.csv` (số đo), `summary.md`, `visual-notes.jsonl` (ghi chú bố cục từng site). Công cụ: `pipeline/collect/dataset_capture.py`, `check_links.py`, `tools/build_color_library.py`, `tools/build_industries.py`, `tools/build_rule_examples.py`.

## [dataset 2026.11.28-v4] — 2026-11-28
- Đối chiếu 77 reference link-only với trang thật: 10 xác nhận (q4), 38 một phần (q3), 29 hạ xuống q2/q1 (không còn thấy hoặc không truy cập được). `docs/research/ref-verification.md`.
- +121 nguồn ngoài đã kiểm link (W3C/WCAG/APG, NN/g, GOV.UK, Material 3, Apple HIG, Microsoft Learn, web.dev, MDN, Baymard, deceptive.design), mỗi nguồn có tóm tắt bằng lời mình.
- +62 code mẫu (framework mới `kit` trong taxonomy), +24 `native_equivalent`.
- `tools/content_lint.py`: liệt kê entity còn mỏng (nguồn chỉ own, thiếu code…).
- Example Compose biên dịch được (`compile-check/`), sửa thiếu import `rememberSaveable`.
- A/B có/không skill, chấm mù: `evals/visual/ab-results.md`.

## [engine 0.2.0] — 2026-11-28
- `uid render` (phone/tablet/desktop × light/dark/high-contrast), `uid critique` (điểm /100 + danh sách sửa + rubric tự nhìn), `uid check polish`.
- `data-uid-ignore` để bỏ một luật trên trang trưng bày.
- `evals/run.py --suite visual` + `evals/visual/judge.md`.

## [dataset 2026.11.28-v3] — 2026-11-28
- 239 entity (+59): 17 component (navbar, mega-menu, dropdown/context menu, footer, stepper, TOC, back-to-top, button group, sticky CTA bar, announcement bar, coachmark, chip, lightbox, before-after, cookie consent, slide-in), 10 biến thể nút (gồm balloon), 23 section, 5 pattern popup/sticky/form, 7 ngành, 6 anti-pattern "chất AI"/popup.
- 108 reference (+77 link-only theo 8 ngành), 14 collection. Nghiên cứu nguồn: `docs/research/`.
- 6 preset token mới: editorial, warm-commerce, dark-tech, playful, clinical, luxe.

## [skill 2.1.0] — 2026-11-28
- Bộ kit `skill/kit/` (CSS + JS + 33 icon), `references/design-directions.md`, `vietnamese-content.md`, `visual-rubric.md`; vòng kiểm critique bắt buộc trước khi trả kết quả.
- `examples/06-kit-gallery`, `examples/golden/` (8 trang theo ngành).

## [engine 0.1.0] — 2026-11-28
- CLI `uid`: build, validate, search, show, related, refs, refs-like, list, analyze, brief, tokens, check, media, new, sync-skill, stats, version.
- Tìm kiếm lai FTS5/BM25 + facet + synonym (+ hashing vector tuỳ chọn); resolve 5 lớp override.
- Export token css, tailwind v3/v4, swiftui, compose, flutter, figma, json; sinh preset từ màu brand.
- Kiểm: contrast, 12 luật UX tĩnh, motion CSS, (Playwright) a11y/responsive/target-size.

## [schema 2.0.0] — 2026-11-28
- 12 kind + reference, annotation, token, eval-case. ID có prefix; `platform_overrides` lồng `form_factors`.

## [dataset 2026.11.28] — 2026-11-28
- 180 entity (draft), 31 reference, 4 preset token, 2 collection.

## [skill 2.0.0] — 2026-11-28
- Thay skill 1 file đời đầu bằng SKILL.md tra cứu + 15 workflow + 8 cheatsheet + 2 prompt; adapter cho 8 đích.
