# Critique — /tmp/claude-0/ab/A-tour/index.html

**Điểm máy: 64/100 (D) — CHƯA ĐẠT** (đạt = ≥ 85 và không còn lỗi critical/major)

| Phần | Điểm |
|---|---|
| polish | 27 |
| ux | 100 |
| responsive | 100 |
| targets | 70 |
| runtime | 100 |

## Sửa theo thứ tự (47)
1. [major] polish/type-scale (phone/light): 12 cỡ chữ khác nhau → gom về thang token font.size.* (≤ 7 cỡ / màn hình) · vd: 9; 11
2. [major] polish/spacing-grid (phone/light): 17% giá trị khoảng cách lệch thang 4px → dùng token space.* (bội 4) · vd: h1#hero-title marginTop=18; p.lede marginBottom=26
3. [major] polish/text-contrast (phone/light): 20 đoạn chữ thiếu contrast trên nền thật → đổi sang color.text.default/muted hoặc nền tối/sáng hơn; kiểm `uid check contrast` · vd: a.btn.btn-primary “Đặt tour” 4.25:1 < 4.5; a.btn.btn-primary “Chọn ngày & xem giá” 4.25:1 < 4.5
4. [major] polish/type-scale (phone/dark): 12 cỡ chữ khác nhau → gom về thang token font.size.* (≤ 7 cỡ / màn hình) · vd: 9; 11
5. [major] polish/spacing-grid (phone/dark): 17% giá trị khoảng cách lệch thang 4px → dùng token space.* (bội 4) · vd: h1#hero-title marginTop=18; p.lede marginBottom=26
6. [major] polish/text-contrast (phone/dark): 3 đoạn chữ thiếu contrast trên nền thật → đổi sang color.text.default/muted hoặc nền tối/sáng hơn; kiểm `uid check contrast` · vd: span.avatar “TH” 2.59:1 < 4.5; span.avatar “MQ” 1.72:1 < 4.5
7. [major] polish/type-scale (desktop/light): 11 cỡ chữ khác nhau → gom về thang token font.size.* (≤ 7 cỡ / màn hình) · vd: 10; 12
8. [major] polish/spacing-grid (desktop/light): 22% giá trị khoảng cách lệch thang 4px → dùng token space.* (bội 4) · vd: small marginTop=3; h1#hero-title marginTop=18
9. [major] polish/text-contrast (desktop/light): 19 đoạn chữ thiếu contrast trên nền thật → đổi sang color.text.default/muted hoặc nền tối/sáng hơn; kiểm `uid check contrast` · vd: a.btn.btn-primary “Đặt tour” 4.25:1 < 4.5; a.btn.btn-primary “Chọn ngày & xem giá” 4.25:1 < 4.5
10. [major] polish/type-scale (desktop/dark): 11 cỡ chữ khác nhau → gom về thang token font.size.* (≤ 7 cỡ / màn hình) · vd: 10; 12
11. [major] polish/spacing-grid (desktop/dark): 22% giá trị khoảng cách lệch thang 4px → dùng token space.* (bội 4) · vd: small marginTop=3; h1#hero-title marginTop=18
12. [major] polish/text-contrast (desktop/dark): 3 đoạn chữ thiếu contrast trên nền thật → đổi sang color.text.default/muted hoặc nền tối/sáng hơn; kiểm `uid check contrast` · vd: span.avatar “TH” 2.59:1 < 4.5; span.avatar “MQ” 1.72:1 < 4.5
13. [major] vùng chạm 13x13 < 24px: <input> “”
14. [minor] polish/font-weights (phone/light): 7 độ đậm → dùng 2–3 weight (400/500|600/700) · vd: 400; 500
15. [minor] polish/text-colors (phone/light): 8 màu chữ → giới hạn ở color.text.{default,muted,subtle,link,inverse} + status · vd: rgb(92, 111, 107); rgb(16, 48, 45)
16. [minor] polish/surface-colors (phone/light): 12 màu nền → gom về color.bg.* / color.surface.* / status-bg · vd: rgb(255, 255, 255); rgb(201, 89, 42)
17. [minor] polish/radius-family (phone/light): 7 bán kính bo góc → 1 họ radius ≤ 4 cấp (radius.sm/md/lg/pill) · vd: 9px; 10px
18. [minor] polish/shadow-family (phone/light): 6 kiểu bóng → dùng shadow.1–4 · vd: color(srgb 0.788235 0.34902 0.164706 / 0.7) 0px 6px 18px -6px; rgba(16, 48, 45, 0.06) 0px 1px 2px 0px, rgba(16, 48, 45, 0.14) 0px 8px 24px -6px
19. [minor] polish/icon-sizes (phone/light): icon 5 cỡ → size.icon.sm/md/lg · vd: 22x22; 20x20
20. [minor] polish/tiny-text (phone/light): 35 chữ < 12px → tối thiểu 12px (chú thích), 14–16px nội dung · vd: th 11px; th.num 11px
21. [minor] polish/hardcoded-color (phone/light): 10 chỗ viết cứng màu trong CSS → thay bằng var(--color-…) từ token · vd: /* Illustration palette */
    --sky-1: #f9d9b8; color: #2a1206
22. [minor] polish/font-weights (phone/dark): 7 độ đậm → dùng 2–3 weight (400/500|600/700) · vd: 400; 500
23. [minor] polish/text-colors (phone/dark): 9 màu chữ → giới hạn ở color.text.{default,muted,subtle,link,inverse} + status · vd: rgb(147, 170, 164); rgb(231, 239, 234)
24. [minor] polish/surface-colors (phone/dark): 14 màu nền → gom về color.bg.* / color.surface.* / status-bg · vd: rgb(18, 34, 31); rgb(242, 148, 103)
25. [minor] polish/radius-family (phone/dark): 7 bán kính bo góc → 1 họ radius ≤ 4 cấp (radius.sm/md/lg/pill) · vd: 9px; 10px
26. [minor] polish/shadow-family (phone/dark): 6 kiểu bóng → dùng shadow.1–4 · vd: color(srgb 0.94902 0.580392 0.403922 / 0.7) 0px 6px 18px -6px; rgba(0, 0, 0, 0.35) 0px 1px 2px 0px, rgba(0, 0, 0, 0.6) 0px 10px 28px -8px
27. [minor] polish/icon-sizes (phone/dark): icon 5 cỡ → size.icon.sm/md/lg · vd: 22x22; 20x20
28. [minor] polish/tiny-text (phone/dark): 35 chữ < 12px → tối thiểu 12px (chú thích), 14–16px nội dung · vd: th 11px; th.num 11px
29. [minor] polish/hardcoded-color (phone/dark): 10 chỗ viết cứng màu trong CSS → thay bằng var(--color-…) từ token · vd: /* Illustration palette */
    --sky-1: #f9d9b8; color: #2a1206
30. [minor] polish/font-weights (desktop/light): 7 độ đậm → dùng 2–3 weight (400/500|600/700) · vd: 400; 500
31. [minor] polish/text-colors (desktop/light): 8 màu chữ → giới hạn ở color.text.{default,muted,subtle,link,inverse} + status · vd: rgb(92, 111, 107); rgb(16, 48, 45)
32. [minor] polish/surface-colors (desktop/light): 12 màu nền → gom về color.bg.* / color.surface.* / status-bg · vd: rgb(255, 255, 255); rgb(201, 89, 42)
33. [minor] polish/radius-family (desktop/light): 6 bán kính bo góc → 1 họ radius ≤ 4 cấp (radius.sm/md/lg/pill) · vd: 10px; 11px
34. [minor] polish/shadow-family (desktop/light): 5 kiểu bóng → dùng shadow.1–4 · vd: color(srgb 0.788235 0.34902 0.164706 / 0.7) 0px 6px 18px -6px; rgba(16, 48, 45, 0.06) 0px 1px 2px 0px, rgba(16, 48, 45, 0.14) 0px 8px 24px -6px
35. [minor] polish/icon-sizes (desktop/light): icon 5 cỡ → size.icon.sm/md/lg · vd: 22x22; 20x20
36. [minor] polish/line-length (desktop/light): 5 khối chữ > 90 ký tự/dòng → max-width ~65–75ch cho đoạn văn · vd: p ~94; p ~94
37. [minor] polish/tiny-text (desktop/light): 34 chữ < 12px → tối thiểu 12px (chú thích), 14–16px nội dung · vd: small 11.5px; span.p 9.5px
38. [minor] polish/hardcoded-color (desktop/light): 10 chỗ viết cứng màu trong CSS → thay bằng var(--color-…) từ token · vd: /* Illustration palette */
    --sky-1: #f9d9b8; color: #2a1206
39. [minor] polish/font-weights (desktop/dark): 7 độ đậm → dùng 2–3 weight (400/500|600/700) · vd: 400; 500
40. [minor] polish/text-colors (desktop/dark): 9 màu chữ → giới hạn ở color.text.{default,muted,subtle,link,inverse} + status · vd: rgb(147, 170, 164); rgb(231, 239, 234)
41. [minor] polish/surface-colors (desktop/dark): 14 màu nền → gom về color.bg.* / color.surface.* / status-bg · vd: rgb(18, 34, 31); rgb(242, 148, 103)
42. [minor] polish/radius-family (desktop/dark): 6 bán kính bo góc → 1 họ radius ≤ 4 cấp (radius.sm/md/lg/pill) · vd: 10px; 11px
43. [minor] polish/shadow-family (desktop/dark): 5 kiểu bóng → dùng shadow.1–4 · vd: color(srgb 0.94902 0.580392 0.403922 / 0.7) 0px 6px 18px -6px; rgba(0, 0, 0, 0.35) 0px 1px 2px 0px, rgba(0, 0, 0, 0.6) 0px 10px 28px -8px
44. [minor] polish/icon-sizes (desktop/dark): icon 5 cỡ → size.icon.sm/md/lg · vd: 22x22; 20x20
45. [minor] polish/line-length (desktop/dark): 5 khối chữ > 90 ký tự/dòng → max-width ~65–75ch cho đoạn văn · vd: p ~94; p ~94
46. [minor] polish/tiny-text (desktop/dark): 34 chữ < 12px → tối thiểu 12px (chú thích), 14–16px nội dung · vd: small 11.5px; span.p 9.5px
47. [minor] polish/hardcoded-color (desktop/dark): 10 chỗ viết cứng màu trong CSS → thay bằng var(--color-…) từ token · vd: /* Illustration palette */
    --sky-1: #f9d9b8; color: #2a1206

## Agent tự nhìn (bắt buộc)
Mở từng ảnh dưới đây và trả lời 8 câu; câu nào “không” → thêm vào danh sách sửa:

- `/tmp/claude-0/ab-crit/A-tour/phone-light.png`
- `/tmp/claude-0/ab-crit/A-tour/phone-dark.png`
- `/tmp/claude-0/ab-crit/A-tour/desktop-light.png`
- `/tmp/claude-0/ab-crit/A-tour/desktop-dark.png`

1. **Tiêu điểm 3 giây** — Nhìn ảnh desktop 3 giây: mắt rơi vào đâu đầu tiên? Có đúng thứ quan trọng nhất (tiêu đề/CTA/KPI chính) không?
2. **Một hành động chính** — Mỗi vùng chỉ một nút nổi bật nhất; các nút khác lùi về secondary/ghost?
3. **Nhịp khoảng trắng** — Khoảng cách trong nhóm < giữa các nhóm < giữa các section? Có chỗ chật hoặc hổng bất thường?
4. **Thẳng hàng** — Kẻ thước dọc ở mép trái nội dung: tiêu đề, đoạn văn, card, nút có cùng mép không?
5. **Tiết chế màu** — Ngoài màu trung tính chỉ 1 màu nhấn (+ màu trạng thái)? Màu nhấn dùng cho thứ quan trọng?
6. **Phân cấp chữ** — Phân biệt rõ 3 cấp: tiêu đề / nội dung / phụ — bằng cỡ + độ đậm + màu, không chỉ một yếu tố?
7. **Chi tiết hoàn thiện** — Icon cùng nét/cỡ, viền mảnh đồng nhất, bóng nhẹ cùng hướng, số liệu canh phải tabular, không chữ bị cắt?
8. **Mobile là thiết kế riêng** — Ảnh phone: điều hướng đúng kiểu (tab bar/sheet), chạm ≥ 44px, không chỉ là desktop bị bóp nhỏ?

Sửa xong chạy lại `uid critique` (tối đa 2–3 vòng). Ghi điểm trước/sau vào Checklist của output.
