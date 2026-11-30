# Critique — /tmp/claude-0/ab/A-dental/index.html

**Điểm máy: 63/100 (D) — CHƯA ĐẠT** (đạt = ≥ 85 và không còn lỗi critical/major)

| Phần | Điểm |
|---|---|
| polish | 39 |
| ux | 100 |
| responsive | 100 |
| targets | 0 |
| runtime | 100 |

## Sửa theo thứ tự (40)
1. [major] polish/type-scale (phone/light): 11 cỡ chữ khác nhau → gom về thang token font.size.* (≤ 7 cỡ / màn hình) · vd: 11; 12
2. [major] polish/text-contrast (phone/light): 18 đoạn chữ thiếu contrast trên nền thật → đổi sang color.text.default/muted hoặc nền tối/sáng hơn; kiểm `uid check contrast` · vd: small “Nha khoa gia đình · Đà Nẵng” 4.21:1 < 4.5; b “Tháng 12” 2.43:1 < 4.5
3. [major] polish/type-scale (phone/dark): 11 cỡ chữ khác nhau → gom về thang token font.size.* (≤ 7 cỡ / màn hình) · vd: 11; 12
4. [major] polish/text-contrast (phone/dark): 8 đoạn chữ thiếu contrast trên nền thật → đổi sang color.text.default/muted hoặc nền tối/sáng hơn; kiểm `uid check contrast` · vd: span “TH” 2.88:1 < 4.5; span “MN” 3.87:1 < 4.5
5. [major] polish/type-scale (desktop/light): 12 cỡ chữ khác nhau → gom về thang token font.size.* (≤ 7 cỡ / màn hình) · vd: 11; 12
6. [major] polish/text-contrast (desktop/light): 18 đoạn chữ thiếu contrast trên nền thật → đổi sang color.text.default/muted hoặc nền tối/sáng hơn; kiểm `uid check contrast` · vd: small “Nha khoa gia đình · Đà Nẵng” 4.21:1 < 4.5; b “Tháng 12” 2.43:1 < 4.5
7. [major] polish/type-scale (desktop/dark): 12 cỡ chữ khác nhau → gom về thang token font.size.* (≤ 7 cỡ / màn hình) · vd: 11; 12
8. [major] polish/text-contrast (desktop/dark): 8 đoạn chữ thiếu contrast trên nền thật → đổi sang color.text.default/muted hoặc nền tối/sáng hơn; kiểm `uid check contrast` · vd: span “TH” 2.88:1 < 4.5; span “MN” 3.87:1 < 4.5
9. [major] vùng chạm 73x23 < 24px: <a> “Đặt lịch”
10. [major] vùng chạm 106x17 < 24px: <a> “0236 3888 123”
11. [minor] polish/font-weights (phone/light): 6 độ đậm → dùng 2–3 weight (400/500|600/700) · vd: 400; 500
12. [minor] polish/spacing-grid (phone/light): 13% khoảng cách lệch thang 4px → dùng token space.* · vd: b paddingRight=9; b paddingLeft=9
13. [minor] polish/surface-colors (phone/light): 12 màu nền → gom về color.bg.* / color.surface.* / status-bg · vd: rgb(255, 255, 255); rgb(242, 239, 233)
14. [minor] polish/icon-sizes (phone/light): icon 7 cỡ → size.icon.sm/md/lg · vd: 22x22; 20x20
15. [minor] polish/tiny-text (phone/light): 6 chữ < 12px → tối thiểu 12px (chú thích), 14–16px nội dung · vd: small 11.52px; small 11.4667px
16. [minor] polish/alignment (phone/light): 2 cặp mép trái lệch 1–6px → căn về cùng cột lưới / cùng padding container · vd: 41px vs 43px; 45px vs 48px
17. [minor] polish/hardcoded-color (phone/light): 22 chỗ viết cứng màu trong CSS → thay bằng var(--color-…) từ token · vd: background:#6bd6c0; color:#ffb595
18. [minor] polish/font-weights (phone/dark): 6 độ đậm → dùng 2–3 weight (400/500|600/700) · vd: 400; 500
19. [minor] polish/spacing-grid (phone/dark): 13% khoảng cách lệch thang 4px → dùng token space.* · vd: b paddingRight=9; b paddingLeft=9
20. [minor] polish/text-colors (phone/dark): 10 màu chữ → giới hạn ở color.text.{default,muted,subtle,link,inverse} + status · vd: rgb(236, 242, 239); rgb(188, 202, 197)
21. [minor] polish/surface-colors (phone/dark): 12 màu nền → gom về color.bg.* / color.surface.* / status-bg · vd: rgb(21, 33, 30); rgb(26, 40, 37)
22. [minor] polish/icon-sizes (phone/dark): icon 7 cỡ → size.icon.sm/md/lg · vd: 22x22; 20x20
23. [minor] polish/tiny-text (phone/dark): 6 chữ < 12px → tối thiểu 12px (chú thích), 14–16px nội dung · vd: small 11.52px; small 11.4667px
24. [minor] polish/alignment (phone/dark): 2 cặp mép trái lệch 1–6px → căn về cùng cột lưới / cùng padding container · vd: 41px vs 43px; 45px vs 48px
25. [minor] polish/hardcoded-color (phone/dark): 22 chỗ viết cứng màu trong CSS → thay bằng var(--color-…) từ token · vd: background:#6bd6c0; color:#ffb595
26. [minor] polish/font-weights (desktop/light): 7 độ đậm → dùng 2–3 weight (400/500|600/700) · vd: 400; 500
27. [minor] polish/spacing-grid (desktop/light): 12% khoảng cách lệch thang 4px → dùng token space.* · vd: b paddingRight=9; b paddingLeft=9
28. [minor] polish/surface-colors (desktop/light): 12 màu nền → gom về color.bg.* / color.surface.* / status-bg · vd: rgb(255, 255, 255); rgb(242, 239, 233)
29. [minor] polish/icon-sizes (desktop/light): icon 7 cỡ → size.icon.sm/md/lg · vd: 22x22; 18x18
30. [minor] polish/tiny-text (desktop/light): 6 chữ < 12px → tối thiểu 12px (chú thích), 14–16px nội dung · vd: small 11.52px; small 11.4667px
31. [minor] polish/alignment (desktop/light): 5 cặp mép trái lệch 1–6px → căn về cùng cột lưới / cùng padding container · vd: 103px vs 105px; 105px vs 107px
32. [minor] polish/hardcoded-color (desktop/light): 22 chỗ viết cứng màu trong CSS → thay bằng var(--color-…) từ token · vd: background:#6bd6c0; color:#ffb595
33. [minor] polish/font-weights (desktop/dark): 7 độ đậm → dùng 2–3 weight (400/500|600/700) · vd: 400; 500
34. [minor] polish/spacing-grid (desktop/dark): 12% khoảng cách lệch thang 4px → dùng token space.* · vd: b paddingRight=9; b paddingLeft=9
35. [minor] polish/text-colors (desktop/dark): 10 màu chữ → giới hạn ở color.text.{default,muted,subtle,link,inverse} + status · vd: rgb(236, 242, 239); rgb(188, 202, 197)
36. [minor] polish/surface-colors (desktop/dark): 12 màu nền → gom về color.bg.* / color.surface.* / status-bg · vd: rgb(21, 33, 30); rgb(26, 40, 37)
37. [minor] polish/icon-sizes (desktop/dark): icon 7 cỡ → size.icon.sm/md/lg · vd: 22x22; 18x18
38. [minor] polish/tiny-text (desktop/dark): 6 chữ < 12px → tối thiểu 12px (chú thích), 14–16px nội dung · vd: small 11.52px; small 11.4667px
39. [minor] polish/alignment (desktop/dark): 5 cặp mép trái lệch 1–6px → căn về cùng cột lưới / cùng padding container · vd: 103px vs 105px; 105px vs 107px
40. [minor] polish/hardcoded-color (desktop/dark): 22 chỗ viết cứng màu trong CSS → thay bằng var(--color-…) từ token · vd: background:#6bd6c0; color:#ffb595

## Agent tự nhìn (bắt buộc)
Mở từng ảnh dưới đây và trả lời 8 câu; câu nào “không” → thêm vào danh sách sửa:

- `/tmp/claude-0/ab-crit/A-dental/phone-light.png`
- `/tmp/claude-0/ab-crit/A-dental/phone-dark.png`
- `/tmp/claude-0/ab-crit/A-dental/desktop-light.png`
- `/tmp/claude-0/ab-crit/A-dental/desktop-dark.png`

1. **Tiêu điểm 3 giây** — Nhìn ảnh desktop 3 giây: mắt rơi vào đâu đầu tiên? Có đúng thứ quan trọng nhất (tiêu đề/CTA/KPI chính) không?
2. **Một hành động chính** — Mỗi vùng chỉ một nút nổi bật nhất; các nút khác lùi về secondary/ghost?
3. **Nhịp khoảng trắng** — Khoảng cách trong nhóm < giữa các nhóm < giữa các section? Có chỗ chật hoặc hổng bất thường?
4. **Thẳng hàng** — Kẻ thước dọc ở mép trái nội dung: tiêu đề, đoạn văn, card, nút có cùng mép không?
5. **Tiết chế màu** — Ngoài màu trung tính chỉ 1 màu nhấn (+ màu trạng thái)? Màu nhấn dùng cho thứ quan trọng?
6. **Phân cấp chữ** — Phân biệt rõ 3 cấp: tiêu đề / nội dung / phụ — bằng cỡ + độ đậm + màu, không chỉ một yếu tố?
7. **Chi tiết hoàn thiện** — Icon cùng nét/cỡ, viền mảnh đồng nhất, bóng nhẹ cùng hướng, số liệu canh phải tabular, không chữ bị cắt?
8. **Mobile là thiết kế riêng** — Ảnh phone: điều hướng đúng kiểu (tab bar/sheet), chạm ≥ 44px, không chỉ là desktop bị bóp nhỏ?

Sửa xong chạy lại `uid critique` (tối đa 2–3 vòng). Ghi điểm trước/sau vào Checklist của output.
