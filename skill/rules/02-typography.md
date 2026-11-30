# 02 · Typography (TYP)

Chữ chiếm phần lớn diện tích giao diện. Chữ đúng thì giao diện trông "chuyên nghiệp" ngay cả khi không có ảnh.

---

## TYP-01 · Thang chữ modular, tối đa 6–7 cỡ trên một màn — PHẢI
**Luật.** Lấy cỡ chữ từ một thang có tỷ lệ cố định (xem `VIS-11`), base 16px cho web, 17pt body trên iOS, 16sp body-large trên Android. Một màn dùng tối đa 6–7 cỡ; hai cỡ liền nhau phải chênh đủ để thấy (≥ 2px ở cỡ nhỏ, ≥ 4–6px ở cỡ tiêu đề).
**Thang mặc định (1.25, base 16):** 12 · 14 · 16 · 18 · 20 · 24 · 30 · 36 · 48 · 60.
**Đúng.** H1 36, H2 24, H3 18 semibold, body 16, phụ 14, chú thích 12.
**Sai.** 13, 14, 15, 16, 17 cùng xuất hiện; tiêu đề 22 và 23 ở hai card cạnh nhau.
**Kiểm.** Liệt kê mọi `font-size` đang render: có số nào ngoài thang?
**Nguồn.** [Material 3 — Type scale tokens](https://m3.material.io/styles/typography/type-scale-tokens) · [Apple HIG — Typography](https://developer.apple.com/design/human-interface-guidelines/typography) · [Fluent 2 — Typography](https://fluent2.microsoft.design/typography) · [A List Apart — More Meaningful Typography](https://www.alistapart.com/article/more-meaningful-typography)

## TYP-02 · Line-height giảm khi cỡ chữ tăng — PHẢI
**Luật.** Nội dung đọc: line-height 1.4–1.6 (tiếng Việt nên 1.5–1.65 vì dấu chồng). Tiêu đề 24–36: 1.2–1.3. Display ≥ 48: 1.05–1.15. Line-height tính theo đơn vị không thứ nguyên (`1.5`), không theo px cố định để còn co theo cỡ chữ.
**Letter-spacing.** Body: 0. Chữ hoa nhỏ (nhãn, overline): +0.04–0.08em. Display lớn: âm nhẹ −0.01 đến −0.02em. Không giãn chữ thường ở body.
**Sai.** Body tiếng Việt line-height 1.2 làm dấu dòng trên chạm dòng dưới; display 64px line-height 1.6 khiến hai dòng tiêu đề rời rạc.
**Nguồn.** [Butterick's Practical Typography — Line spacing (120–145% cỡ chữ)](https://practicaltypography.com/line-spacing.html) · [Butterick — Letterspacing](https://practicaltypography.com/letterspacing.html) · [WCAG 2.2 — 1.4.12 Text Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)

## TYP-03 · Độ dài dòng 45–75 ký tự — PHẢI
**Luật.** Khối văn bản đọc liền (bài viết, mô tả, điều khoản) giữ 45–75 ký tự mỗi dòng, lý tưởng ~65. Trên web dùng `max-width: 65ch`–`70ch`. Ngoại lệ: bảng, nhãn ngắn, chú thích.
**Sai.** Đoạn văn chạy full 1440px (~180 ký tự/dòng) — mắt khó tìm đầu dòng tiếp theo.
**Kiểm.** Đếm ký tự một dòng trung bình ở viewport 1440.
**Nguồn.** [Butterick — Line length](https://practicaltypography.com/line-length.html) · Robert Bringhurst, *The Elements of Typographic Style* (§2.1.2, 45–75 ký tự)

## TYP-04 · Ghép cặp font — PHẢI
**Luật.**
1. Tối đa **2 họ font** (1 cho tiêu đề, 1 cho nội dung), thêm 1 mono nếu có code/số liệu kỹ thuật. Một họ font với nhiều weight thường đủ.
2. Ghép theo **tương phản rõ** (serif tiêu đề + sans nội dung) hoặc **cùng một họ**; tránh hai sans gần giống nhau (Inter + Roboto) vì trông như lỗi.
3. Hai font phải có x-height và độ rộng gần nhau khi đặt cạnh nhau.
4. Weight dùng 2–3 mức: 400 nội dung, 500/600 nhấn, 700 tiêu đề. Không dùng 100–300 cho chữ dưới 20px.
**Sai.** Ba font display trang trí trên một trang; chữ mảnh 300 cỡ 14 trên nền xám.
**Nguồn.** [Butterick — Font recommendations / mixing fonts](https://practicaltypography.com/mixing-fonts.html) · [Material 3 — Typography overview](https://m3.material.io/styles/typography/overview)

## TYP-05 · Font phải đủ dấu tiếng Việt, kiểm dấu chồng — PHẢI
**Luật.** Chọn font có bộ ký tự Vietnamese đầy đủ (Latin Extended Additional, U+1EA0–1EF9) **và** dấu được thiết kế riêng, không ghép tạm. Kiểm các ký tự: `ặ ẫ ỗ ữ ự ẳ Ặ Ỗ Ữ Ẵ`. Khi tải font web, nhớ subset `vietnamese`.
**Lỗi hay gặp.**
- Dấu bị rơi xuống font dự phòng (chữ "ố" khác nét chữ "o") → font thiếu glyph.
- Dấu hỏi/ngã chồng mũ bị dính hoặc chạm dòng trên → line-height quá thấp hoặc font vẽ kém.
- Chữ HOA có dấu bị cắt đầu trong nút/ô có `overflow:hidden` và chiều cao cố định.
- Dấu "nổi" lệch sang phải ở font chỉ hỗ trợ dựng tổ hợp (combining marks).
**Font an toàn.** Be Vietnam Pro, Inter, Manrope, Plus Jakarta Sans, Lexend, Noto Sans/Serif, Source Sans/Serif, Lora, Montserrat (bản mới), IBM Plex Sans (có Vietnamese), SF Pro/Roboto (hệ thống).
**Nguồn.** [Vietnamese Typography (Donny Trương)](https://vietnamesetypography.com/) · [Google Fonts Knowledge — Vietnamese (glossary & language support)](https://fonts.google.com/knowledge) · `references/vietnamese-ui.md`

## TYP-06 · Chi tiết chữ: số, chữ hoa, dấu câu — NÊN
**Luật.**
- **Chữ số dạng bảng** (`font-variant-numeric: tabular-nums`) cho bảng, giá, đồng hồ, số liệu thay đổi — các cột số thẳng hàng, số không "nhảy" khi đếm.
- **Căn phải** cột số; căn trái cột chữ.
- **Chữ hoa toàn bộ** chỉ cho nhãn rất ngắn (≤ 3 từ), luôn kèm letter-spacing dương; không viết hoa cả đoạn hay cả nút dài. Tiếng Việt viết hoa làm dấu khó đọc hơn → hạn chế hơn tiếng Anh.
- **Dấu câu đúng**: nháy kép cong “ ” hoặc «», dấu gạch ngang en – cho khoảng (9:00–17:00), dấu ba chấm … một ký tự, dấu nhân × trong kích thước (1920 × 1080), dấu trừ − trong số âm.
- **Đơn vị**: số và đơn vị không tách dòng: dùng khoảng trắng không ngắt (`&nbsp;`) — "250.000&nbsp;₫", "12&nbsp;km".
- **Định dạng Việt Nam**: dấu chấm phân cách hàng nghìn (1.250.000), dấu phẩy thập phân (4,5), ₫ sau số, ngày dd/mm/yyyy, giờ 24h.
**Nguồn.** [Butterick — Summary of key rules](https://practicaltypography.com/summary-of-key-rules.html) · [MDN — font-variant-numeric](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric)

## TYP-07 · Cắt chữ, xuống dòng, chuỗi dài — PHẢI
**Luật.**
- Thiết kế cho chuỗi **dài hơn 30–40%** so với bản tiếng Anh/bản nháp; tiếng Việt thường dài hơn tiếng Anh.
- Ưu tiên **xuống dòng** hơn cắt. Nếu phải cắt: tối đa 1–2 dòng bằng `line-clamp`, có cách xem đủ (title/tooltip, trang chi tiết). Không cắt giá, tên người nhận, số tiền, mã đơn.
- Tiêu đề: dùng `text-wrap: balance` cho 2–3 dòng đều nhau; đoạn văn: `text-wrap: pretty` để tránh từ mồ côi.
- Chuỗi không có khoảng trắng (email, URL, mã): `overflow-wrap: anywhere` để không tràn khung.
- Không ép nút hay nhãn một dòng bằng chiều rộng cố định; để nút co theo chữ, tối thiểu `size.control.md`.
**Sai.** "Thanh toán khi nhận h…" trên nút; email dài đẩy card tràn ngang trên phone.
**Nguồn.** [MDN — text-wrap](https://developer.mozilla.org/en-US/docs/Web/CSS/text-wrap) · [WCAG 2.2 — 1.4.10 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) · [WCAG 2.2 — 1.4.4 Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)

## TYP-08 · Cỡ chữ tối thiểu và chữ co giãn — PHẢI
**Luật.** Nội dung chính ≥ 16px web, ≥ 17pt iOS (Body), ≥ 14sp Android body-medium; chú thích không dưới 12px. Ô nhập trên mobile web ≥ 16px để iOS Safari không tự zoom. Hỗ trợ Dynamic Type (iOS) / font scale (Android) / zoom 200% (web) mà không vỡ layout. Dùng `rem` cho cỡ chữ web.
**Nguồn.** [Apple HIG — Typography (Dynamic Type)](https://developer.apple.com/design/human-interface-guidelines/typography) · [WCAG 2.2 — 1.4.4 Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)

## TYP-09 · Tiêu đề là để quét, không phải để trang trí — NÊN
**Luật.** Tiêu đề ngắn (≤ 8–10 từ), mang thông tin, từ khóa ở đầu. Không dùng gradient chữ, viền chữ, bóng chữ cho tiêu đề nội dung (xem `COL-07`, `AI-03`). Nhấn một từ bằng màu/độ đậm tối đa một lần mỗi trang.
**Nguồn.** [NN/g — F-Shaped Pattern](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/)

---
Ảnh minh họa: `examples/typ-scale.webp`, `examples/typ-line-length.webp`, `examples/typ-vietnamese.webp`.
