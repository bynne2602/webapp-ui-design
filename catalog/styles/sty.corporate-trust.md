---
id: sty.corporate-trust
kind: style
name: Corporate Trust
name_vi: Doanh nghiệp tin cậy
aliases:
- corporate
- enterprise
- banking style
- trustworthy
summary: Navy/blue primary, restrained palette, clear hierarchy, tabular numbers, visible security cues.
summary_vi: Màu chính navy/xanh, bảng màu tiết chế, phân cấp rõ, số tabular, tín hiệu bảo mật hiển thị rõ.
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
styles:
- corporate-trust
themes:
- light
- dark
tags:
- style
- fintech
- enterprise
use_when:
- ngân hàng, bảo hiểm, B2B enterprise, chính phủ
avoid_when:
- brand trẻ cần cá tính
related:
- ind.fintech
- ind.healthcare
- cmp.data-table
anti_patterns:
- anti.color-only-status
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
visual_traits:
  color: navy + trắng + xám, xanh lá/đỏ cho trạng thái
  surface: card trắng, viền nhẹ
  border: 1px
  shadow: nhẹ
  radius: 8–12px
  typography: một họ sans rõ ràng, số tabular
  imagery: người thật, sản phẩm, biểu tượng bảo mật
token_preset: fintech-trust
era: —
pairs_well_with:
- sty.minimal
conflicts_with:
- sty.neo-brutalism
- sty.claymorphism
performance_cost: low
a11y_risks:
- quá nhiều xanh dương gần giống nhau → khó phân biệt link/nút/nhãn
checklist:
- Số tabular
- Có tín hiệu bảo mật
---

# Corporate Trust · Doanh nghiệp tin cậy

## Tổng quan

Màu chính navy/xanh, bảng màu tiết chế, phân cấp rõ, số tabular, tín hiệu bảo mật hiển thị rõ.

## Khi nào dùng / không dùng

**Dùng khi**

- ngân hàng, bảo hiểm, B2B enterprise, chính phủ

**Không dùng khi**

- brand trẻ cần cá tính

## Giải phẫu & biến thể

**Đặc trưng thị giác:**
- color: navy + trắng + xám, xanh lá/đỏ cho trạng thái
- surface: card trắng, viền nhẹ
- border: 1px
- shadow: nhẹ
- radius: 8–12px
- typography: một họ sans rõ ràng, số tabular
- imagery: người thật, sản phẩm, biểu tượng bảo mật

**Token preset:** `tokens/presets/fintech-trust.tokens.json`

**Thời kỳ:** —

**Hợp với:** `sty.minimal`

**Kỵ:** `sty.neo-brutalism`, `sty.claymorphism`

**Chi phí hiệu năng:** low

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Số tabular
- [ ] Có tín hiệu bảo mật

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs sty.corporate-trust --all`.
