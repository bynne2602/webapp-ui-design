# Design brief — Dashboard quản lý đơn hàng shop online

## 1. Context (5 facet)

| surface | platform | form factor | industry | style |
|---|---|---|---|---|
| web-app | web | desktop | ecommerce | ? |

Giả định: surface = web-app (suy từ platform)

## 2. Entity dùng

- Layout: `lay.saas-dashboard` SaaS Dashboard
  - regions: sidebar, topbar, main, filters, kpis, chart, table
- Component: `cmp.data-table` Data Table, `cmp.stat-tile` Stat Tile, `cmp.avatar` Avatar, `cmp.chart` Chart, `cmp.badge` Badge, `cmp.card` Card
- Pattern: `ptn.empty-state` Empty State, `ptn.checkout` Checkout, `ptn.command-palette` Command Palette, `ptn.search-filter` Search & Filter, `ptn.loading-state` Loading State
- Motion: `mot.button-press` Button Press, `mot.shared-element` Shared Element Transition, `mot.scroll-reveal` Scroll Reveal
- Platform: `plt.web` Web Platform
- Industry: `ind.ecommerce` E-commerce

## 3. Luật bắt buộc

- dùng phần tử HTML đúng nghĩa trước ARIA
- back/forward và mở tab mới hoạt động đúng
- responsive theo container/khả năng nhập (hover, pointer), không chỉ theo width
- không chặn zoom
- tôn trọng prefers-color-scheme / reduced-motion / contrast
- trạng thái quan trọng nằm trong URL

Tín hiệu tin cậy của ngành: đánh giá thật + số lượng; chính sách đổi trả rõ; thông tin doanh nghiệp, đã đăng ký Bộ Công Thương (VN); thanh toán an toàn

Ngành cấm: phí ẩn xuất hiện ở bước cuối; đồng hồ đếm ngược giả tạo khẩn cấp; đánh dấu sẵn mua thêm bảo hiểm/quà

## 4. Tokens

- Preset: `tokens/presets/minimal.tokens.json` → `uid tokens export --to css --preset minimal`
- Chỉ dùng token semantic (`color.text.default`, `space.4`, `radius.md`…), không viết số lạ.

## 5. States phải có

default, hover/pressed, focus-visible, disabled, loading, empty, error, success

## 6. Tránh

- `anti.chart-junk` Chart Junk
- `anti.infinite-spinner` Infinite Spinner
- `anti.hamburger-on-desktop` Hamburger on Desktop
- `anti.color-only-status` Color-only Status
- `anti.nested-cards` Nested Cards
- `anti.multiple-primary-cta` Multiple Primary CTAs
- `anti.blank-screen-no-guidance` Blank Screen
- `anti.forced-account-creation` Forced Account Creation

## 7. Checklist nghiệm thu

- [ ] Đúng quy ước nền tảng (mục 3)
- [ ] Chỉ dùng token
- [ ] Đủ states (mục 5) kể cả empty/error/loading
- [ ] Đạt a11y.wcag-22-aa: contrast, focus-visible, target size, label
- [ ] Responsive theo form factor
- [ ] Tôn trọng prefers-reduced-motion
- [ ] Không sao chép logo, thương hiệu, nội dung của bên khác

