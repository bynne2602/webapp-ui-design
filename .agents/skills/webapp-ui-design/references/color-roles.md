# Color roles (semantic tokens)

Component **chỉ** dùng role, không dùng primitive (`color.blue.600`). Entity `fnd.color-roles`, `fnd.dark-mode`, `fnd.data-viz-color`.

| Role | Ý nghĩa | Cặp contrast bắt buộc |
|---|---|---|
| `color.bg.default` / `.subtle` | nền trang | — |
| `color.surface.default` / `.raised` / `.sunken` | card, panel, input | chữ trên surface ≥ 4.5 |
| `color.text.default` / `.muted` / `.subtle` / `.inverse` | chữ | default & muted ≥ 4.5 trên bg/surface |
| `color.border.default` / `.strong` | viền | `border.strong` (input) ≥ 3 |
| `color.action.primary` / `-hover` / `-pressed` | CTA chính | `action.on-primary` ≥ 4.5 trên primary |
| `color.action.secondary`, `.ghost` | hành động phụ | ≥ 3 với nền |
| `color.status.success` / `.warning` / `.danger` / `.info` (+ `-bg`, `-text`) | trạng thái | luôn kèm icon/chữ |
| `color.focus.ring` | vòng focus | ≥ 3 với nền |
| `color.overlay.scrim` | lớp phủ modal | — |
| `color.data.1`–`6` | chart | ≥ 3 với nền, phân biệt được khi mù màu |

Preset `fintech-trust` thêm `color.finance.gain|loss|reference|ceiling|floor` (quy ước sàn VN: tăng xanh, giảm đỏ, tham chiếu vàng, trần tím, sàn lam — khác thị trường phương Tây ở một số app; ghi rõ giả định).

## Dark mode
- Không đảo màu; nền tối `neutral.950`, surface sáng dần theo độ cao.
- Giảm bão hoà màu brand ~10–20%, tăng 1–2 bậc sáng.
- Bóng ít tác dụng → dùng border `color.border.default`.

```bash
uid tokens get color.action.primary --theme dark --preset fintech-trust
```
