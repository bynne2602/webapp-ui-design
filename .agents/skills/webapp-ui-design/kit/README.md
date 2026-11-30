# Kit — component code thật dùng token

```html
<link rel="stylesheet" href="tokens/exports/<preset>/tokens.css">  <!-- uid tokens export --to css --preset <preset> -->
<link rel="stylesheet" href="kit/kit.css">
<body class="ui-root"> … <script src="kit/kit.js"></script><script>UIKit.init()</script>
```

Xem tất cả ở `examples/06-kit-gallery/index.html` (đổi 11 preset × sáng/tối/tương phản cao ngay trên trang).

| Nhóm | Class / thuộc tính | Entity |
|---|---|---|
| Nút | `.ui-btn` + `--primary --tonal --outline --ghost --danger --link --pill --arrow --pressable --balloon --brutal --sheen --magnetic --underline`, `.ui-btn-group` | cmp.button, cmp.button-group |
| Chip | `.ui-chip[aria-pressed]`, `.ui-chips--scroll` | cmp.chip |
| Header | `.ui-header[data-headroom]`, `.ui-nav`, `--centered`, `.ui-header--pill`, `.ui-utility`, `.ui-mobile-menu` | cmp.navbar, ptn.sticky-header |
| Mega menu | `[data-ui-mega][aria-controls]` + `.ui-mega` (hover 0,5s / click / Esc) | cmp.mega-menu |
| Menu | `.ui-menu[popover][role=menu]`, `[data-ui-menu]`, `[data-ui-contextmenu]` | cmp.dropdown-menu, cmp.context-menu |
| Thông báo | `.ui-announce`, `UIKit.toast(msg, {action, onAction, tone})` | cmp.announcement-bar, cmp.toast |
| Lớp phủ | `dialog.ui-dialog` (`--sheet --drawer`, `.ui-lightbox`), `[data-ui-open]`, `data-back-closes`, `data-light-dismiss` | cmp.dialog, cmp.sheet, cmp.drawer, cmp.lightbox |
| Popup | `[data-ui-popup][data-trigger=teaser|scroll:60|time:12|exit]`, `data-remember-days`, `[data-ui-teaser]`, `.ui-slidein[popover=manual]`, `[data-ui-steps]` | ptn.popup-strategy, ptn.lead-capture-popup, ptn.exit-intent, cmp.slide-in |
| Cookie | `.ui-cookie[data-ui-cookie]`, `[data-consent=accept|reject]`, `[data-ui-cookie-settings]` | cmp.cookie-consent |
| Dính | `.ui-cta-bar[data-ui-cta-bar="#cta-goc"]`, `.ui-top` | cmp.sticky-cta-bar, cmp.back-to-top |
| Khác | `.ui-stepper`, `.ui-ba` (trước/sau), `.ui-gallery`, `.ui-coach[popover]` + `[data-ui-coach]`, `.ui-footer` (+ `__brand`, `--local`, `.ui-hours`) | cmp.stepper, cmp.before-after, lay.gallery-grid, cmp.coachmark, cmp.footer |

Icon: `icons.svg` (33 icon tự vẽ, lưới 24, nét 1.75). Nhúng sprite inline rồi `<svg class="ui-icon"><use href="#i-menu"/></svg>`.

## Luật kit tự giữ
- Mọi màu/khoảng cách từ token; đổi preset là đổi toàn bộ.
- Overlay dùng `<dialog>`/`popover` gốc; không mở overlay chồng overlay; Back của trình duyệt đóng dialog có `data-back-closes`.
- Popup tự bật tối đa 1 lần/phiên, nhớ "đã đóng" theo `data-remember-days`, không chạy khi `<body data-no-popup>` (đặt cho trang thanh toán).
- Reduced motion: tắt animation, header không ẩn khi cuộn, nút magnetic đứng yên.
- `<body data-uid-ignore="multiple-primary-cta">` chỉ dùng cho trang trưng bày; `uid check ux` sẽ bỏ qua đúng luật đó.

Đã kiểm: `tests/integration/test_kit.py` (Playwright, 7 test hành vi) và `uid critique` 99/100 trên trang gallery.
