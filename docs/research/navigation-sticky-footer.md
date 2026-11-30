# Nghiên cứu: header dính, mega menu, footer (11/2026)

Tóm tắt bằng lời của mình từ các nguồn dưới. Không chép nguyên văn. Số liệu ghi lại để làm luật trong catalog.

## Header dính — NN/g "Sticky Headers: 5 Ways to Make Them Better" (Laubheimer, 2021)
https://www.nngroup.com/articles/sticky-headers/
- Giữ header nhỏ nhất có thể mà vẫn chạm được (~1 cm) và đọc được (~16px).
- Nền **đặc**, contrast cao; submenu tách rõ khỏi nội dung. Header trong suốt/mờ là lỗi hay gặp.
- Hạn chế animation; nếu thu nhỏ header thì thu nhanh, gần tốc độ cuộn.
- Mobile: header **bán dính** (ẩn khi cuộn xuống, hiện khi cuộn lên vài px), trượt vào ~300–400ms.
- Ví dụ tốt: Accenture (desktop: nav + tìm kiếm + utility), The New Yorker (mobile header gọn, tỉ lệ nội dung/khung ~13:1), CB2 (bán dính, tốc độ tự nhiên).
- Ví dụ xấu: Lollar Pickups (logo to trong suốt + tab dính, ~2:1), Imagine Learning (submenu cùng màu nền), Michigan.gov (logo co giật), First Place for Youth (menu "đuổi theo" có delay).

## Menu dính — Smashing Magazine "Designing Sticky Menus: UX Guidelines" (Friedman, 05/2023)
https://www.smashingmagazine.com/2023/05/sticky-menus-ux-guidelines/
- Dùng khi trang cần điều hướng/so sánh nhiều (PDP dài, bộ lọc, bảng); bỏ cho trang đọc thuần.
- ≤ ~5 mục trong thanh dính; nhiều hơn → menu tràn (Samsung).
- Form mobile: bàn phím ảo chiếm tới ~60% màn → bỏ thanh dính, dùng accordion.
- Phần tử dính không được che phần tử đang focus (WCAG 2.4.11) → `scroll-padding-top`.
- Không chồng nhiều thanh dính (Sverigesradio, TV Gids bị chê); sidebar dính dài gây 2 thanh cuộn (Australian Bureau of Statistics).
- Thay thế: mục lục trong trang (GOV.UK, NZ Government).

## Mega menu — NN/g "Mega Menus Work Well for Site Navigation" (Nielsen & Li, 2017)
https://www.nngroup.com/articles/mega-menus-work-well/
- Hợp catalog lớn: thấy mọi lựa chọn cùng lúc.
- Thời gian hover: chờ ~0.5s trước khi mở, hiện trong ~0.1s; ẩn khi rời cả trigger và panel ~0.5s.
- Xử lý đường chéo: con trỏ đi chéo xuống panel không làm đóng menu.
- Nhóm vừa phải, nhãn ngắn, từ khoá lên đầu, mỗi lựa chọn chỉ xuất hiện một lần; không nhét widget; tìm kiếm để ngoài menu.
- Viền panel rõ; mỗi mục cấp 1 có trang HTML riêng (cho bàn phím/AT).
- Tốt: DaveRamsey.com (5 nhóm), Moleskine (ảnh sản phẩm). Xấu: GameStop (nhãn lặp "Pre-Owned"), JohnLewis (khó quét, bị cắt khi phóng to).
- Baymard: 88% site TMĐT lớn ở Mỹ dùng drop-down/mega; ví dụ Walmart, Amazon, Ulta, Lowe's, Home Depot, Crate & Barrel, Macy's, Apple, B&H. Mobile: menu khác hẳn desktop, cho tới được cả trang danh mục cấp 1 lẫn cấp sâu.
  https://www.baymard.com/ecommerce-design-examples/27-drop-down-menu · https://baymard.com/mcommerce-usability/benchmark/mobile-page-types/navigation-menu

## Footer — NN/g "Footers 101" (Fessenden, 2019)
https://www.nngroup.com/articles/footers/
- Luôn có liên kết tiện ích: liên hệ, CSKH, quyền riêng tư, điều khoản.
- Doormat nav cho trang dài; sitemap đầy đủ chỉ khi site ≤ ~25 trang.
- ≤ 2 cấp; nhãn rõ (tránh "Resources", "Company Info"); cấp 1 đậm.
- Không gập footer mặc định (Reserved.com bị chê); chữ đủ lớn, đủ contrast.
- Biến thể: utility, doormat, secondary-task (Dwell), sitemap (CNN), giải thưởng (Reykjavik Excursions), thương hiệu con (Walmart), newsletter + Instagram (TheGoodTrade), mini footer cho cuộn vô hạn ở cột phải (LinkedIn), footer theo ngữ cảnh (Medium).

## Footer thực tế — Webflow blog "20 website footer examples"
https://webflow.com/blog/website-footer-design-examples
VSCO (4 cột đơn sắc), Astra Security (badge đánh giá G2/Capterra), Diana's Seafood (giờ mở cửa + newsletter + tuyển dụng, chữ cực lớn),
Brass Hands / Mammoth Murals / Rare Days (tên thương hiệu cỡ khổng lồ chiếm nửa footer), Human Interest (nút "lên đầu trang" tròn),
Mutiny (sitemap điều hướng theo ngành), Junction (dải mỏng một hàng), Bevel (CTA "tải app" cuối).

## Hero thực tế — Marketer Milk "30 hero section examples"
https://marketermilk.com/blog/hero-section-examples
Arcade (demo sản phẩm nhúng tương tác ngay hero), Stripe Checkout (mẫu checkout + walkthrough), Umbrel (tiêu đề chuyển thành ảnh thiết bị khi cuộn),
Gladia (ticker tin tức trên tiêu đề), Zchry (menu trái là hero, cột tác phẩm cuộn bên phải), Marketer Milk (form đăng ký + feed tin cột phải),
Jasper (CTA có bộ chọn giọng văn), Runway (video full-bleed + chữ đậm), Contiant (chữ lợi ích chạy vòng), Pera (2 CTA: tải app / mở web).

## Section (danh mục) — SheCodes sections gallery
https://www.shecodes.io/books/sections-gallery — 29 loại: hero (centered/split/video/typing), features (icon grid, alternating rows, bento, tabs),
social proof (testimonial cards/carousel, logo cloud, stats+quote), pricing (3 tier, bảng so sánh, đơn giản), CTA (banner, split, floating sau khi cuộn),
content (blog grid, team, timeline, how it works), nav, footer (4 cột, tối giản, newsletter).
Bento grid thực tế: One Page Love có 97 mẫu (Muesli, Fonting, Clips, Resurf, Pairio…) https://onepagelove.com/section/bento-grid

## "Balloon button" — làm rõ thuật ngữ
- 21st.dev "Balloon Button" (Malay Patel, MIT, gốc từ uibrik): nút hình nửa quả bóng bơm hơi vẽ bằng shader WebGL (three.js), có nếp gấp ở đường may và **lõm đàn hồi khi nhấn**. https://21st.dev/@pmalay694/components/balloon-button
- OutSystems UI "Balloon": thực chất là **khung nổi** (popover) neo vào phần tử, ví dụ bảng thông báo. https://outsystemsui.outsystems.com/WebStyleGuidePreview/Balloon.aspx
- Kết luận cho catalog: `cmp.button` biến thể **balloon** = nút phồng mềm (gradient tròn + bóng trong + nén lò xo khi nhấn) làm bằng CSS thuần; bản WebGL chỉ ghi là tham khảo. Nghĩa "balloon = bong bóng thông báo" gộp vào `cmp.popover`/`cmp.tooltip`.
