# 04 · Lưới, spacing, bo góc, elevation (GRD)

---

## GRD-01 · Thang spacing 4/8 — PHẢI
**Luật.** Mọi khoảng cách (padding, margin, gap) và kích thước thành phần lấy từ thang bội số **4**, ưu tiên bội số **8** cho khoảng lớn: 4 · 8 · 12 · 16 · 20 · 24 · 32 · 40 · 48 · 64 · 80 · 96 · 128 (token `space.1`…`space.32`). Ngoại lệ hợp lệ: viền 1px, nét icon, độ lệch quang học ≤ 2px có ghi chú.
**Cách chọn.** Bên trong thành phần nhỏ (icon–chữ trong nút): 4–8. Trong card/ô: 12–24. Giữa các khối: 24–48. Giữa section trang: 64–128.
**Sai.** padding 13px, gap 18px, margin 37px — mỗi chỗ một số.
**Kiểm.** Lọc mọi giá trị khoảng cách đã render; giá trị không chia hết cho 4 phải có lý do.
**Nguồn.** [Material Design — Spacing methods (lưới 8dp, 4dp cho thành phần nhỏ)](https://m2.material.io/design/layout/spacing-methods.html) · [Microsoft — Spacing and sizes (Windows, bội số 4 epx)](https://learn.microsoft.com/en-us/windows/apps/design/style/spacing) · [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout)

## GRD-02 · Lưới cột theo breakpoint — PHẢI
**Luật.** Bố cục web dựa trên lưới cột co giãn, có lề ngoài (margin) và rãnh (gutter) cố định theo khoảng màn:

| Khoảng | Bề rộng (CSS px) | Cột | Lề ngoài | Rãnh | Ghi chú |
|---|---|---|---|---|---|
| compact (phone) | < 600 | 4 | 16 | 16 | 1 cột nội dung; Android "compact" |
| medium (tablet dọc, foldable) | 600–839 | 8 | 24 | 24 | 2 cột, có thể thêm navigation rail |
| expanded (tablet ngang, laptop nhỏ) | 840–1199 | 12 | 24–32 | 24 | list–detail, sidebar |
| large / desktop | ≥ 1200 | 12 | auto (max-width 1200–1320) | 24–32 | nội dung giới hạn bề rộng |

Container đọc chữ giới hạn ~ 680–760px (TYP-03). Không kéo giãn layout phone lên desktop (`anti.stretched-phone-layout`); desktop dùng thêm cột, không phóng to phần tử.
**Breakpoint theo nội dung**, không theo tên thiết bị: đặt breakpoint ở chỗ layout bắt đầu vỡ. Container query cho component tái sử dụng.
**Nguồn.** [Android — Window size classes](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes) · [Material Design — Responsive layout grid](https://m2.material.io/design/layout/responsive-layout-grid.html) · [Android — Design an adaptive layout with Material (codelab)](https://developer.android.com/codelabs/adaptive-material-guidance)

## GRD-03 · Baseline grid và nhịp dọc — NÊN
**Luật.** Line-height nhân với cỡ chữ cho ra bội số của 4 (ví dụ 16 × 1.5 = 24, 14 × 1.43 ≈ 20, 20 × 1.4 = 28). Khoảng cách dọc giữa các khối chữ cũng là bội số 4/8. Kết quả: mọi dòng chữ trong các cột cạnh nhau nằm trên cùng "đường kẻ" vô hình, trang trông ngay ngắn.
**Thực hành web.** Không cần ép từng dòng khớp baseline tuyệt đối (CSS khó làm), nhưng **line-height và margin dọc phải từ thang 4** (`text-box-trim` khi trình duyệt hỗ trợ để bỏ khoảng thừa trên/dưới chữ).
**Sai.** body 15px line-height 1.37 (=20.55px) cạnh cột 16px line-height 1.5 → hai cột lệch nhau dần.
**Nguồn.** [Material Design — Spacing methods (baseline 4dp)](https://m2.material.io/design/layout/spacing-methods.html) · [Butterick — Line spacing](https://practicaltypography.com/line-spacing.html)

## GRD-04 · Bo góc theo thang, lồng nhau phải khớp — PHẢI
**Luật.**
- Dùng 4–5 mức bo: `radius.sm` 4–6 (input, tag), `radius.md` 8 (nút, ô), `radius.lg` 12–16 (card, sheet), `radius.xl` 20–28 (modal lớn, ảnh hero), `radius.pill` (chip, nút tròn). Cả sản phẩm theo **một tính cách**: vuông vức (≤ 4) cho công cụ chuyên nghiệp/chính phủ, mềm (8–16) cho tiêu dùng.
- **Bo lồng nhau**: bo trong = bo ngoài − padding (`r_trong = r_ngoài − khoảng cách`). Card bo 16, padding 8 → ảnh bên trong bo 8.
- Thành phần cùng cấp có cùng bo; không trộn nút pill với nút vuông trên cùng màn.
**Sai.** Card 24px chứa ảnh 24px cách mép 8px (góc trong trông "phình"); nút 6px, input 12px, card 20px lộn xộn.
**Nguồn.** [Material 3 — Shape: corner radius scale](https://m3.material.io/styles/shape/corner-radius-scale) · [Apple HIG — Layout (concentric corners)](https://developer.apple.com/design/human-interface-guidelines/layout)

## GRD-05 · Shadow và elevation theo cấp — PHẢI
**Luật.**
- Tối đa **4–5 cấp** độ cao, mỗi cấp gắn với loại lớp: 0 nền phẳng · 1 card nằm trên nền · 2 thành phần đang kéo/hover nổi · 3 menu, popover, dropdown · 4 dialog, sheet.
- Bóng **trung tính** (đen/xám, pha nhẹ hue nền), độ mờ thấp (4–16%), hai lớp (một bóng gần sắc, một bóng xa mềm) trông thật hơn một lớp đậm.
- Nguồn sáng một hướng (từ trên xuống): bóng đổ xuống dưới (offset-y dương), không lệch ngang tuỳ ý.
- Dark mode: giảm/bỏ bóng, dùng surface sáng hơn + viền mảnh (COL-05).
- Một khối hoặc có **viền** hoặc có **bóng** để tách nền, hiếm khi cần cả hai đậm.
**Sai.** Mọi card bóng `0 10px 40px rgba(0,0,0,.25)`; bóng màu tím; bóng cho cả chữ.
**Nguồn.** [Material 3 — Elevation](https://m3.material.io/styles/elevation/overview) · [Fluent 2 — Elevation](https://fluent2.microsoft.design/elevation) · [Apple HIG — Materials](https://developer.apple.com/design/human-interface-guidelines/materials)

## GRD-06 · Kích thước thành phần và vùng chạm — PHẢI
**Luật.** Chiều cao điều khiển theo thang: 32 (dày, desktop), 40 (mặc định web), 48 (touch, form mobile). Vùng chạm tối thiểu: **24×24 CSS px** (WCAG 2.5.8 AA), **44×44 pt** (Apple), **48×48 dp** (Material). Phần tử nhìn nhỏ hơn vẫn có vùng chạm đủ bằng padding/pseudo-element; khoảng cách giữa hai đích chạm đủ để không bấm nhầm.
**Nguồn.** [WCAG 2.2 — 2.5.8 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) · [Apple HIG — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) · [Material 3 — Accessibility: designing for touch targets](https://m3.material.io/foundations/designing/structure)

## GRD-07 · Viền mảnh, nhất quán — NÊN
**Luật.** Viền 1px là mặc định (`border.subtle` cho chia vùng, `border.default` cho card, `border.strong` ≥ 3:1 cho input). 2px chỉ cho trạng thái (focus, chọn, lỗi). Không viền dày 3–4px trang trí trừ hướng neo-brutalism có chủ đích.
**Nguồn.** [WCAG 2.2 — 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

---
Ảnh minh họa: `examples/grd-spacing.webp`, `examples/grd-nested-radius.webp`, `examples/grd-elevation.webp`.
