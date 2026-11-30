# 16 · Responsive: phone, tablet, desktop (RSP)

Responsive không phải "co cho vừa". Mỗi khoảng màn có cách cầm, khoảng cách nhìn, kiểu nhập (ngón tay, chuột, bàn phím) và việc người dùng làm khác nhau, nên bố cục phải **đổi cấu trúc**, không chỉ đổi kích thước. Lưới cột cơ bản ở `04-grid-spacing-elevation.md` GRD-02; file này đi vào cách từng phần đổi bố cục.

<!-- RESPONSIVE-DATA -->
## Số đo từ site thật

Đo trên trang chủ của 805 site ở 3 khung (`component_capture.py`).

| Chỉ số | Desktop 1440 | Tablet 820 | Phone 390 |
|---|---|---|---|
| Cỡ chữ thân (trung vị, px) | 16 | 16 | 16 |
| Cỡ H1 (trung vị, px) | 48 | 40 | 32 |
| Độ dài dòng (trung vị, ký tự) | 43 | 42 | 37 |
| max-width container khai báo (trung vị, px) | 1280 | 1200 | 1240 |
| Menu thu gọn (hamburger) | 17% | 42% | 44% |
| Có cuộn ngang (lỗi) | 2% | 3% | 3% |
| Có vùng chạm < 24px trong 3 màn đầu | 86% | 87% | 83% |
| Dùng chữ co giãn (clamp/vw) | 85% | 86% | 86% |
| Dùng container query | 59% | 62% | 61% |

Cách đọc: *max-width container* là giá trị khai báo trong CSS nên ở phone vẫn lớn hơn màn hình (container co theo 100%). *Chữ co giãn* và *container query* tính khi stylesheet của trang có `clamp()`/`vw` cho cỡ chữ hoặc có luật `@container`, kể cả CSS do framework sinh ra, nên là tỷ lệ **có dùng**, không phải tỷ lệ dùng đúng. Vùng chạm < 24px đếm mọi link/nút nhỏ, kể cả link chữ trong đoạn văn (WCAG 2.5.8 miễn trừ trường hợp này), nên con số cao hơn lỗi thật.
<!-- /RESPONSIVE-DATA -->

---

## RSP-01 · Thiết kế từ màn nhỏ, breakpoint theo nội dung — PHẢI
**Luật.** Viết CSS cho màn nhỏ nhất trước (`min-width` tăng dần). Dùng ít breakpoint, đặt ở chỗ bố cục bắt đầu vỡ. Khung tham chiếu (theo window size class của Material 3):

| Lớp | Bề rộng | Bố cục điển hình | Điều hướng |
|---|---|---|---|
| compact | < 600 | 1 cột | thanh tab dưới (app) hoặc menu thu gọn (web), tối đa 5 mục |
| medium | 600–839 | 1–2 cột, list–detail xếp chồng | navigation rail hoặc tab dưới |
| expanded | 840–1199 | 2 cột, list–detail cạnh nhau | rail hoặc sidebar thu gọn |
| large | 1200–1599 | 2–3 vùng | sidebar hoặc menu ngang đầy đủ |
| extra-large | ≥ 1600 | giới hạn bề rộng nội dung, thêm cột phụ | như large |

**Sai.** Breakpoint theo tên máy (`iphone-14`, `ipad-pro`); 9 breakpoint khác nhau cho từng component.
**Nguồn.** [Android Developers — Support different display sizes (window size classes)](https://developer.android.com/develop/ui/compose/layouts/adaptive/support-different-display-sizes) · [web.dev — Learn Responsive Design: Media queries](https://web.dev/learn/design/media-queries) · [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout)

## RSP-02 · Không vỡ khi 320px và khi phóng to 200–400% — PHẢI
- Nội dung đọc được ở bề rộng 320 CSS px mà **không cuộn ngang** (trừ bảng dữ liệu, bản đồ, biểu đồ cần 2 chiều) (WCAG 1.4.10).
- Phóng chữ 200% không mất nội dung hay chức năng (WCAG 1.4.4); không khoá zoom (`user-scalable=no`, `maximum-scale=1` là lỗi).
- Cho phép giãn dòng/chữ/đoạn theo WCAG 1.4.12 mà không cắt chữ: không đặt `height` cố định cho khối chữ.

**Kiểm.** Kéo cửa sổ về 320px; Ctrl + đến 400% trên desktop 1280px. Thanh cuộn ngang xuất hiện là lỗi.
**Nguồn.** [WCAG 2.2 — 1.4.10 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) · [WCAG 2.2 — 1.4.4 Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) · [WCAG 2.2 — 1.4.12 Text Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)

## RSP-03 · Chữ và khoảng cách co giãn có chặn trên, chặn dưới — NÊN
- Chữ thân ≥ 16px ở mọi khoảng màn (tiếng Việt nên 16–18px), không co theo `vw` thuần.
- Tiêu đề co giãn bằng `clamp(min, preferred, max)` với phần `rem` để vẫn phóng theo cài đặt cỡ chữ của người dùng.
- Khoảng cách section co giãn theo cùng cách (ví dụ 48 → 96px).
```css
:root {
  --fs-h1: clamp(2rem, 1.2rem + 3.2vw, 3.75rem);     /* 32 → 60px */
  --fs-h2: clamp(1.5rem, 1.1rem + 1.6vw, 2.25rem);   /* 24 → 36px */
  --space-section: clamp(3rem, 2rem + 4vw, 6rem);    /* 48 → 96px */
}
```
**Sai.** `font-size: 5vw` (phone 19px, màn 2560 thành 128px, không phóng theo cài đặt); tiêu đề 60px giữ nguyên trên phone làm mỗi dòng 1–2 chữ.
**Nguồn.** [MDN — clamp()](https://developer.mozilla.org/en-US/docs/Web/CSS/clamp) · [web.dev — Learn Responsive Design: Typography](https://web.dev/learn/design/typography) · [Utopia — Fluid type and space](https://utopia.fyi/) · `02-typography.md` TYP-01, TYP-08.

## RSP-04 · Giới hạn bề rộng đọc và container — PHẢI
Khối chữ đọc ≤ ~75 ký tự mỗi dòng (≈ 680–760px). Container trang 1200–1320px, giữa màn; nền có thể tràn hết bề rộng nhưng nội dung thì không. Trên màn rất rộng, thêm khoảng trống hoặc cột phụ, không kéo dài dòng chữ.
**Nguồn.** [Baymard — Readability: The Optimal Line Length](https://baymard.com/research-articles/line-length-readability) · [GOV.UK — Layout](https://design-system.service.gov.uk/styles/layout/) · `02-typography.md` TYP-03.

## RSP-05 · Từng component đổi bố cục thế nào — PHẢI
Bảng chuẩn dưới đây là cách làm mặc định. Có lý do khác thì ghi trong Brief.

| Component | Desktop (≥ 1200) | Tablet (600–1199) | Phone (< 600) |
|---|---|---|---|
| **Navbar web** | logo + 4–7 link + 1 nút chính | link quan trọng + "Thêm"; hoặc menu thu gọn | logo + nút chính + nút menu có nhãn; menu mở thành tấm phủ toàn màn, mục to ≥ 44px |
| **Điều hướng app** | sidebar hoặc menu ngang | navigation rail (icon + nhãn) | thanh tab dưới 3–5 mục có nhãn chữ; không dùng hamburger cho mục chính |
| **Hero** | 2 cột: chữ \| ảnh/demo | 2 cột hẹp hoặc xếp chồng | xếp chồng: tiêu đề → mô tả → nút → ảnh; ảnh không đẩy nút xuống dưới màn đầu |
| **Lưới card** | 3–4 cột | 2–3 cột | 1 cột, hoặc cuộn ngang có mép card sau ló ra (chỉ cho nội dung phụ) |
| **Bảng dữ liệu** | bảng đầy đủ, header dính | ẩn cột phụ, có nút "Hiện cột" | mỗi dòng thành thẻ (nhãn: giá trị); hoặc cuộn ngang với cột đầu dính; không thu nhỏ chữ |
| **Form** | 2 cột cho trường ngắn liên quan (họ/tên, ngày/giờ) | 1–2 cột | 1 cột, nhãn trên ô, bàn phím đúng loại (`inputmode`, `type=email/tel`), nút gửi rộng hết |
| **Bảng giá** | các gói cạnh nhau, gói gợi ý nổi bật | 2 cột hoặc cuộn ngang | xếp chồng, gói gợi ý đầu tiên; hoặc tab chọn gói; bảng so sánh tính năng thành accordion |
| **Bộ lọc** | cột trái cố định | ngăn kéo bên | nút "Lọc (3)" mở bottom sheet, có nút "Áp dụng" và "Xoá lọc" |
| **Tabs** | tab ngang đủ chữ | tab ngang cuộn được | tab cuộn ngang có dấu hiệu còn nữa; > 5 tab thì đổi sang select |
| **Modal** | hộp giữa màn ≤ 600px | như desktop | toàn màn hoặc bottom sheet; nút đóng và nút chính luôn thấy |
| **Footer** | 4–5 cột link | 2–3 cột | các nhóm link thành accordion; thông tin pháp lý và liên hệ luôn mở |
| **Sidebar app** | mở rộng 240–280px | rail 72–80px | ngăn kéo hoặc chuyển nội dung vào tab dưới |
| **Biểu đồ** | đầy đủ, chú thích bên | chú thích dưới | rút gọn trục, ít nhãn, cho chạm để xem số; hoặc thay bằng số + sparkline |
| **CTA chính** | trong hero và cuối trang | như desktop | có thể thêm thanh CTA dính đáy khi cuộn qua hero (không che nội dung, có vùng an toàn) |

**Nguồn.** [Material 3 — Navigation](https://m3.material.io/components/navigation-bar/guidelines) · [NN/g — Hamburger Menus and Hidden Navigation Hurt UX Metrics](https://www.nngroup.com/articles/hamburger-menus/) · [NN/g — Mobile Tables](https://www.nngroup.com/articles/mobile-tables/) · [Apple HIG — Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars) · `06-components-patterns.md`.

## RSP-06 · Chạm và chuột là hai kiểu nhập khác nhau — PHẢI
- Dùng `@media (hover: hover) and (pointer: fine)` cho hiệu ứng hover; không dựa vào kích thước màn để đoán (laptop có màn cảm ứng, iPad có chuột).
- Mọi thứ hover hiện ra (menu con, nút sửa trên dòng, tooltip) phải có cách mở bằng chạm và bàn phím.
- Vùng chạm ≥ 24×24px (WCAG 2.5.8), khuyến nghị 44pt (iOS) / 48dp (Android); khoảng cách giữa hai vùng chạm ≥ 8px.
- Không yêu cầu cử chỉ phức tạp (vuốt hai ngón, kéo) mà không có cách bấm thay thế (WCAG 2.5.1, 2.5.7).
```css
.row-actions { opacity: 1; }
@media (hover: hover) and (pointer: fine) {
  .row-actions { opacity: 0; }
  .row:hover .row-actions, .row:focus-within .row-actions { opacity: 1; }
}
```
**Nguồn.** [MDN — @media pointer](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/pointer) · [MDN — @media hover](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/hover) · [WCAG 2.2 — 2.5.8 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) · [WCAG 2.2 — 2.5.7 Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)

## RSP-07 · Vùng ngón cái và thanh dưới trên phone — NÊN
Trên phone, hành động chính đặt ở nửa dưới màn hoặc thanh dưới; hành động phá huỷ để xa vùng ngón cái. Thanh dưới, bottom sheet, nút nổi phải tránh vùng an toàn (thanh home, tai thỏ) bằng `env(safe-area-inset-*)` và không che nội dung cuối trang.
```css
.bottom-bar { padding-bottom: calc(var(--space-2) + env(safe-area-inset-bottom)); }
main { padding-bottom: calc(64px + env(safe-area-inset-bottom)); }   /* chừa chỗ cho thanh dưới */
```
Chi tiết hành vi cầm máy: `17-user-behavior.md` BHV-06.
**Nguồn.** [MDN — env()](https://developer.mozilla.org/en-US/docs/Web/CSS/env) · [Apple HIG — Layout (safe areas)](https://developer.apple.com/design/human-interface-guidelines/layout)

## RSP-08 · Chiều cao màn trên phone: dùng đơn vị viewport động — PHẢI
`100vh` trên trình duyệt phone tính cả phần bị thanh địa chỉ che, nên khối "full màn" bị cắt đáy. Dùng `100svh` (nhỏ nhất) cho hero, `100dvh` cho màn hình toàn trang có thanh công cụ, có `100vh` làm dự phòng. Khi bàn phím ảo mở, ô đang nhập và nút gửi vẫn phải thấy (dùng `visualViewport` nếu có thanh dính đáy).
**Nguồn.** [MDN — CSS length: viewport units (svh, lvh, dvh)](https://developer.mozilla.org/en-US/docs/Web/CSS/length) · [web.dev — The large, small, and dynamic viewport units](https://web.dev/blog/viewport-units)

## RSP-09 · Ảnh responsive và chỉ đạo khung hình — PHẢI
- `srcset` + `sizes` để phone không tải ảnh 2400px; `width`/`height` hoặc `aspect-ratio` để không nhảy bố cục (CLS).
- Ảnh hero: `<picture>` với ảnh cắt dọc cho phone (art direction) khi ảnh ngang cắt mất chủ thể.
- Ảnh LCP không lazy-load; ảnh dưới màn đầu `loading="lazy"`.
```html
<picture>
  <source media="(max-width: 599px)" srcset="hero-portrait-800.avif 800w, hero-portrait-1200.avif 1200w" sizes="100vw">
  <img src="hero-1600.jpg" srcset="hero-1200.jpg 1200w, hero-1600.jpg 1600w, hero-2400.jpg 2400w"
       sizes="(min-width: 1200px) 50vw, 100vw" width="1600" height="1000" alt="…" fetchpriority="high">
</picture>
```
**Nguồn.** [web.dev — Learn Responsive Design: Responsive images](https://web.dev/learn/design/responsive-images) · [web.dev — Optimize Cumulative Layout Shift](https://web.dev/articles/optimize-cls) · [web.dev — Optimize Largest Contentful Paint](https://web.dev/articles/optimize-lcp)

## RSP-10 · Component tự thích ứng theo chỗ chứa — NÊN
Component dùng ở nhiều nơi (card trong sidebar và trong lưới chính) nên dựa vào **container query** thay vì media query của màn.
```css
.card-wrap { container-type: inline-size; }
.card { display: grid; gap: var(--space-3); }
@container (min-width: 420px) { .card { grid-template-columns: 160px 1fr; } }
```
**Nguồn.** [MDN — CSS container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) · [web.dev — Learn Responsive Design: Macro layouts](https://web.dev/learn/design/macro-layouts)

## RSP-11 · Tablet, xoay ngang, màn gập là trường hợp riêng — NÊN
- Tablet dọc không phải phone to: dùng 2 cột, rail, list–detail.
- Phone xoay ngang: chiều cao chỉ ~360px, header dính và thanh dưới phải gọn lại; không khoá hướng màn (WCAG 1.3.4) trừ khi bắt buộc.
- Màn gập: tránh đặt nội dung quan trọng ngay đường gập; dùng list–detail hai nửa.
**Nguồn.** [WCAG 2.2 — 1.3.4 Orientation](https://www.w3.org/WAI/WCAG22/Understanding/orientation.html) · [Android — Support different display sizes](https://developer.android.com/develop/ui/compose/layouts/adaptive/support-different-display-sizes)

## RSP-12 · Hiệu năng trên phone là một phần của responsive — PHẢI
Phone yếu và mạng chậm hơn: LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1 (ngưỡng "tốt" của Core Web Vitals). Không tải video nền, thư viện animation lớn, font nhiều weight chỉ để trang trí trên phone.
**Nguồn.** [web.dev — Web Vitals](https://web.dev/articles/vitals) · `05-ux-laws.md` UX-07.

## RSP-13 · Ma trận kiểm trước khi giao — PHẢI
| Bề rộng | Đại diện | Kiểm |
|---|---|---|
| 320 | phone nhỏ, zoom 400% | không cuộn ngang, nút không tràn |
| 360 / 390 / 414 | Android phổ biến, iPhone | màn đầu có tiêu đề + nút chính; thanh dưới tránh vùng an toàn |
| 768 / 820 | tablet dọc | 2 cột hợp lý, không phải phone phóng to |
| 1024 | tablet ngang, laptop nhỏ | menu không xuống 2 dòng |
| 1280 / 1440 | laptop, desktop | container giới hạn, dòng chữ ≤ 75 ký tự |
| 1920+ | màn rộng | không kéo dãn, khoảng trắng cân |

Cộng thêm: phóng chữ 200%, xoay ngang phone, bàn phím ảo mở, chuột trên tablet, chạm trên laptop. `uid critique page.html` render sẵn phone/desktop × sáng/tối.

Ảnh minh họa: `examples/rsp-table-reflow.webp`, `examples/rsp-phone-nav.webp` (RSP-05, RSP-07).
