---
id: ind.saas
kind: industry
name: SaaS / B2B
name_vi: SaaS / B2B
aliases:
- b2b software
- startup
- phần mềm dịch vụ
summary: 'Clarity and speed: product-led landing, transparent pricing, dense-but-calm app shell, trial without friction.'
summary_vi: 'Rõ ràng và nhanh: landing lấy sản phẩm làm trung tâm, giá minh bạch, app shell dày mà bình tĩnh, dùng thử không rào cản.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
- web-app
- pwa
- native-app
- desktop-app
platforms:
- any
form_factors:
- any
industries:
- saas
tags:
- industry
- saas
- b2b
use_when:
- phần mềm bán theo thuê bao
avoid_when:
- —
related:
- lay.landing-page
- lay.saas-dashboard
- sty.minimal
- sty.dark-tech
anti_patterns:
- anti.hidden-costs
- anti.forced-account-creation
sources:
- title: webapp-ui-design — industry recipes
  url: own:webflow-research/webapp-ui-design-skill/references/industry-recipes.md
  type: own
maintainers:
- '@bynne2602'
user_expectations:
- thấy sản phẩm thật (screenshot/demo) ngay màn đầu
- giá công khai, dùng thử không cần thẻ
- tích hợp + bảo mật (SSO, SOC 2) rõ ràng
- app nhanh, phím tắt, dark mode
trust_signals:
- logo khách hàng
- case study có số
- trang bảo mật/trust center
- trạng thái hệ thống (status page)
regulations:
- GDPR / Nghị định 13/2023 về dữ liệu cá nhân (VN)
data_density: comfortable
color_semantics:
  accent: 1 màu thương hiệu, dùng cho CTA và trạng thái active
must_have_patterns:
- ptn.pricing
- ptn.onboarding
- ptn.empty-state
- ptn.authentication
- ptn.command-palette
forbidden:
- ẩn giá sau form liên hệ với gói tự phục vụ
- bắt nhập thẻ để dùng thử miễn phí mà không nói rõ
industry_constraints:
  layout:
    notes:
    - 'landing SaaS: hero + screenshot sản phẩm thật, logo khách hàng ngay sau hero'
checklist:
- Giá công khai
- Screenshot thật
---

# SaaS / B2B · SaaS / B2B

## Tổng quan

Rõ ràng và nhanh: landing lấy sản phẩm làm trung tâm, giá minh bạch, app shell dày mà bình tĩnh, dùng thử không rào cản.

## Khi nào dùng / không dùng

**Dùng khi**

- phần mềm bán theo thuê bao

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- thấy sản phẩm thật (screenshot/demo) ngay màn đầu
- giá công khai, dùng thử không cần thẻ
- tích hợp + bảo mật (SSO, SOC 2) rõ ràng
- app nhanh, phím tắt, dark mode

**Tín hiệu tin cậy:**
- logo khách hàng
- case study có số
- trang bảo mật/trust center
- trạng thái hệ thống (status page)

**Quy định cần biết:**
- GDPR / Nghị định 13/2023 về dữ liệu cá nhân (VN)

**Mật độ dữ liệu:** comfortable

**Ngữ nghĩa màu:** accent: 1 màu thương hiệu, dùng cho CTA và trạng thái active

**Pattern bắt buộc:** `ptn.pricing`, `ptn.onboarding`, `ptn.empty-state`, `ptn.authentication`, `ptn.command-palette`

**Cấm:**
- ẩn giá sau form liên hệ với gói tự phục vụ
- bắt nhập thẻ để dùng thử miễn phí mà không nói rõ

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Giá công khai
- [ ] Screenshot thật

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.saas --all`.
