# Workflow: motion-spec — đặc tả chuyển động dev làm được

**Input:** tương tác cần animate · **Engine:** `uid search "…" --kind motion`, `show mot.*`, `check motion` · **Output:** bảng spec (trigger, thuộc tính, duration, easing, fallback) + code

## Bước

1. **Hỏi lý do** — motion phải phục vụ: phản hồi, định hướng (từ đâu đến đâu), nối tiếp trạng thái, hoặc thương hiệu (ít). Không lý do → bỏ.
2. `uid search "<tương tác>" --kind motion` → chọn `mot.*` gần nhất: `mot.button-press`, `mot.screen-push`, `mot.sheet-present`, `mot.shared-element`, `mot.scroll-reveal`, `mot.skeleton-shimmer`, `mot.parallax`.
3. **Duration theo quãng** (`mot.duration-scale`, `references/motion-defaults.md`): micro 100–150ms, component 200–250ms, màn hình 300–400ms, > 500ms chỉ cho reveal trang trí.
4. **Easing** (`mot.easing-standard`): vào = decelerate, ra = accelerate, đổi trạng thái tại chỗ = standard. Token `motion.easing.*`.
5. **Chỉ animate `transform` và `opacity`**; tránh width/height/top (layout thrash).
6. **Reduced motion bắt buộc** (`mot.reduced-motion`): thay trượt bằng fade hoặc tức thì. Thiếu → `anti.motion-without-reduced-fallback`.
7. **Bảng spec:**

| Phần tử | Trigger | Thuộc tính | Từ → đến | Duration | Easing | Delay/stagger | Reduced |
|---|---|---|---|---|---|---|---|
| Sheet | tap “Lọc” | translateY | 100% → 0 | `motion.duration.slow` | `emphasized-decelerate` | — | opacity 0→1, 0ms |

8. **Nền tảng:** iOS dùng spring hệ thống; Android Material motion; web CSS/WAAPI; xem `show mot.<id> --platform <p>` → `implementations`.
9. `$S check motion styles.css` → cảnh báo animate thuộc tính layout, thiếu `prefers-reduced-motion`.

## Tránh
`anti.scroll-jacking`, `anti.auto-advancing-carousel`, shimmer chạy mãi (`anti.infinite-spinner`).
