# 15 · Giao diện sáng / tối / tương phản cao (THM)

File này nói cách làm **hai (hoặc ba) bộ màu chạy song song** mà không lỗi: token, độ cao, ảnh, biểu đồ, focus, form, chuyển theme không nháy, kiểm tra. Luật màu chung ở `03-color.md` (COL-04 contrast, COL-05 dark mode); file này đi vào chi tiết triển khai.

**Số liệu thật.** Trong bộ dữ liệu 225 site đã chụp, 20% dùng nền tối làm mặc định (có lẫn site bị overlay làm tối). Cách các site đổi theme khi người dùng bật chế độ tối của hệ điều hành được đo ở đợt chụp v6 (`docs/dataset/`).

<!-- THEME-DATA -->
**Số đo v6** trên trang chủ của 806 site: 51 site (6%) tự đổi màu khi hệ điều hành ở chế độ tối, 23 (3%) có công tắc theme thấy được, 11 (1%) khai báo `<meta name="color-scheme">` có dark. Phần lớn site thật chưa hỗ trợ chế độ tối, nên làm đúng THM-07 là điểm cộng rõ.
<!-- /THEME-DATA -->

**Mọi preset token của dự án đã được kiểm theo file này:** 11 preset × 3 theme, 1.287 cặp màu, đạt hết (`tools/audit_themes.py`, kết quả ở `docs/research/theme-audit.md`). Mỗi bảng trong `14-color-library.md` có bản sáng và bản tối, cũng đã kiểm.

---

## THM-01 · Theme là một bộ token vai trò, không phải bộ màu thứ hai rải trong code — PHẢI
**Luật.** Component chỉ dùng token vai trò (`color.bg.default`, `color.text.muted`, `color.action.primary`…). Mỗi theme gán giá trị khác cho **cùng tên token**. Không viết `if dark then #fff` trong component, không dùng tên màu (`blue-500`) trong component.
**Vì sao.** Đổi theme chỉ là đổi một lớp biến; thêm theme thứ ba (tương phản cao, theme thương hiệu) không phải sửa component.
**Đúng.**
```css
:root { --color-bg-default: #ffffff; --color-text-default: #1b1b1f; --color-action-primary: #285fbd; }
[data-theme="dark"] { --color-bg-default: #141414; --color-text-default: #e8e8e8; --color-action-primary: #74a4f6; }
.card { background: var(--color-surface-default); color: var(--color-text-default); }
```
**Sai.** `.card { background: white } .dark .card { background: #222 }` lặp lại ở 40 component; một chỗ quên là một chỗ trắng loá giữa trang tối.
**Kiểm.** Tìm mã hex trong CSS component: phải = 0 (ngoài file token).
**Nguồn.** [Material 3 — Color roles](https://m3.material.io/styles/color/roles) · [Fluent 2 — Color](https://fluent2.microsoft.design/color) · [Design Tokens Community Group format](https://www.designtokens.org/tr/drafts/format/)

## THM-02 · Bộ token tối thiểu cho mỗi theme — PHẢI
Mỗi theme phải định nghĩa đủ các vai trò dưới đây. Thiếu một vai trò là nơi màu theme kia rò sang.

| Nhóm | Token |
|---|---|
| Nền | `bg.default`, `bg.subtle`, `bg.inverse` |
| Mặt nổi | `surface.sunken`, `surface.default`, `surface.raised`, `surface.overlay` |
| Chữ | `text.default`, `text.muted`, `text.subtle` (chỉ cho chữ ≥ 18.66px đậm hoặc placeholder), `text.link`, `text.inverse` |
| Viền | `border.subtle`, `border.default` (trang trí), `border.strong` (input, ≥ 3:1) |
| Hành động | `action.primary`, `action.primary-hover`, `action.on-primary`, `action.secondary`, `action.on-secondary`, `action.danger`, `action.on-danger` |
| Trạng thái | `status.{success,warning,danger,info}` + `-bg` + `-text` |
| Khác | `focus.ring`, `overlay.scrim`, `data.1…8` (biểu đồ) |

**Lỗi thật đã gặp trong dự án:** preset chỉ ghi đè màu sáng, engine trộn màu sáng của preset vào theme tối và tương phản cao. Đã sửa: theme khác sáng chỉ nhận màu từ semantic của theme đó và phần ghi đè riêng của preset (`engine/ui_intel/build/tokens_export.py`).

## THM-03 · Nền tối là xám rất tối, chữ là trắng ngà — PHẢI
- Nền `bg.default` tối: OKLab L ≈ 0.18–0.22 (khoảng `#121212`–`#1c1c1e`), có thể pha 1–2% sắc của thương hiệu. Đen `#000` chỉ khi có lý do (màn OLED tiết kiệm pin, app xem video, hướng thiết kế cố ý).
- Chữ chính trên nền tối: L ≈ 0.90–0.94 (`#e6e6e6`–`#ededed`), không trắng tinh, để giảm lóa chữ (halation) nhất là với người loạn thị.
- Chữ phụ trên nền tối vẫn ≥ 4.5:1; đừng hạ xuống xám `#777` "cho dịu".

**Đúng.** Nền `#141414`, chữ `#e8e8e8` (15:1), chữ phụ `#ababab` (8:1).
**Sai.** Nền `#000`, chữ `#fff` (21:1, chói, chữ mảnh nhoè); hoặc nền `#1e1e1e`, chữ phụ `#666` (2.9:1).
**Nguồn.** [Material Design — Dark theme](https://m2.material.io/design/color/dark-theme.html) · [Apple HIG — Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode) · [NN/g — Dark Mode vs. Light Mode: Which Is Better?](https://www.nngroup.com/articles/dark-mode/)

## THM-04 · Độ cao trong theme tối bằng tông nền, không bằng bóng — PHẢI
**Luật.** Theme sáng: mặt nổi tách nền bằng bóng nhẹ + viền mảnh. Theme tối: lớp càng cao càng **sáng hơn** một bậc (sunken < bg < surface < raised < overlay), bóng chỉ còn vai trò phụ.
**Thang gợi ý (OKLab L):** sunken 0.15 · bg 0.19 · surface 0.225 · raised 0.26 · overlay 0.29.
**Sai.** Card tối cùng màu nền, chỉ có `box-shadow: 0 4px 12px rgba(0,0,0,.2)`: trên nền tối gần như vô hình, card trôi.
**Kiểm.** `tools/audit_themes.py` cảnh báo khi thứ tự sáng của sunken → raised bị đảo.
**Nguồn.** [Material Design — Dark theme: elevation](https://m2.material.io/design/color/dark-theme.html#properties) · [Material blog — Tone-based surface color in M3](https://m3.material.io/blog/tone-based-surface-color-m3)

## THM-05 · Màu nhấn đổi theo theme: sáng hơn, nhạt hơn khi tối — PHẢI
- Theme tối dùng tông 200–400 của cùng hue (OKLab L ≈ 0.70–0.80), chroma giảm 20–40% so với bản sáng, rồi kiểm lại contrast.
- Chữ trên nút nhấn ở theme tối thường là **màu tối** (`on-primary` gần màu nền), không phải trắng.
- Không bao giờ dùng màu neon (OKLCH C ≥ 0.20 và L ≥ 0.70) để "nổi trên nền đen" (COL-07).

**Đúng.** Sáng: nút `#285fbd` chữ `#ffffff` (6.1:1). Tối: nút `#74a4f6` chữ `#0f0f0f` (7.7:1), link `#8ab8ff` (9.1:1 trên `#141414`).
**Sai.** Giữ nguyên `#285fbd` trên nền `#141414` (link 3.0:1, không đạt), hoặc đổi sang `#00e5ff` cho "công nghệ".
**Nguồn.** [Material 3 — Color roles](https://m3.material.io/styles/color/roles) · [WCAG 2.2 — 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

## THM-06 · Contrast kiểm riêng cho từng theme, trên từng mặt nền — PHẢI
Một cặp đạt trên `bg.default` chưa chắc đạt trên `surface.raised` hay `bg.subtle`. Kiểm đủ ma trận:

| Tiền cảnh | Trên | Ngưỡng |
|---|---|---|
| `text.default`, `text.muted`, `text.link` | `bg.default`, `bg.subtle`, `surface.default`, `surface.raised`, `surface.overlay` | 4.5:1 (7:1 ở tương phản cao) |
| `border.strong`, `focus.ring` | như trên | 3:1 |
| `action.on-*` | `action.*` và `action.*-hover` | 4.5:1 |
| `status.*-text` | `status.*-bg` | 4.5:1 |
| `status.*` (icon, viền) | `bg.default` | 3:1 |
| nút chính (hoặc viền nút nếu có) | `bg.default` | 3:1 khi nút chỉ được nhận ra bằng hình khối |

**Lỗi thật dự án đã sửa nhờ ma trận này:** preset `brutalist` có nút vàng `#ffd60a` trên nền trắng 1.4:1, nên thêm token `action.primary-border` viền đen; preset `luxe` có màu cảnh báo 2.92:1, đổi sang `#b45309` (4.6:1).
**Kiểm.** `python tools/audit_themes.py` (thoát mã 1 nếu có lỗi; có test trong `tests/test_theme_audit.py`).
**Nguồn.** [WCAG 2.2 — 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · [WCAG 2.2 — 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

## THM-07 · Theo hệ thống mặc định, cho người dùng chọn, không nháy — PHẢI
**Luật.**
1. Mặc định theo `prefers-color-scheme`.
2. Có công tắc 3 trạng thái: **Theo hệ thống · Sáng · Tối** (không chỉ 2 trạng thái, vì người dùng muốn quay về "theo máy").
3. Lưu lựa chọn (localStorage hoặc cookie nếu render phía server).
4. Áp theme **trước khi trang vẽ lần đầu**: script nhỏ chặn trong `<head>` hoặc server render sẵn thuộc tính; không để trang hiện sáng rồi mới chuyển tối (FOUC).
5. Khai báo `color-scheme` để thanh cuộn, ô input, checkbox, nền mặc định của trình duyệt đổi theo.

**Đúng.**
```html
<head>
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#141414" media="(prefers-color-scheme: dark)">
  <script>
    (function () {
      try {
        var t = localStorage.getItem("theme");           // "light" | "dark" | "system" | null
        if (t === "light" || t === "dark") document.documentElement.setAttribute("data-theme", t);
      } catch (e) {}
    })();
  </script>
  <link rel="stylesheet" href="tokens.css">
</head>
```
```css
:root { color-scheme: light; /* token sáng */ }
@media (prefers-color-scheme: dark) { :root:not([data-theme]) { color-scheme: dark; /* token tối */ } }
[data-theme="dark"] { color-scheme: dark; /* token tối */ }
```
Công tắc là nhóm radio hoặc menu có nhãn chữ ("Giao diện: Theo hệ thống / Sáng / Tối"), không chỉ icon mặt trời/mặt trăng. Khi chọn "Theo hệ thống" thì bỏ thuộc tính `data-theme` và lưu `"system"`. Bộ kit có sẵn: `<fieldset data-ui-theme>` với 3 radio, `UIKit.setTheme("system"|"light"|"dark")` (`skill/kit/kit.js`).
**Sai.** Đọc theme trong `useEffect` sau khi render (trang loé trắng 100–300ms); công tắc chỉ là icon không nhãn; quên `color-scheme` nên thanh cuộn và `<select>` vẫn trắng trong theme tối.
**Nguồn.** [MDN — prefers-color-scheme](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme) · [MDN — color-scheme](https://developer.mozilla.org/en-US/docs/Web/CSS/color-scheme) · [MDN — meta theme-color](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/meta/name/theme-color) · [web.dev — prefers-color-scheme: Hello darkness, my old friend](https://web.dev/articles/prefers-color-scheme)

## THM-08 · Chuyển theme không có hiệu ứng toàn trang — NÊN
Đổi theme là thay biến, không cần animation. Nếu muốn mượt, chỉ chuyển `background-color`, `color`, `border-color` ≤ 200ms, và tắt khi `prefers-reduced-motion: reduce`. Không tắt mọi transition rồi bật lại bằng class nếu không cần. Không làm hiệu ứng "vòng tròn lan ra" che nội dung.
**Nguồn.** [MDN — prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion) · `07-motion.md` MOT-04.

## THM-09 · Ảnh, logo, icon, minh hoạ có bản cho từng theme — PHẢI
| Loại | Cách làm |
|---|---|
| Icon | SVG dùng `currentColor`, tự đổi theo chữ |
| Logo | Có bản cho nền tối (thường là bản trắng ngà hoặc một màu); đổi bằng `<picture>` + `media="(prefers-color-scheme: dark)"` hoặc theo `data-theme` |
| Ảnh chụp | Giữ nguyên; nếu ảnh nền trắng (ảnh sản phẩm cắt nền) thì đặt trong khung `surface.raised` bo góc để không thành mảng trắng loá |
| Minh hoạ, sơ đồ | Bản tối riêng, hoặc dùng token màu trong SVG inline |
| Ảnh chụp màn hình sản phẩm | Dùng ảnh chụp theme tương ứng (app tối trên trang tối) |
| Ảnh có chữ trên nền trong suốt | Không dùng; chữ đen trên PNG trong suốt biến mất trên nền tối |

Có thể giảm sáng ảnh nhẹ ở theme tối (`filter: brightness(.9)`) cho ảnh rất sáng; không `invert` ảnh.
**Nguồn.** [web.dev — prefers-color-scheme (mục ảnh và SVG)](https://web.dev/articles/prefers-color-scheme) · [Apple HIG — Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode)

## THM-10 · Biểu đồ và màu dữ liệu có bộ riêng cho theme tối — PHẢI
- `data.1…8` có giá trị riêng cho theme tối: sáng hơn, chroma vừa, mỗi màu ≥ 3:1 với nền biểu đồ (WCAG 1.4.11).
- Lưới trục dùng `border.subtle`, nhãn trục dùng `text.muted`.
- Không dùng màu dữ liệu làm nền vùng lớn trong theme tối.
- Vẫn có cách phân biệt ngoài màu: nhãn trực tiếp, hoa văn, kiểu nét (COL-09, COL-10).
**Nguồn.** [WCAG 2.2 — 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) · `03-color.md` COL-10.

## THM-11 · Focus, viền, form, trạng thái trong theme tối — PHẢI
- **Focus:** vòng focus ≥ 2px, ≥ 3:1 với cả nền và màu thành phần. Màu nhấn tối thường không đủ trên nền tối: dùng tông sáng của nhấn hoặc vòng hai lớp (`outline` sáng + `box-shadow` tối).
- **Viền input:** `border.strong` ≥ 3:1 với nền ở theme tối; viền trang trí `border.default` được phép thấp (≈ 1.3:1) vì không mang thông tin.
- **Nền trạng thái:** `status.*-bg` theme tối là tông rất tối của hue đó, chữ là tông sáng; không dùng đỏ/xanh bão hoà làm nền.
- **Disabled:** giảm contrast có chủ đích nhưng vẫn đọc được; không dùng `opacity: .3` trên nền tối (gần như biến mất).
- **Scrim của modal:** theme tối cần scrim đậm hơn (≈ 60–70% đen) để tách lớp.
**Nguồn.** [WCAG 2.2 — 2.4.7 Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html) · [WCAG 2.2 — 2.4.13 Focus Appearance](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html) · [GOV.UK — Focus states](https://design-system.service.gov.uk/get-started/focus-states/)

## THM-12 · Tương phản cao và forced colors — NÊN
- Theme tương phản cao (`prefers-contrast: more` hoặc người dùng chọn): chữ 7:1, viền input đậm, bỏ nền màu nhạt, bỏ bóng.
- Chế độ màu cưỡng bức của Windows (`forced-colors: active`): trình duyệt thay màu bằng màu hệ thống. Đừng chống lại; đảm bảo nút, ô nhập, focus có **viền** (không chỉ dựa vào nền), icon dùng `currentColor`, dùng `CanvasText`, `ButtonText`, `Highlight` khi cần.
```css
@media (forced-colors: active) {
  .ui-btn { border: 1px solid ButtonText; }
  .ui-badge { border: 1px solid CanvasText; }
}
```
**Nguồn.** [MDN — prefers-contrast](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-contrast) · [MDN — forced-colors](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors) · [WCAG 2.2 — 1.4.6 Contrast (Enhanced)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html)

## THM-13 · Nền tảng native — PHẢI
- **iOS/macOS:** dùng màu ngữ nghĩa của hệ thống (`label`, `secondaryLabel`, `systemBackground`, `secondarySystemBackground`…) hoặc asset màu có biến thể Any/Dark; hỗ trợ cả Increase Contrast.
- **Android:** theme `DayNight` / Material 3 `darkColorScheme`; cân nhắc Dynamic Color nhưng vẫn kiểm contrast màu thương hiệu.
- **Windows:** theo theme hệ thống, Fluent có token cho Light, Dark, High Contrast.
Token của dự án xuất sang SwiftUI, Compose, Flutter kèm cả hai theme (`uid tokens export --to swiftui|compose|flutter`).
**Nguồn.** [Apple HIG — Color (dynamic system colors)](https://developer.apple.com/design/human-interface-guidelines/color) · [Android — Dark theme](https://developer.android.com/develop/ui/views/theming/darktheme) · [Fluent 2 — Color](https://fluent2.microsoft.design/color)

---

## Lỗi hay gặp (đối chiếu nhanh)
| Lỗi | Hậu quả | Sửa theo |
|---|---|---|
| `filter: invert(1)` cả trang | ảnh âm bản, màu thương hiệu sai | THM-01, THM-09 |
| Đen tuyền + trắng tinh | chói, chữ nhoè | THM-03 |
| Card tối chỉ có bóng | card không tách nền | THM-04 |
| Giữ nguyên màu nhấn sáng | link < 4.5:1 | THM-05 |
| Chỉ kiểm chữ trên nền chính | chữ phụ trên card không đạt | THM-06 |
| Đọc theme sau khi render | trang loé trắng | THM-07 |
| Thiếu `color-scheme` | thanh cuộn, select vẫn trắng | THM-07 |
| Logo PNG chữ đen nền trong suốt | logo biến mất | THM-09 |
| Biểu đồ dùng màu theme sáng | series tối chìm vào nền | THM-10 |
| Focus ring màu nhấn tối | không thấy focus | THM-11 |
| Neon/glow để "đẹp trên nền đen" | dơ, chói, "chất AI" | THM-05, COL-07 |

## Kiểm trước khi giao
1. Chụp mỗi màn ở 3 theme (`uid critique page.html` render light/dark; thêm `--themes high-contrast` khi cần).
2. `python tools/audit_themes.py` = 0 lỗi cho token đang dùng.
3. Tải lại trang ở theme tối với mạng chậm: không loé trắng.
4. Bật chế độ tối của hệ điều hành khi đang để "Theo hệ thống": trang đổi theo mà không cần tải lại.
5. Tab qua trang ở theme tối: thấy focus ở mọi điểm.
6. Xem ảnh, logo, biểu đồ, ô input, thanh cuộn ở theme tối.

Ảnh minh họa: `examples/thm-accent-shift.webp` (THM-05), `examples/thm-surfaces.webp` (THM-04, THM-06), `examples/col-dark-mode.webp` (THM-03).
