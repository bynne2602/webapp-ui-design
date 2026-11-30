# Design brief — Màn hình tổng quan app ngân hàng cá nhân

## 1. Context (5 facet)

| surface | platform | form factor | industry | style |
|---|---|---|---|---|
| native-app | ios | phone | fintech | sty.corporate-trust |

Giả định: surface = native-app (suy từ platform)

## 2. Entity dùng

- Layout: `lay.feed` Feed
  - regions: top-app-bar, main, tab-bar
- Component: `cmp.stat-tile` Stat Tile, `cmp.badge` Badge, `cmp.tab-bar` Tab Bar, `cmp.tabs` Tabs, `cmp.toast` Toast, `cmp.drawer` Drawer, `cmp.chart` Chart
- Pattern: `ptn.checkout` Checkout, `ptn.search-filter` Search & Filter, `ptn.authentication` Authentication, `ptn.form-validation` Form Validation, `ptn.undo` Undo, `ptn.error-state` Error State, `ptn.notifications` Notifications
- Motion: `mot.shared-element` Shared Element Transition, `mot.button-press` Button Press, `mot.screen-push` Screen Push
- Platform: `plt.ios-hig` iOS (Human Interface Guidelines)
- Industry: `ind.fintech` Fintech / Banking

## 3. Luật bắt buộc

- điều hướng chính bằng tab bar, không hamburger
- giữ vuốt mép trái để back
- hỗ trợ Dynamic Type và Dark Mode
- dùng control hệ thống trước khi tự vẽ
- tôn trọng safe area
- nút phá hủy dùng role .destructive và cần xác nhận

Tín hiệu tin cậy của ngành: giấy phép / cơ quan quản lý; bảo mật: khóa, sinh trắc, OTP; lịch sử giao dịch đầy đủ, xuất sao kê; hỗ trợ 24/7 dễ tìm

Ngành cấm: chuyển tiền một chạm không có xác nhận; làm tròn số tiền hiển thị trong giao dịch; dark pattern ép mua bảo hiểm/khoản vay kèm; màu tăng/giảm chỉ bằng màu (phải có ▲▼ và dấu +/−)

## 4. Tokens

- Preset: `tokens/presets/fintech-trust.tokens.json` → `uid tokens export --to css --preset fintech-trust`
- Chỉ dùng token semantic (`color.text.default`, `space.4`, `radius.md`…), không viết số lạ.

## 5. States phải có

default, hover/pressed, focus-visible, disabled, loading, empty, error, success

## 6. Tránh

- `anti.stretched-phone-layout` Stretched Phone Layout
- `anti.autoplay-with-sound` Autoplay with Sound
- `anti.color-only-status` Color-only Status
- `anti.hamburger-hides-primary-nav` Hamburger Hides Primary Nav
- `anti.toast-for-errors` Toast for Errors
- `anti.hamburger-on-desktop` Hamburger on Desktop
- `anti.chart-junk` Chart Junk
- `anti.forced-account-creation` Forced Account Creation

## 7. Checklist nghiệm thu

- [ ] Đúng quy ước nền tảng (mục 3)
- [ ] Chỉ dùng token
- [ ] Đủ states (mục 5) kể cả empty/error/loading
- [ ] Đạt a11y.wcag-22-aa: contrast, focus-visible, target size, label
- [ ] Responsive theo form factor
- [ ] Tôn trọng prefers-reduced-motion
- [ ] Không sao chép logo, thương hiệu, nội dung của bên khác

