# 07 · Chuyển động (MOT)

---

## MOT-01 · Thời lượng theo loại hiệu ứng — PHẢI
| Loại | Thời lượng | Ví dụ |
|---|---|---|
| Phản hồi tức thì | 50–100ms | đổi màu hover, ripple bắt đầu, checkbox |
| Thành phần nhỏ | 100–200ms | tooltip, toggle, chip, fade nhỏ |
| Thành phần vừa, vào/ra | 200–300ms | dropdown, toast, mở accordion |
| Lớp lớn, đi quãng xa | 300–500ms | dialog, sheet, chuyển trang, shared element |
| Trang trí / minh hoạ | ≤ 1000ms, chạy một lần | illustration onboarding |
**Luật.** Phần lớn UI nằm trong **150–300ms**. Thoát (exit) nhanh hơn vào (enter) ~20–30%. Quãng đường lớn hơn/vùng lớn hơn → lâu hơn một chút, nhưng không quá 500ms cho tương tác lặp lại. Phone ngắn hơn tablet/desktop một chút; watch ngắn nhất.
**Nguồn.** [NN/g — Executing UX Animations: Duration and Motion Characteristics](https://www.nngroup.com/articles/animation-duration/) · [Material 3 — Easing and duration tokens](https://m3.material.io/styles/motion/easing-and-duration/tokens-specs) · [Apple HIG — Motion](https://developer.apple.com/design/human-interface-guidelines/motion)

## MOT-02 · Easing đúng hướng — PHẢI
| Chuyển động | Easing | Token |
|---|---|---|
| Vào màn hình (xuất hiện) | giảm tốc (nhanh → chậm) | `motion.easing.emphasized-decelerate` ≈ `cubic-bezier(0.05, 0.7, 0.1, 1)` |
| Rời màn hình | tăng tốc (chậm → nhanh) | `motion.easing.emphasized-accelerate` ≈ `cubic-bezier(0.3, 0, 0.8, 0.15)` |
| Di chuyển/đổi kích thước trong màn | chuẩn | `motion.easing.standard` ≈ `cubic-bezier(0.2, 0, 0, 1)` |
| Thay đổi màu, độ mờ | chuẩn hoặc tuyến tính | |
| Vòng quay loading, tiến trình không xác định | tuyến tính | `linear` |
**Không** dùng `ease-in` cho phần tử xuất hiện (cảm giác chậm chạp lúc đầu). Hiệu ứng nảy (spring, overshoot) chỉ cho tương tác vật lý trực tiếp (kéo, thả), có chừng mực.
**Nguồn.** [Material 3 — Easing and duration](https://m3.material.io/styles/motion/easing-and-duration/tokens-specs) · [Fluent 2 — Motion](https://fluent2.microsoft.design/motion)

## MOT-03 · Mọi chuyển động phải có mục đích — PHẢI
Chuyển động hợp lệ khi nó: (1) **phản hồi** thao tác, (2) **chỉ hướng** — vật đến từ đâu, đi đâu (sheet trượt từ cạnh nó gắn), (3) **giữ liên tục** giữa hai trạng thái (shared element), (4) **thu hút chú ý** có kiểm soát (một lần, cho thông báo quan trọng), (5) **báo trạng thái** (tải, tiến trình).
**Không hợp lệ.** Mọi section "fade-up" khi cuộn; chữ gõ từng ký tự ở hero; parallax nhiều lớp; scroll-jacking (cướp cuộn); con trỏ tuỳ chỉnh đuổi theo chuột; số đếm chạy từ 0 cho mọi chỉ số; hiệu ứng lặp vô hạn ngoài loading.
**Chỉ animate `transform` và `opacity`** để mượt (không animate width/height/top/left cho chuyển động liên tục).
**Nguồn.** [NN/g — Scrolljacking 101](https://www.nngroup.com/articles/scrolljacking-101/) · [Apple HIG — Motion](https://developer.apple.com/design/human-interface-guidelines/motion) · [web.dev — Animations guide (performance)](https://web.dev/articles/animations-guide)

## MOT-04 · Tôn trọng reduced motion — PHẢI
**Luật.** Khi `prefers-reduced-motion: reduce` (iOS "Giảm chuyển động", Android "Xoá hiệu ứng động", Windows "Hiệu ứng động"): thay trượt/phóng/xoay/parallax bằng **mờ dần ngắn** (≤ 150ms) hoặc đổi tức thì; tắt tự chạy (carousel, video nền); giữ nguyên các thay đổi trạng thái cần thiết (vẫn hiện toast, chỉ không trượt).
**Thêm.** Không nhấp nháy quá 3 lần/giây (WCAG 2.3.1). Chuyển động tự chạy > 5s phải có nút dừng (WCAG 2.2.2). Chuyển động kích hoạt bởi tương tác phải tắt được (2.3.3, AAA nhưng nên làm).
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important;
    transition-duration: .01ms !important; scroll-behavior: auto !important; }
}
```
(Đoạn trên là lưới an toàn; nên thiết kế bản thay thế mờ dần thay vì chỉ tắt hết.)
**Nguồn.** [WCAG 2.2 — 2.3.3 Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) · [WCAG 2.2 — 2.2.2 Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) · [WCAG 2.2 — 2.3.1 Three Flashes](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) · [MDN — prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)

## MOT-05 · Chuyển động không gây trễ — NÊN
Hành động của người dùng không phải chờ animation xong mới làm được tiếp (cho phép ngắt). Animation không làm dịch layout gây CLS. Loading animation chỉ xuất hiện sau ~300ms.
**Nguồn.** [web.dev — Cumulative Layout Shift](https://web.dev/articles/cls) · [Laws of UX — Doherty Threshold](https://lawsofux.com/doherty-threshold/)
