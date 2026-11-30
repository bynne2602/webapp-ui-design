# Motion defaults

Token: `motion.duration.*`, `motion.easing.*` (`tokens/primitives/motion.tokens.json`). Entity: `mot.duration-scale`, `mot.easing-standard`.

| Loại | Duration | Easing | Ví dụ |
|---|---|---|---|
| Phản hồi tức thì | 0–100ms (`instant`, `fast`) | standard | press, toggle (`mot.button-press`) |
| Component nhỏ | 150–200ms | standard | tooltip, menu, checkbox |
| Component lớn | 250–300ms | decelerate (vào) / accelerate (ra) | sheet, drawer (`mot.sheet-present`) |
| Chuyển màn hình | 300–400ms | emphasized | push (`mot.screen-push`), shared element (`mot.shared-element`) |
| Reveal trang trí | 400–700ms, stagger 40–80ms | expo-out | landing (`mot.scroll-reveal`) |
| Skeleton | 1.2–1.6s lặp, dừng khi có dữ liệu | linear | `mot.skeleton-shimmer` |

## Luật
1. Ra nhanh hơn vào (~70%).
2. Chỉ `transform`, `opacity` (và `filter` nhẹ). Không animate width/height/top/left.
3. Quãng đường lớn → lâu hơn chút, không quá 400ms cho UI.
4. Reduced motion: thay trượt/zoom bằng fade ≤ 150ms hoặc tức thì (`mot.reduced-motion`).
5. Không tự chạy vô hạn (carousel, parallax) — `anti.auto-advancing-carousel`, `mot.parallax` chỉ ở hero, tắt khi reduce.
6. Native: iOS dùng spring hệ thống (`.spring(response: 0.35, dampingFraction: 0.85)`), Android dùng Material motion spec.

```css
.sheet { transform: translateY(100%); transition: transform var(--motion-duration-slow) var(--motion-easing-emphasized-decelerate); }
.sheet[open] { transform: none; }
```
