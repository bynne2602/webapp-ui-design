# Workflow: responsive-adapt — phone · tablet · foldable · desktop

**Input:** layout ở một kích thước · **Engine:** `uid show <lay.id> --form-factor <ff>`, `check responsive` · **Output:** breakpoint, bố cục từng mốc, code CSS/layout

**Luật:** `rules/16-responsive.md` (RSP-01…13; bảng đổi bố cục từng component ở RSP-05) · số đo site thật ở cùng file và `rules/18-component-library.md`.

## Bước

1. **Breakpoint theo nội dung**, khởi điểm token `breakpoint.*` (sm 640, md 768, lg 1024, xl 1280). Đổi khi nội dung gãy, không theo thiết bị cụ thể.
2. `uid show <lay.id> --form-factor phone|tablet|desktop` → `regions` và overrides từng form factor.
3. **Quy tắc chuyển:**
   - Điều hướng: phone `cmp.tab-bar` → tablet `cmp.navigation-rail` → desktop `cmp.sidebar`.
   - List-detail: phone push (`mot.screen-push`) → tablet/desktop `lay.master-detail` / `cmp.split-view` (`lay.tablet-split`).
   - Bảng: desktop `cmp.data-table` → phone `cmp.list` với 2–3 trường chính.
   - Modal: phone `cmp.sheet` → desktop `cmp.dialog`.
   - Grid: 4 → 8 → 12 cột (`fnd.grid-12-col`), gutter `space.4` → `space.6`.
4. **Không kéo giãn:** tablet không phải phone to (`anti.stretched-phone-layout`). Đặt `size.container.*` max-width cho chữ (60–75 ký tự).
5. **Foldable:** tránh nội dung chính nằm trên nếp gấp; dùng 2 pane khi mở.
6. **Input:** desktop thêm hover + phím tắt; touch giữ target ≥ 44/48 (`a11y.target-size`).
7. **Ảnh:** `srcset`/`sizes`, tỷ lệ cố định để tránh CLS (`anti.layout-shift-on-load`).
8. **Kiểm:** `$S check responsive <url> --viewports 390x844,768x1024,1024x768,1280x800` — không tràn ngang, không chữ < 14px.

## Code gợi ý
Container queries cho component (`@container`), media query cho layout trang. `clamp()` cho cỡ chữ display.
