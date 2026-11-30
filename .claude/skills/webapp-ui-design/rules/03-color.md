# 03 · Màu (COL)

Màu trong UI trước hết là **thông tin** (cái gì bấm được, trạng thái gì, đang ở đâu), sau đó mới là cảm xúc thương hiệu. Một bảng màu tốt thường **ít màu**, nhiều sắc độ của trung tính, và một màu nhấn dùng tiết kiệm.

---

## COL-01 · Tỷ lệ 60-30-10 (quy ước) — NÊN
**Luật.** Phân bổ diện tích: ~60% màu nền/trung tính chủ đạo, ~30% màu phụ (surface, khối nền phụ, chữ), ~10% màu nhấn (CTA, link, trạng thái chọn). Trong UI sản phẩm, phần nhấn thường còn **ít hơn 10%** (3–8%).
**Đây là quy ước** của thiết kế nội thất và đồ họa, không phải chuẩn đo lường; dùng để kiểm "màu nhấn có đang tràn lan không".
**Đúng.** Nền trắng/xám rất nhạt, card trắng, chữ xám đậm, chỉ nút chính và link dùng màu brand.
**Sai.** Header brand, sidebar brand, nút brand, icon brand, viền brand — màu nhấn chiếm 40% nên không còn gì là "nhấn".
**Kiểm.** Ước diện tích màu nhấn trên ảnh chụp desktop: > 15% là quá tay (trừ hero/banner có chủ đích).
**Nguồn.** [freeCodeCamp — The 60-30-10 Rule in Design](https://www.freecodecamp.org/news/the-60-30-10-rule-in-design/) · [Vision Australia — Accessible colour palettes & the 60-30-10 rule](https://visionaustralia.org/business-consulting/digital-access/Creating-accessible-digital-colour-palettes-60-30-10-design-rule)

## COL-02 · Chọn kiểu phối màu theo mục đích — NÊN
| Kiểu | Cách lấy | Hợp với | Rủi ro |
|---|---|---|---|
| Đơn sắc (monochromatic) | 1 hue, nhiều độ sáng | SaaS, công cụ, dashboard, ngân hàng | đơn điệu nếu thiếu tương phản sáng–tối |
| Tương đồng (analogous) | 2–3 hue kề nhau (≤ 30–60°) | thương hiệu ấm/thiên nhiên, wellness, thực phẩm | dễ thiếu điểm nhấn |
| Bổ túc (complementary) | 2 hue đối diện | 1 màu chính + 1 màu nhấn cho CTA/badge | đặt 2 màu bão hoà sát nhau gây "rung" |
| Bổ túc tách (split-complementary) | 1 hue + 2 hue cạnh màu đối diện | marketing cần sinh động nhưng an toàn | cần một màu thống trị |
| Bộ ba (triadic) | 3 hue cách 120° | giáo dục trẻ em, giải trí | rất dễ loè loẹt; chỉ 1 màu ở độ bão hoà cao |
**Luật.** Bất kể kiểu nào: **một** màu thống trị, các màu khác giảm bão hoà hoặc giảm diện tích. Trung tính (xám) nên pha nhẹ hue của màu chính (xám ấm/xám lạnh) để thống nhất.
**Nguồn.** [Adobe — Colour wheel & colour harmonies](https://www.adobe.com/uk/creativecloud/design/discover/color-wheel.html) · [Adobe — Complementary colours](https://www.adobe.com/uk/creativecloud/design/discover/complementary-colors.html)

## COL-03 · Màu theo vai trò, không theo tên — PHẢI
**Luật.** Component chỉ dùng **token vai trò**: nền (`bg`), mặt (`surface` nhiều cấp), chữ (`text.default/muted/subtle/inverse`), viền (`border.subtle/default/strong`), nhấn (`action.primary` + `on-primary`), trạng thái (`status.success/warning/danger/info` + `-bg`, `-text`), focus (`focus.ring`), lớp phủ (`overlay.scrim`). Mỗi vai trò có cặp "chữ trên nó" đi kèm và đã kiểm contrast.
**Trạng thái.** Đỏ = lỗi/xoá/nguy hiểm, vàng/cam = cảnh báo, xanh lá = thành công, xanh dương = thông tin. Không dùng đỏ làm màu brand cho nút chính nếu sản phẩm còn có hành động xoá (dễ nhầm). Luôn kèm icon + chữ (xem `COL-09`).
**Sai.** `color: #2563eb` viết thẳng trong component; dùng `danger` cho badge "Mới".
**Nguồn.** [Material 3 — Color roles](https://m3.material.io/styles/color/roles) · [Fluent 2 — Color](https://fluent2.microsoft.design/color) · `references/color-roles.md`

## COL-04 · Contrast theo WCAG 2.2, tham khảo APCA — PHẢI
**Luật (WCAG 2.2 AA).**
- Chữ thường: ≥ **4.5:1**. Chữ lớn (≥ 24px thường hoặc ≥ 18.66px đậm): ≥ **3:1**.
- Thành phần UI và đồ họa cần để hiểu (viền input, icon chức năng, vạch biểu đồ, vòng focus): ≥ **3:1** với màu kề.
- Chữ placeholder và chữ disabled: placeholder vẫn cần 4.5:1 nếu là thông tin; disabled được miễn nhưng vẫn nên đọc được (~3:1).
- Chữ trên ảnh: thêm lớp phủ/nền để đạt contrast ở **mọi** vùng chữ đè lên.
**APCA** (thuật toán đề xuất cho WCAG 3, chưa phải chuẩn) tính theo độ sáng cảm nhận và cỡ/độ đậm chữ; hữu ích để phát hiện chữ mảnh trên nền tối "đạt 4.5 mà vẫn khó đọc". Tham khảo: body ~Lc 75+, chữ phụ ~Lc 60+, tiêu đề lớn ~Lc 45+. Khi hai chuẩn mâu thuẫn, **WCAG 2.2 là sàn bắt buộc**.
**Nguồn.** [WCAG 2.2 — 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · [WCAG 2.2 — 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) · [APCA — giới thiệu (Myndex)](https://github.com/Myndex/apca-introduction) · [web.dev — Color and contrast accessibility](https://web.dev/articles/color-and-contrast-accessibility)

## COL-05 · Dark mode là một bảng màu riêng, không phải đảo màu — PHẢI
**Luật.**
1. Nền **không phải đen tuyệt đối** cho đọc lâu: dùng xám rất tối (L* ~ 8–12, ví dụ `#121212`–`#17181c`); đen thuần chỉ khi cần tiết kiệm pin OLED hoặc hướng thiết kế yêu cầu.
2. **Độ cao = sáng hơn**: surface nổi càng cao càng sáng một bậc (thay vì đổ bóng, vì bóng khó thấy trên nền tối).
3. Màu brand/nhấn **giảm bão hoà, tăng độ sáng** 1–2 bậc (tông 200–300 thay vì 600) để không chói và vẫn đạt contrast.
4. Chữ chính không trắng tinh 100% trên đen tinh — dùng ~87–92% sáng để giảm lóa (halation), nhất là chữ mảnh.
5. Ảnh/illustration có thể cần bản tối hoặc giảm sáng nhẹ; logo cần bản trên nền tối.
6. Mọi cặp contrast kiểm lại riêng cho dark — không suy ra từ light.
7. Tôn trọng `prefers-color-scheme` và cho người dùng tự chọn.
**Sai.** `filter: invert(1)`; nút xanh `#2563eb` giữ nguyên trên nền `#000` (rung, chói); card dark dùng bóng đen để tách nền.
**Nguồn.** [Material Design — Dark theme](https://m2.material.io/design/color/dark-theme.html) · [Material blog — Tone-based surface color in M3](https://m3.material.io/blog/tone-based-surface-color-m3) · [Apple HIG — Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode) · [NN/g — Dark Mode: How Users Think About It and Issues to Avoid](https://www.nngroup.com/articles/dark-mode-users-issues/)

## COL-06 · Hạn chế gradient — PHẢI
Gradient, neon, glow là ba nguồn chính làm giao diện trông "rẻ" và "chất AI". Mặc định **không dùng**. Chỉ dùng trong các trường hợp được phép dưới đây và ghi lý do trong Brief.

**Được phép.**
- (a) Lớp phủ tối dần trên ảnh để chữ đọc được (scrim), ví dụ đen 0% → 60%.
- (b) Thang màu dữ liệu tuần tự/phân kỳ trong biểu đồ, bản đồ nhiệt.
- (c) Gradient **cùng một hue**, chênh sáng nhỏ (≤ 1–2 bậc tông), 2 điểm dừng, trên diện tích lớn (nền hero, ảnh sản phẩm) — gần như không nhận ra là gradient.
- (d) Skeleton shimmer khi đang tải (có tắt khi reduced motion).
- (e) Gradient là **tài sản thương hiệu có thật** (brand guideline quy định) — dùng đúng như guideline, không biến tấu.

**Không được.**
- Gradient trên **chữ** (tiêu đề, số liệu), trên **nút**, trên **viền**.
- Gradient đa hue (tím → hồng → cam, xanh → tím) làm nền mặc định, nhất là tím–xanh "AI".
- Nhiều hơn **một** vùng gradient trên một màn.
- "Mesh/aurora/blob" mờ đặt sau nội dung chỉ để lấp chỗ trống.
- Gradient làm giảm contrast chữ ở một đầu.
**Kiểm.** Đếm `linear-gradient|radial-gradient|conic-gradient` trong CSS đã render: ngoài các trường hợp (a)–(e) phải = 0.
**Site thật cho thấy.** Trong 225 site của bộ dữ liệu, 59% có ít nhất một khối gradient nhưng phần lớn là trường hợp (a) và (c): lớp phủ trên ảnh/video, nền chuyển tông rất nhẹ. Chữ gradient chỉ có ở 9% site, glow 4%, neon diện rộng 1 site. Các site được ghi chú "tốt" tạo điểm nhấn bằng cách khác: đổi màu nửa sau tiêu đề bằng một màu đặc, highlight kiểu bút dạ sau từ khoá, khối màu thương hiệu đặc, ảnh thật. Các ví dụ bị ghi "chất AI" là chữ gradient xanh–tím kèm emoji trong tiêu đề, nút gradient, quầng cầu vồng hoặc hồng–tím sau hero.
**Nguồn.** [NN/g — Glassmorphism: Definition and Best Practices](https://www.nngroup.com/articles/glassmorphism/) · [WCAG 2.2 — 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · số đo trên site thật: `14-color-library.md` mục PAL-00

## COL-07 · Không neon, không glow, glassmorphism có điều kiện — PHẢI
**Định nghĩa neon (để kiểm được).** Màu có độ bão hoà rất cao ở độ sáng trung–cao: HSL S ≥ 85% và L 45–65%, hoặc OKLCH C ≥ 0.20 với L ≥ 0.70 (xanh lime, hồng điện tử, cyan, tím điện).
**Luật.**
- Màu neon **không** dùng cho nền diện tích lớn, chữ body, hay nhiều hơn **một** vai trò nhấn. Nếu brand có màu neon: chỉ dùng ở diện tích nhỏ (badge, chấm trạng thái, gạch chân), còn nút chính dùng tông đậm hơn của cùng hue.
- **Không glow**: không `box-shadow`/`text-shadow`/`filter: drop-shadow` màu sáng để tạo phát sáng quanh nút, thẻ, chữ, icon. Bóng chỉ dùng để thể hiện độ cao (`GRD-05`), màu trung tính, độ mờ thấp.
- **Glassmorphism** (nền mờ trong suốt `backdrop-filter`) chỉ cho lớp nổi tạm thời (thanh điều hướng khi cuộn, sheet, menu) trên nền **ít chi tiết**; chữ trên kính vẫn đạt 4.5:1 ở vùng xấu nhất; có fallback nền đặc khi `prefers-reduced-transparency` hoặc trình duyệt không hỗ trợ. Không làm card nội dung bằng kính.
- Dark theme kiểu "cyber/tech" vẫn dùng nhấn **bão hoà vừa** (tông 300–400), không dùng lime/cyan neon cho chữ và nút.
**Sai.** Nút "Bắt đầu" lime `#a3ff12` phát sáng trên nền đen; thẻ kính mờ trên ảnh nhiều chi tiết, chữ xám nhạt đọc không ra.
**Nguồn.** [NN/g — Glassmorphism](https://www.nngroup.com/articles/glassmorphism/) · [Apple HIG — Materials](https://developer.apple.com/design/human-interface-guidelines/materials) · [MDN — prefers-reduced-transparency](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-transparency)

## COL-08 · Sinh bảng màu từ một màu thương hiệu — NÊN
**Quy trình.**
1. Đưa màu brand vào không gian **OKLCH** (hoặc HCT của Material) — đều về cảm nhận sáng hơn HSL.
2. Sinh thang **10–12 tông** cùng hue: 50, 100, 200…900, 950, giữ L cách đều, giảm C ở hai đầu (tông rất sáng và rất tối ít bão hoà hơn).
3. Chọn tông cho vai trò: light — `action.primary` = tông đạt ≥ 4.5:1 với chữ trắng (thường 600–700); dark — tông 200–300.
4. Sinh **trung tính** cùng hue với C rất thấp (0.005–0.02) → 11 tông xám ấm/lạnh hợp brand.
5. Trạng thái (success/warning/danger/info) lấy hue chuẩn, chỉnh L/C để cùng "độ nặng" với brand.
6. Kiểm mọi cặp chữ/nền ở cả light và dark (COL-04).
**Sai.** Lấy màu brand rồi "lighten 20%/darken 20%" trong HSL — tông vàng/xanh lá bị bệt, tông tím bị tối bất thường.
**Nguồn.** [Material 3 — Color system / dynamic color (HCT)](https://m3.material.io/styles/color/system/overview) · [Material color utilities (mã nguồn HCT)](https://github.com/material-foundation/material-color-utilities/) · [MDN — oklch()](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/oklch)

## COL-09 · Không chỉ dựa vào màu — PHẢI
**Luật.** Mọi thông tin truyền bằng màu phải có thêm kênh thứ hai: icon, chữ, hoa văn, vị trí, gạch chân. Link trong đoạn văn có gạch chân (hoặc contrast ≥ 3:1 với chữ xung quanh + chỉ báo khi hover/focus).
**Sai.** Ô lỗi chỉ viền đỏ; biểu đồ đường 5 series chỉ khác màu; trạng thái đơn hàng chỉ là chấm xanh/đỏ.
**Nguồn.** [WCAG 2.2 — 1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)

## COL-10 · Màu biểu đồ và người mù màu — PHẢI
**Luật.**
- **Phân loại (categorical)**: ≤ 6–8 màu phân biệt rõ, an toàn với mù màu đỏ–lục (ví dụ bộ Okabe–Ito), đạt ≥ 3:1 với nền. Nhiều hơn → gộp "Khác" hoặc tách biểu đồ.
- **Tuần tự (sequential)**: một hue, sáng → đậm theo giá trị.
- **Phân kỳ (diverging)**: hai hue ở hai đầu, trung tính ở giữa (điểm 0 / trung bình).
- Tránh cặp đỏ–xanh lá làm đối lập duy nhất; nếu bắt buộc (tăng/giảm tài chính), thêm dấu ▲▼ / +/−.
- Ghi nhãn trực tiếp trên đường/cột thay vì bắt người dùng dò legend.
- Màu series nhất quán giữa các biểu đồ trên cùng dashboard.
**Nguồn.** [data.europa.eu — Data visualisation guide: accessible colour palettes](https://data.europa.eu/apps/data-visualisation-guide/accessible-colour-palettes) · [Datawrapper — Colorblindness, part 2](https://www.datawrapper.de/blog/colorblindness-part2) · [NN/g — Dashboards: Making Charts and Graphs Easier to Understand](https://www.nngroup.com/articles/dashboards-preattentive/)

## COL-11 · Ý nghĩa màu theo văn hoá và ngành — CÂN NHẮC
**Luật.** Kiểm quy ước địa phương: chứng khoán Việt Nam tăng **xanh**, giảm **đỏ**, tham chiếu **vàng**, trần **tím**, sàn **xanh lam**; một số thị trường châu Á khác ngược lại. Đỏ ở Việt Nam còn gắn với may mắn/khuyến mãi (Tết), nên đỏ cho banner sale được, nhưng không trùng với màu lỗi trong form. Y tế: tránh đỏ làm màu chủ đạo (gợi cấp cứu/đau). Tài chính: xanh dương/xanh lục tạo tin cậy.
**Nguồn.** quy ước sàn HOSE/HNX (bảng giá); `catalog/industries/`

---
Ảnh minh họa: `examples/col-60-30-10.webp`, `examples/col-gradient-neon.webp`, `examples/col-dark-mode.webp`, `examples/col-not-only-color.webp`.
