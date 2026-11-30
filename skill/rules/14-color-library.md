# 14 · Kho màu từ site thật (PAL)

Kho màu này dựng từ bộ dữ liệu site thật của dự án (`docs/dataset/`): 225 site chụp được trong 32 ngành, trong đó 171 site có chữ và nền đo được đủ tin cậy (chữ/nền ≥ 3:1). Site có chữ nằm trên ảnh, video hoặc bị lớp phủ cookie che bị loại khỏi phần bảng màu.

Mỗi bảng là **nguyên mẫu** của một nhóm site cùng kiểu nền và cùng họ màu nhấn: lấy trung vị trong OKLab, chỉ giữ nhóm có ít nhất 3 site (không có bảng nào là màu của riêng một thương hiệu), rồi chỉnh cho đạt WCAG 2.2 AA. Màu nhấn bị giới hạn chroma ≤ 0.16 trong OKLCH, thấp hơn ngưỡng neon (C ≥ 0.20, L ≥ 0.70, xem `COL-07`). Nền tối được nâng tối thiểu khoảng `#121212` thay vì đen tuyền (`COL-05`). Danh sách "Quan sát ở" để kiểm chứng, không phải để sao chép.

Cách dùng: chọn bảng hợp ngành (`13-industries.md`) và hướng thiết kế, gán vào token vai trò (`COL-03`). Có màu brand thì thay `color.action.primary` và sinh lại thang theo `COL-08`, rồi kiểm contrast lại.

## PAL-00 · Site thật dùng màu thế nào

Số đo trên 225 site (desktop 1440×900, chế độ sáng):

| Hiện tượng | Số site | Tỷ lệ |
|---|---|---|
| Có ít nhất một khối gradient (> 4.000px²) | 131 | 58% |
| Gradient chiếm ≥ 5% diện tích trang | 89 | 40% |
| Chữ gradient | 20 | 9% |
| Bóng phát sáng (glow) | 10 | 4% |
| Màu neon chiếm > 1% diện tích | 1 | 0% |
| Kính mờ (backdrop-filter) | 61 | 27% |
| Nền tối làm mặc định | 45 | 20% |

Đọc số liệu cho đúng:

- **Gradient phổ biến, nhưng gần như toàn là loại "không thấy".** Hơn nửa số site có gradient, chủ yếu là lớp phủ tối trên ảnh/video để chữ đọc được và nền chuyển tông rất nhẹ. Đó là các trường hợp (a) và (b) mà `COL-06` cho phép. Gradient trang trí nhiều màu, chữ gradient (9%) và glow (4%) là thiểu số; neon diện rộng gần như không có (1 site).
- **Màu nằm ở điểm nhấn, không phủ nền.** Diện tích nền có màu (không trung tính) trên tổng nền: trung vị 1%, 75% site ≤ 10%, 90% ≤ 30%. Đây là bằng chứng thực tế cho `COL-01`.
- **Có site không cần màu nhấn.** 11/171 site (6%) dùng nút đen hoặc trắng làm hành động chính, nhấn bằng độ đậm và khoảng trắng; hay gặp ở thời trang, agency, sản phẩm cao cấp.
- **Kính mờ chủ yếu ở header dính và menu**, đúng phạm vi "lớp nổi tạm thời" của `COL-07`.
- Tỷ lệ nền tối 20% có thể cao hơn thực tế vì một số site được tính là tối do modal/overlay mở lúc chụp.

Ghi chú bằng mắt trên 195 site: 153 site (78%) không có dấu hiệu "chất AI" nào. Ở các site còn lại, dấu hiệu hay gặp:

| Dấu hiệu | Số site |
|---|---|
| gradient (nền, nút, chữ) | 18 |
| glow / phát sáng / neon | 14 |
| minh hoạ 3D/isometric chung chung | 7 |
| sparkle, icon lấp lánh 'AI' | 5 |

Các site được ghi "tốt" thường nhấn bằng: một màu thương hiệu đặc, đổi màu một phần tiêu đề thay vì gradient, ảnh thật thay minh hoạ, nút đen/trắng và typography lớn.

## Bảng màu nguyên mẫu

18 bảng, xếp theo số site trong nhóm. Contrast ghi cạnh mỗi màu là so với nền (hoặc với chữ trên nút).

### PAL-01 · Nền trắng, nhấn xanh dương (40 site)

Ngành hay gặp: saas (4), education (4), government (3), logistics (3).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#ffffff` | `#141414` |
| Mặt | `color.surface.default` | `#f7f7f7` | `#1c1c1c` |
| Chữ chính | `color.text.default` | `#232323` · 15.7:1 | `#e8e8e8` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#6d6d6d` · 5.2:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#dcdcdc` · 1.4:1 (trang trí) | `#303030` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#8b8b8b` · 3.4:1 | `#696969` · 3.4:1 |
| Nút chính | `color.action.primary` | `#285fbd` | `#74a4f6` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 6.1:1 | `#0f0f0f` · 7.7:1 |
| Link | `color.text.link` | `#285fbd` · 6.1:1 | `#8ab8ff` · 9.1:1 |

Quan sát ở: attio.com, base.vn, bluebottlecoffee.com, booking.com, cellphones.com.vn, clickup.com, clio.com, coolmate.me….

### PAL-02 · Nền trắng, nhấn cam (21 site)

Ngành hay gặp: home-furniture (3), ecommerce-fashion (2), food-beverage (2), logistics (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#ffffff` | `#141414` |
| Mặt | `color.surface.default` | `#ffffff` | `#1c1c1c` |
| Chữ chính | `color.text.default` | `#222222` · 15.9:1 | `#e8e8e8` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#717171` · 4.9:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#dcdcdc` · 1.4:1 (trang trí) | `#303030` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#909090` · 3.2:1 | `#696969` · 3.4:1 |
| Nút chính | `color.action.primary` | `#c24a32` | `#ea846e` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 4.9:1 | `#0f0f0f` · 7.3:1 |
| Link | `color.text.link` | `#c24a32` · 4.9:1 | `#fa9a85` · 8.8:1 |

Quan sát ở: ahamove.com, allbirds.com, batdongsan.com.vn, brex.com, burrow.com, dichvucong.gov.vn, fentybeauty.com, galaxycine.vn….

### PAL-03 · Nền trắng, nhấn xanh lá (9 site)

Ngành hay gặp: education (2), hardware (1), logistics (1), architecture-interior (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#ffffff` | `#141414` |
| Mặt | `color.surface.default` | `#fbfbfb` | `#1c1c1c` |
| Chữ chính | `color.text.default` | `#2a2a2a` · 14.4:1 | `#e8e8e8` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#717171` · 4.9:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#dedede` · 1.3:1 (trang trí) | `#303030` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#8d8d8d` · 3.3:1 | `#696969` · 3.4:1 |
| Nút chính | `color.action.primary` | `#2e8140` | `#69ba76` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 4.8:1 | `#0f0f0f` · 8.1:1 |
| Link | `color.text.link` | `#2e8140` · 4.8:1 | `#80cd8b` · 9.7:1 |

Quan sát ở: bose.com, brilliant.org, duolingo.com, ghtk.vn, houzz.com, phuclong.com.vn, ragged-edge.com, rocketlawyer.com….

### PAL-04 · Nền sáng trung tính, nhấn cam (8 site)

Ngành hay gặp: ecommerce-fashion (2), automotive (2), home-furniture (1), ecommerce-general (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#f2f2f2` | `#141414` |
| Mặt | `color.surface.default` | `#fafafa` | `#1c1c1c` |
| Chữ chính | `color.text.default` | `#191b1d` · 15.4:1 | `#e5e8eb` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#6d6d6d` · 4.6:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#d0d0d0` · 1.4:1 (trang trí) | `#303030` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#8a8a8a` · 3.1:1 | `#696969` · 3.4:1 |
| Nút chính | `color.action.primary` | `#c74c3d` | `#eb8373` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 4.6:1 | `#0f0f0f` · 7.3:1 |
| Link | `color.text.link` | `#bd4234` · 4.7:1 | `#fb998a` · 8.8:1 |

Quan sát ở: article.com, everlane.com, fptshop.com.vn, gov.sg, gymshark.com, honda.com.vn, toyota.com.vn, unicef.org.

### PAL-05 · Nền trắng, nhấn đen/trắng (không màu nhấn) (7 site)

Ngành hay gặp: saas (2), architecture-interior (2), travel (1), ai (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#ffffff` | `#141414` |
| Mặt | `color.surface.default` | `#fafafa` | `#1c1c1c` |
| Chữ chính | `color.text.default` | `#141414` · 18.4:1 | `#e8e8e8` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#6f6f6f` · 5.0:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#d9d9d9` · 1.4:1 (trang trí) | `#303030` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#8d8d8d` · 3.3:1 | `#696969` · 3.4:1 |
| Nút chính | `color.action.primary` | `#141414` | `#e8e8e8` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 18.4:1 | `#141414` · 15.0:1 |
| Link | `color.text.link` | `#141414` · 18.4:1 | `#e8e8e8` · 15.0:1 |

Quan sát ở: aman.com, anthropic.com, cal.com, klarna.com, snohetta.com, vercel.com, vtnarchitects.net.

### PAL-06 · Nền tối, nhấn xanh dương (7 site)

Ngành hay gặp: fitness (1), fintech (1), pets (1), gaming (1).

| Vai trò | Token | Tối (đo được) | Sáng (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#121212` | `#ffffff` |
| Mặt | `color.surface.default` | `#1a1a1a` | `#f7f7f7` |
| Chữ chính | `color.text.default` | `#e8e8e8` · 15.3:1 | `#1b1b1b` · 17.2:1 |
| Chữ phụ | `color.text.muted` | `#848484` · 5.0:1 | `#636363` · 6.0:1 |
| Viền | `color.border.default` | `#2a2a2a` · 1.3:1 (trang trí) | `#dedede` · 1.3:1 (trang trí) |
| Viền input | `color.border.strong` | `#6b6b6b` · 3.5:1 | `#868686` · 3.6:1 |
| Nút chính | `color.action.primary` | `#426bcd` | `#3a62c3` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 5.0:1 | `#ffffff` · 5.7:1 |
| Link | `color.text.link` | `#5783e6` · 5.2:1 | `#3a62c3` · 5.7:1 |

Quan sát ở: equinox.com, mercury.com, petsmart.com, playstation.com, resend.com, runwayml.com, vinpearl.com.

### PAL-07 · Nền tối, nhấn cam (6 site)

Ngành hay gặp: agency (2), saas (1), ecommerce-general (1), fintech (1).

| Vai trò | Token | Tối (đo được) | Sáng (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#121212` | `#ffffff` |
| Mặt | `color.surface.default` | `#1a1a1a` | `#f7f7f7` |
| Chữ chính | `color.text.default` | `#e8e8e8` · 15.3:1 | `#1b1b1b` · 17.2:1 |
| Chữ phụ | `color.text.muted` | `#848484` · 5.0:1 | `#636363` · 6.0:1 |
| Viền | `color.border.default` | `#2a2a2a` · 1.3:1 (trang trí) | `#dedede` · 1.3:1 (trang trí) |
| Viền input | `color.border.strong` | `#6b6b6b` · 3.5:1 | `#868686` · 3.6:1 |
| Nút chính | `color.action.primary` | `#c44a3c` | `#b2392d` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 4.8:1 | `#ffffff` · 6.0:1 |
| Link | `color.text.link` | `#d95d4d` · 5.0:1 | `#b2392d` · 6.0:1 |

Quan sát ở: dogstudio.co, framer.com, ikea.com, techcombank.com, teenage.engineering, wearecollins.com.

### PAL-08 · Nền trắng, nhấn vàng (5 site)

Ngành hay gặp: food-beverage (1), real-estate (1), fitness (1), media (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#ffffff` | `#141414` |
| Mặt | `color.surface.default` | `#f7f7f7` | `#1c1c1c` |
| Chữ chính | `color.text.default` | `#262626` · 15.1:1 | `#e8e8e8` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#676767` · 5.7:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#dddddd` · 1.4:1 (trang trí) | `#303030` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#8c8c8c` · 3.4:1 | `#696969` · 3.4:1 |
| Nút chính | `color.action.primary` | `#f2b741` | `#ce9b34` |
| Chữ trên nút | `color.action.on-primary` | `#111111` · 10.5:1 | `#0f0f0f` · 7.6:1 |
| Link | `color.text.link` | `#9a6400` · 5.0:1 | `#dfaf56` · 9.1:1 |

Quan sát ở: chipotle.com, chotot.com, classpass.com, kenh14.vn, thuvienphapluat.vn.

### PAL-09 · Nền tối, nhấn xanh lá (5 site)

Ngành hay gặp: insurance (1), entertainment (1), food-beverage (1), saas (1).

| Vai trò | Token | Tối (đo được) | Sáng (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#17171a` | `#ffffff` |
| Mặt | `color.surface.default` | `#27272a` | `#f6f6fb` |
| Chữ chính | `color.text.default` | `#e8e8e8` · 14.6:1 | `#1b1b1b` · 17.2:1 |
| Chữ phụ | `color.text.muted` | `#929292` · 5.7:1 | `#636363` · 6.0:1 |
| Viền | `color.border.default` | `#2f2f32` · 1.3:1 (trang trí) | `#dddde2` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#747478` · 3.8:1 | `#86868a` · 3.6:1 |
| Nút chính | `color.action.primary` | `#25823f` | `#1e7d3a` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 4.8:1 | `#ffffff` · 5.2:1 |
| Link | `color.text.link` | `#4aa25d` · 5.6:1 | `#1e7d3a` · 5.2:1 |

Quan sát ở: hippo.com, letterboxd.com, shakeshack.com, supabase.com, ticketbox.vn.

### PAL-10 · Nền sáng lạnh, nhấn xanh dương (4 site)

Ngành hay gặp: healthcare (3), government (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#e5f0f9` | `#0f1519` |
| Mặt | `color.surface.default` | `#eef1f6` | `#171d21` |
| Chữ chính | `color.text.default` | `#1f2023` · 14.1:1 | `#e6e8ec` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#696969` · 4.7:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#c6cfd7` · 1.4:1 (trang trí) | `#2b3136` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#808990` · 3.1:1 | `#636a6f` · 3.3:1 |
| Nút chính | `color.action.primary` | `#194a9d` | `#74a4f6` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 8.4:1 | `#0c1013` · 7.6:1 |
| Link | `color.text.link` | `#194a9d` · 7.2:1 | `#8ab8ff` · 9.1:1 |

Quan sát ở: hellobacsi.com, medlatec.vn, nhathuoclongchau.com.vn, usa.gov.

### PAL-11 · Nền sáng ấm, nhấn cam (4 site)

Ngành hay gặp: food-beverage (1), fintech (1), travel (1), logistics (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#f8f5ef` | `#16140f` |
| Mặt | `color.surface.default` | `#fffdfa` | `#1e1b17` |
| Chữ chính | `color.text.default` | `#373737` · 10.9:1 | `#e8e8e8` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#6d6d6d` · 4.8:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#dad8d3` · 1.3:1 (trang trí) | `#32302b` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#8e8d88` · 3.1:1 | `#6b6963` · 3.4:1 |
| Nút chính | `color.action.primary` | `#bd413d` | `#eb827a` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 5.3:1 | `#110f0b` · 7.3:1 |
| Link | `color.text.link` | `#bd413d` · 4.8:1 | `#fb988f` · 8.8:1 |

Quan sát ở: highlandscoffee.com.vn, monzo.com, thehoxton.com, viettelpost.com.vn.

### PAL-12 · Nền trắng, nhấn chàm (4 site)

Ngành hay gặp: productivity (1), education (1), saas (1), fintech (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#ffffff` | `#141414` |
| Mặt | `color.surface.default` | `#f7fafb` | `#1c1c1c` |
| Chữ chính | `color.text.default` | `#111721` · 18.0:1 | `#e4e8ef` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#6c6f6f` · 5.1:1 | `#a8abab` · 8.0:1 |
| Viền | `color.border.default` | `#d9dadc` · 1.4:1 (trang trí) | `#303030` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#8d8e90` · 3.3:1 | `#696969` · 3.4:1 |
| Nút chính | `color.action.primary` | `#5547b0` | `#9c98f3` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 7.2:1 | `#0f0f0f` · 7.5:1 |
| Link | `color.text.link` | `#5547b0` · 7.2:1 | `#afacff` · 8.9:1 |

Quan sát ở: github.com, khanacademy.org, stripe.com, timo.vn.

### PAL-13 · Nền trắng, nhấn đỏ (4 site)

Ngành hay gặp: travel (1), insurance (1), ecommerce-general (1), recruitment-hr (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#fbfbfb` | `#141414` |
| Mặt | `color.surface.default` | `#f8f8f8` | `#1c1c1c` |
| Chữ chính | `color.text.default` | `#242526` · 14.8:1 | `#e7e8e9` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#6e6e6e` · 4.9:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#d9d9da` · 1.4:1 (trang trí) | `#303030` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#8d8d8e` · 3.2:1 | `#696969` · 3.4:1 |
| Nút chính | `color.action.primary` | `#c4476c` | `#e88099` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 4.7:1 | `#0f0f0f` · 7.3:1 |
| Link | `color.text.link` | `#bf4268` · 4.8:1 | `#f896ac` · 8.7:1 |

Quan sát ở: airbnb.com, lemonade.com, tiki.vn, wellfound.com.

### PAL-14 · Nền sáng trung tính, nhấn đen/trắng (không màu nhấn) (3 site)

Ngành hay gặp: home-furniture (1), saas (1), ai (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#f2f2f2` | `#141414` |
| Mặt | `color.surface.default` | `#ffffff` | `#1c1c1c` |
| Chữ chính | `color.text.default` | `#000000` · 18.8:1 | `#e8e8e8` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#6d6d6d` · 4.6:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#c6c6c6` · 1.5:1 (trang trí) | `#303030` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#898989` · 3.1:1 | `#696969` · 3.4:1 |
| Nút chính | `color.action.primary` | `#000000` | `#e8e8e8` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 21.0:1 | `#141414` · 15.0:1 |
| Link | `color.text.link` | `#000000` · 18.8:1 | `#e8e8e8` · 15.0:1 |

Quan sát ở: hay.com, notion.com, openai.com.

### PAL-15 · Nền sáng trung tính, nhấn xanh dương (3 site)

Ngành hay gặp: hardware (1), government (1), food-beverage (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#f5f5f5` | `#141414` |
| Mặt | `color.surface.default` | `#f5f5f5` | `#1c1c1c` |
| Chữ chính | `color.text.default` | `#313131` · 11.9:1 | `#e8e8e8` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#6d6d6d` · 4.7:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#d7d7d7` · 1.3:1 (trang trí) | `#303030` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#8c8c8c` · 3.1:1 | `#696969` · 3.4:1 |
| Nút chính | `color.action.primary` | `#1b3052` | `#8ca6cf` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 13.2:1 | `#0f0f0f` · 7.7:1 |
| Link | `color.text.link` | `#1b3052` · 12.1:1 | `#9eb9e3` · 9.2:1 |

Quan sát ở: apple.com, canada.ca, pizza4ps.com.

### PAL-16 · Nền sáng trung tính, nhấn xanh lơ (3 site)

Ngành hay gặp: food-beverage (1), media (1), travel (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#f1f1f1` | `#141414` |
| Mặt | `color.surface.default` | `#f6f6f6` | `#1c1c1c` |
| Chữ chính | `color.text.default` | `#292929` · 12.9:1 | `#e8e8e8` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#525252` · 6.9:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#d2d2d2` · 1.3:1 (trang trí) | `#303030` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#878787` · 3.2:1 | `#696969` · 3.4:1 |
| Nút chính | `color.action.primary` | `#10789f` | `#58b0da` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 5.0:1 | `#0f0f0f` · 7.9:1 |
| Link | `color.text.link` | `#04749a` · 4.7:1 | `#6bc4ee` · 9.4:1 |

Quan sát ở: dominos.com, thanhnien.vn, vietnamairlines.com.

### PAL-17 · Nền sáng ấm, nhấn xanh ngọc (3 site)

Ngành hay gặp: legal (1), food-beverage (1), pets (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#f4f2ed` | `#151410` |
| Mặt | `color.surface.default` | `#ede8d9` | `#1d1c18` |
| Chữ chính | `color.text.default` | `#0c1512` · 16.6:1 | `#e2eae7` · 15.1:1 |
| Chữ phụ | `color.text.muted` | `#646464` · 5.3:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#cfcfca` · 1.4:1 (trang trí) | `#32302c` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#80807b` · 3.5:1 | `#6a6964` · 3.4:1 |
| Nút chính | `color.action.primary` | `#377266` | `#77b2a5` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 5.6:1 | `#110f0c` · 7.9:1 |
| Link | `color.text.link` | `#326e62` · 5.3:1 | `#89c6b8` · 9.5:1 |

Quan sát ở: legalzoom.com, sweetgreen.com, thefarmersdog.com.

### PAL-18 · Nền trắng, nhấn hồng (3 site)

Ngành hay gặp: ecommerce-general (1), fintech (1), recruitment-hr (1).

| Vai trò | Token | Sáng (đo được) | Tối (sinh theo THM) |
|---|---|---|---|
| Nền | `color.bg.default` | `#ffffff` | `#141414` |
| Mặt | `color.surface.default` | `#faf9fa` | `#1c1c1c` |
| Chữ chính | `color.text.default` | `#191919` · 17.6:1 | `#e8e8e8` · 15.0:1 |
| Chữ phụ | `color.text.muted` | `#717171` · 4.9:1 | `#ababab` · 8.0:1 |
| Viền | `color.border.default` | `#dadada` · 1.4:1 (trang trí) | `#303030` · 1.4:1 (trang trí) |
| Viền input | `color.border.strong` | `#8e8e8e` · 3.3:1 | `#696969` · 3.4:1 |
| Nút chính | `color.action.primary` | `#b94885` | `#e181b0` |
| Chữ trên nút | `color.action.on-primary` | `#ffffff` · 4.9:1 | `#0f0f0f` · 7.3:1 |
| Link | `color.text.link` | `#b94885` · 4.9:1 | `#f197c2` · 8.7:1 |

Quan sát ở: lazada.vn, momo.vn, rippling.com.

## Quy tắc khi dùng kho màu

- **PHẢI** giữ một màu nhấn cho hành động chính; màu trạng thái (success, warning, danger, info) lấy từ token chuẩn, không lấy từ bảng.
- **PHẢI** kiểm contrast lại sau khi thay màu brand (`COL-04`).
- **KHÔNG** lấy bảng nền tối rồi thêm màu neon hay glow cho "công nghệ"; làm dark mode theo `COL-05`.
- **KHÔNG** thêm gradient vào bảng: nếu cần gradient thì phải thuộc 5 trường hợp của `COL-06`.
- **NÊN** dùng bảng "không màu nhấn" (nút đen/trắng) cho thời trang, kiến trúc, agency, sản phẩm cao cấp.
- Biểu đồ dùng bộ màu dữ liệu an toàn mù màu (`COL-10`), không lấy màu nhấn làm series duy nhất.

Số đo từng site: `docs/dataset/sites.csv`. Ghi chú bố cục: `docs/dataset/visual-notes.jsonl`. Cách đo: `pipeline/collect/dataset_capture.py`; dựng lại file này: `python tools/build_color_library.py`.
