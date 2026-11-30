# 10 hướng thiết kế (chọn 1 trước khi viết code)

Mỗi hướng = preset token (`uid tokens export --preset <tên>`) + quy tắc bố cục/chữ/chuyển động riêng.
**Chọn theo ngành + cảm xúc mong muốn, không theo thói quen.** Nếu không có lý do, đừng chọn `default` cho landing page.
"Tham khảo để học" là các site công khai nên xem cấu trúc — học nhịp, tỉ lệ, cách dùng chữ; **không** lấy logo, câu chữ, ảnh, màu thương hiệu.

| Preset | Cảm xúc | Ngành hợp | Chữ | Dấu hiệu bố cục | Tránh |
|---|---|---|---|---|---|
| `default` | trung tính, tin cậy | SaaS B2B, công cụ nội bộ | Inter / Be Vietnam Pro | lưới 12 cột, card nhẹ | dùng cho mọi thứ |
| `minimal` | yên tĩnh, cao cấp nhẹ | portfolio, studio, sản phẩm đơn | sans 1 họ, cỡ to-nhỏ chênh lớn | nhiều khoảng trắng, ít viền | trang trí thừa |
| `fintech-trust` | an toàn, chính xác | ngân hàng, chứng khoán, ví | sans + số tabular | bảng/số là nhân vật chính | gradient, màu tăng/giảm sai quy ước VN |
| `glass` | công nghệ, lớp lang | app media, dashboard nhẹ | sans | lớp mờ chỉ cho thanh điều hướng, sheet, menu (COL-07) | card nội dung bằng kính, kính trên nền gradient, chữ dưới 4.5:1 |
| `brutalist` | thẳng, cá tính | agency, sự kiện, thời trang đường phố | grotesk đậm | viền đen dày, bóng cứng, lưới lộ | dùng cho y tế/tài chính |
| `editorial` | sâu, đáng đọc | báo, tạp chí, blog dài, báo cáo năm | serif tiêu đề + sans thân | cột đọc 65–72ch, drop cap, chú thích lề | card grid kiểu SaaS |
| `warm-commerce` | ấm, thủ công | F&B, mỹ phẩm, nội thất, quà tặng | sans mềm; có thể serif cho tên SP | ảnh sản phẩm lớn, nền kem, nút đất nung | ảnh stock lạnh, xanh dương |
| `dark-tech` | chính xác, mạnh | dev tool, AI infra, API, bảo mật | sans hình học + mono cho số/mã | tối là chính (nền #111214, không đen tuyền), đường kẻ 1px, code block thật, nhấn xanh ngọc bão hoà vừa | gradient, neon (lime, cyan), glow |
| `playful` | vui, thân thiện | giáo dục, trẻ em, cộng đồng, game nhẹ | sans tròn | bo lớn, nút pill, minh hoạ phẳng, sticker | chữ quá nhỏ, quá nhiều màu |
| `clinical` | bình tĩnh, rõ ràng | phòng khám, bảo hiểm, dược | sans rõ, cỡ thân ≥ 16px | nhiều khoảng trắng, bước rõ, trạng thái rõ | đỏ ngoài lỗi thật, ảnh bệnh |
| `luxe` | tinh tế, chậm | khách sạn, thời trang, BĐS cao cấp, trang sức | serif mảnh hiển thị + sans nhỏ giãn chữ | ảnh full-bleed, chữ nhãn in hoa giãn, bo ~0 | nút to rực, nhiều badge, giảm giá đỏ |

## Quy tắc riêng từng hướng

**editorial** — tiêu đề serif `font.family.display`, thân sans 18px/1.7; một màu nhấn duy nhất cho link; ảnh có chú thích; mục lục dính bên trái trên desktop. Chuyển động gần như không có.
**warm-commerce** — ảnh SP chiếm ≥ 50% hero; giá luôn cạnh nút mua; badge tối đa 1/thẻ; bo 12px; chuyển động: hover đổi ảnh thứ 2 của SP (≤ 250ms).
**dark-tech** — đặt `data-theme="dark"` mặc định, vẫn có light; đường kẻ `border.subtle` 1px thay bóng; số liệu/mã dùng mono; màu nhấn chỉ cho CTA chính và trạng thái live. Không glow.
**playful** — nút pill cao 48px, bóng đặc lệch 0 4px (không blur) cho CTA; minh hoạ tự vẽ (`examples/shared/illustrations/`); chuyển động lò xo nhẹ (mot.spring), có reduced-motion.
**clinical** — một việc mỗi màn hình trong luồng đặt lịch; luôn hiển thị bước (cmp.stepper); ngôn ngữ trấn an, không viết tắt y khoa; nút khẩn cấp tách biệt.
**luxe** — chữ nhãn `text-transform: uppercase; letter-spacing: .16em; font-size: 12px`; ảnh tỉ lệ 4:5 hoặc full-bleed; CTA dạng chữ gạch chân hoặc viền mảnh; chuyển động fade chậm 400–600ms.

## Tham khảo để học cấu trúc (site công khai)
- editorial: https://pudding.cool · https://press.stripe.com · https://www.theguardian.com/international
- warm-commerce: https://www.aesop.com · https://www.allbirds.com · https://www.hay.dk
- dark-tech: https://linear.app · https://vercel.com · https://www.warp.dev
- playful: https://www.duolingo.com · https://mailchimp.com · https://www.headspace.com
- clinical: https://www.onemedical.com · https://www.oscarhealth.com · https://www.zocdoc.com
- luxe: https://www.aman.com · https://www.bottegaveneta.com · https://www.cartier.com
- brutalist: https://brutalistwebsites.com (tuyển tập)

Ghi lại trong Brief: "Hướng: <preset> — vì <ngành/cảm xúc>". Ảnh mẫu mỗi hướng: `examples/golden/` (chạy `uid render`).
