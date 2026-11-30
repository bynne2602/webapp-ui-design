# Taxonomy

Tất cả giá trị facet nằm trong `taxonomy/*.yaml`; validator từ chối giá trị lạ.

| File | Facet | Ghi chú |
|---|---|---|
| kinds.yaml | kind | prefix, thư mục, schema |
| platforms.yaml | platforms | web, ios, ipados, android, windows, macos, linux, any |
| form-factors.yaml | form_factors | phone, tablet, foldable, desktop, tv, watch, any |
| input-modes.yaml | input_modes | touch, pointer, keyboard, voice, … |
| surfaces.yaml | surfaces | website, web-app, pwa, native-app, desktop-app |
| frameworks.yaml | implementations keys | html-css, react, nextjs, vue, svelte, swiftui, uikit, compose, flutter, react-native, electron, tauri, … |
| industries.yaml | industries | saas, fintech, ecommerce, healthcare, education, … |
| styles.yaml | styles | 12 phong cách + alias (glass → glassmorphism) |
| states.yaml | states | default, hover, focus-visible, pressed, disabled, loading, … |
| motion-subtypes.yaml | subtype | principle, easing, duration, transition, micro-interaction, effect |
| themes.yaml | themes | light, dark, high-contrast (+ density) |
| licenses.yaml | license | redistributable? blocks_build? |
| tags.yaml | tags | sinh tự động; tag mới → cảnh báo (strict → lỗi) |
| synonyms.yaml | — | nhóm từ đồng nghĩa (Anh/Việt) → ID ưu tiên khi tìm |

Tìm kiếm bỏ dấu tiếng Việt (`fold`): “điều hướng” = “dieu huong”.
Thêm synonym khi eval cho thấy truy vấn thật bị trượt — đừng thêm để “ăn gian” eval.
