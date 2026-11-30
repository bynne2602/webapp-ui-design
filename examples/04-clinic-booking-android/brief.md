# Design brief — Đặt lịch khám bệnh

## 1. Context (5 facet)

| surface | platform | form factor | industry | style |
|---|---|---|---|---|
| native-app | android | phone | healthcare | ? |

Giả định: surface = native-app (suy từ platform)

## 2. Entity dùng

- Layout: `lay.master-detail` Master–Detail
  - regions: list, detail, toolbar
- Component: `cmp.date-picker` Date Picker, `cmp.timeline` Timeline, `cmp.search-field` Search Field, `cmp.image` Image, `cmp.fab` Floating Action Button, `cmp.tab-bar` Tab Bar
- Pattern: `ptn.infinite-scroll` Infinite Scroll, `ptn.settings` Settings, `ptn.checkout` Checkout, `ptn.form-validation` Form Validation, `ptn.authentication` Authentication, `ptn.notifications` Notifications, `ptn.error-state` Error State
- Motion: `mot.button-press` Button Press, `mot.screen-push` Screen Push, `mot.shared-element` Shared Element Transition
- Platform: `plt.android-material3` Android (Material 3)
- Industry: `ind.healthcare` Healthcare

## 3. Luật bắt buộc

- edge-to-edge: vẽ dưới system bar, xử lý insets
- Back hệ thống luôn đúng, hỗ trợ predictive back
- điều hướng theo window size class
- vùng chạm 48dp
- hỗ trợ dynamic color hoặc theme riêng có dark
- notification channel theo loại

Tín hiệu tin cậy của ngành: chứng chỉ hành nghề, giấy phép cơ sở; ảnh bác sĩ và không gian thật; câu chuyện bệnh nhân (có đồng ý); bảo mật hồ sơ sức khỏe

Ngành cấm: thuật ngữ y khoa không giải thích; animation mạnh/nhấp nháy; hiện thông tin sức khỏe trong push/lock screen

## 4. Tokens

- Preset: `tokens/presets/minimal.tokens.json` → `uid tokens export --to css --preset minimal`
- Chỉ dùng token semantic (`color.text.default`, `space.4`, `radius.md`…), không viết số lạ.

## 5. States phải có

default, hover/pressed, focus-visible, disabled, loading, empty, error, success

## 6. Tránh

- `anti.stretched-phone-layout` Stretched Phone Layout
- `anti.placeholder-as-label` Placeholder as Label
- `anti.color-only-status` Color-only Status
- `anti.missing-alt-text` Missing Alt Text
- `anti.layout-shift-on-load` Layout Shift on Load
- `anti.multiple-primary-cta` Multiple Primary CTAs
- `anti.hamburger-hides-primary-nav` Hamburger Hides Primary Nav
- `anti.infinite-spinner` Infinite Spinner

## 7. Checklist nghiệm thu

- [ ] Đúng quy ước nền tảng (mục 3)
- [ ] Chỉ dùng token
- [ ] Đủ states (mục 5) kể cả empty/error/loading
- [ ] Đạt a11y.wcag-22-aa: contrast, focus-visible, target size, label
- [ ] Responsive theo form factor
- [ ] Tôn trọng prefers-reduced-motion
- [ ] Không sao chép logo, thương hiệu, nội dung của bên khác

