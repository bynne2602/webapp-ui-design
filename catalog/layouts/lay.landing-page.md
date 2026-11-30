---
id: lay.landing-page
kind: layout
name: Landing Page
name_vi: Trang đích
aliases:
- marketing page
- homepage
- trang chủ marketing
- landing
summary: 'Single-purpose marketing page: hero → proof → value → objections → CTA, one conversion goal.'
summary_vi: 'Trang marketing một mục tiêu: hero → bằng chứng → giá trị → xử lý băn khoăn → CTA, một mục tiêu chuyển đổi.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
platforms:
- web
form_factors:
- phone
- tablet
- desktop
industries:
- any
themes:
- light
- dark
tags:
- marketing
- conversion
- layout
- core
use_when:
- ra mắt sản phẩm, chiến dịch, trang chủ SaaS/dịch vụ
avoid_when:
- app sau đăng nhập
related:
- ptn.pricing
- sty.bento
- sty.aurora-gradient
- cmp.top-app-bar
- mot.scroll-reveal
- ind.saas
- ux.visual-hierarchy
- ptn.section-hero
- ptn.section-logo-cloud
- ptn.section-bento
- ptn.section-feature-tabs
- ptn.section-zigzag
- ptn.section-testimonials
- ptn.section-integrations
- ptn.section-faq
- ptn.section-cta-band
- cmp.navbar
- cmp.footer
- ptn.sticky-header
anti_patterns:
- anti.multiple-primary-cta
- anti.auto-advancing-carousel
- anti.scroll-jacking
- anti.hamburger-on-desktop
tokens:
- space.section
- space.gutter
- size.container.xl
- font.size.display
form_factor_overrides:
  phone:
    notes:
    - CTA chính thấy được trong màn đầu
    - ảnh hero xuống dưới chữ
    - menu thu gọn nhưng giữ CTA
  desktop:
    notes:
    - H1 clamp(40px,7vw,96px), tracking âm
    - tối đa 72ch cho đoạn văn
a11y:
- một h1
- landmark header/main/footer
- ảnh hero có alt hoặc trang trí
references:
- ref-000001
- ref-000002
- ref-000012
- ref-000013
- ref-000018
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
regions:
- header
- hero
- logos
- features
- proof
- pricing
- faq
- cta
- footer
grid:
  columns: 1fr
  rows: auto
  container: 1200–1440px, gutter clamp(16px,4vw,48px)
  section_padding: clamp(64px,10vw,160px)
  areas:
  - header
  - hero
  - logos
  - features
  - proof
  - pricing
  - faq
  - cta
  - footer
breakpoints:
  phone: '< 600: 1 cột, hero chữ trước ảnh'
  tablet: '600–1199: 2 cột feature'
  desktop: '≥ 1200: 3–4 cột feature, hero 2 cột hoặc căn giữa'
sections:
- 'Hero: eyebrow/badge → H1 ≤ 10 từ → mô tả 1–2 câu → CTA chính + phụ → ảnh/mockup'
- Logo khách hàng (marquee tĩnh khi reduced motion)
- Lợi ích 3 cột (icon + tiêu đề + 1 câu)
- Cách hoạt động 3 bước hoặc bento capabilities
- 'Bằng chứng: số liệu (cmp.stat-tile), case study, testimonial có ảnh + chức danh'
- Bảng giá (ptn.pricing)
- FAQ 2 cột (cmp.accordion)
- CTA lớn lặp lại
- Footer 4 cột + pháp lý
content_priority:
- H1 + CTA chính
- bằng chứng xã hội
- lợi ích
- giá
- FAQ
scroll_behavior: header sticky thu nhỏ; reveal nhẹ khi cuộn (mot.scroll-reveal); không scroll-jacking
checklist:
- Một mục tiêu chuyển đổi
- CTA trong màn đầu
- Có bằng chứng xã hội
- LCP < 2.5s
---

# Landing Page · Trang đích

## Tổng quan

Trang marketing một mục tiêu: hero → bằng chứng → giá trị → xử lý băn khoăn → CTA, một mục tiêu chuyển đổi.

## Khi nào dùng / không dùng

**Dùng khi**

- ra mắt sản phẩm, chiến dịch, trang chủ SaaS/dịch vụ

**Không dùng khi**

- app sau đăng nhập

## Giải phẫu & biến thể

**Vùng:** header · hero · logos · features · proof · pricing · faq · cta · footer

**Lưới:** columns: 1fr; rows: auto; container: 1200–1440px, gutter clamp(16px,4vw,48px); section_padding: clamp(64px,10vw,160px)

**Breakpoint:** phone: < 600: 1 cột, hero chữ trước ảnh; tablet: 600–1199: 2 cột feature; desktop: ≥ 1200: 3–4 cột feature, hero 2 cột hoặc căn giữa

**Thứ tự section:**
1. Hero: eyebrow/badge → H1 ≤ 10 từ → mô tả 1–2 câu → CTA chính + phụ → ảnh/mockup
2. Logo khách hàng (marquee tĩnh khi reduced motion)
3. Lợi ích 3 cột (icon + tiêu đề + 1 câu)
4. Cách hoạt động 3 bước hoặc bento capabilities
5. Bằng chứng: số liệu (cmp.stat-tile), case study, testimonial có ảnh + chức danh
6. Bảng giá (ptn.pricing)
7. FAQ 2 cột (cmp.accordion)
8. CTA lớn lặp lại
9. Footer 4 cột + pháp lý

**Ưu tiên nội dung:** H1 + CTA chính > bằng chứng xã hội > lợi ích > giá > FAQ

**Cuộn:** header sticky thu nhỏ; reveal nhẹ khi cuộn (mot.scroll-reveal); không scroll-jacking

## Theo nền tảng

- **phone**: CTA chính thấy được trong màn đầu; ảnh hero xuống dưới chữ; menu thu gọn nhưng giữ CTA
- **desktop**: H1 clamp(40px,7vw,96px), tracking âm; tối đa 72ch cho đoạn văn

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- một h1
- landmark header/main/footer
- ảnh hero có alt hoặc trang trí

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Một mục tiêu chuyển đổi
- [ ] CTA trong màn đầu
- [ ] Có bằng chứng xã hội
- [ ] LCP < 2.5s

## Reference tiêu biểu

- `ref-000001` — Lumen — landing SaaS AI (demo tự viết)
- `ref-000002` — Lumen — landing SaaS AI, mobile
- `ref-000012` — Section landing: lưới tính năng có icon
- `ref-000013` — Hero chữ serif chồng ảnh (typographic overlap)
- `ref-000018` — Hero chia đôi 50/50: ảnh + panel màu, serif hoa
