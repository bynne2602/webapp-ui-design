# Design brief — Landing page SaaS AI ghi chú cuộc họp

## 1. Context (5 facet)

| surface | platform | form factor | industry | style |
|---|---|---|---|---|
| website | web | desktop | saas | sty.minimal |

Giả định: surface = website (suy từ platform)

## 2. Entity dùng

- Layout: `lay.landing-page` Landing Page
  - regions: header, hero, logos, features, proof, pricing, faq, cta, footer
- Component: `cmp.stat-tile` Stat Tile, `cmp.top-app-bar` Top App Bar, `cmp.button` Button, `cmp.data-table` Data Table, `cmp.pagination` Pagination, `cmp.accordion` Accordion
- Pattern: `ptn.pricing` Pricing Table, `ptn.onboarding` Onboarding, `ptn.empty-state` Empty State, `ptn.authentication` Authentication, `ptn.command-palette` Command Palette
- Motion: `mot.scroll-reveal` Scroll Reveal, `mot.button-press` Button Press, `mot.shared-element` Shared Element Transition
- Platform: `plt.web` Web Platform
- Industry: `ind.saas` SaaS / B2B

## 3. Luật bắt buộc

- dùng phần tử HTML đúng nghĩa trước ARIA
- back/forward và mở tab mới hoạt động đúng
- responsive theo container/khả năng nhập (hover, pointer), không chỉ theo width
- không chặn zoom
- tôn trọng prefers-color-scheme / reduced-motion / contrast
- trạng thái quan trọng nằm trong URL

Tín hiệu tin cậy của ngành: logo khách hàng; case study có số; trang bảo mật/trust center; trạng thái hệ thống (status page)

Ngành cấm: ẩn giá sau form liên hệ với gói tự phục vụ; bắt nhập thẻ để dùng thử miễn phí mà không nói rõ

## 4. Tokens

- Preset: `tokens/presets/minimal.tokens.json` → `uid tokens export --to css --preset minimal`
- Chỉ dùng token semantic (`color.text.default`, `space.4`, `radius.md`…), không viết số lạ.

## 5. States phải có

default, hover/pressed, focus-visible, disabled, loading, empty, error, success

## 6. Tránh

- `anti.multiple-primary-cta` Multiple Primary CTAs
- `anti.auto-advancing-carousel` Auto-advancing Carousel
- `anti.scroll-jacking` Scroll Jacking
- `anti.hamburger-on-desktop` Hamburger on Desktop
- `anti.color-only-status` Color-only Status
- `anti.div-as-button` Div as Button
- `anti.disabled-button-no-reason` Disabled Button Without Reason
- `anti.infinite-spinner` Infinite Spinner

## 7. Checklist nghiệm thu

- [ ] Đúng quy ước nền tảng (mục 3)
- [ ] Chỉ dùng token
- [ ] Đủ states (mục 5) kể cả empty/error/loading
- [ ] Đạt a11y.wcag-22-aa: contrast, focus-visible, target size, label
- [ ] Responsive theo form factor
- [ ] Tôn trọng prefers-reduced-motion
- [ ] Không sao chép logo, thương hiệu, nội dung của bên khác

