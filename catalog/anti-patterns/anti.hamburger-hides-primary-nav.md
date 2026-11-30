---
id: anti.hamburger-hides-primary-nav
kind: anti-pattern
name: Hamburger Hides Primary Nav
name_vi: Giấu điều hướng chính trong hamburger
aliases:
- anti.hamburger-on-mobile-primary
- hamburger on mobile
summary: Main destinations of a mobile app hidden behind a menu button.
summary_vi: Các khu vực chính của app mobile bị giấu sau nút menu.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- navigation
- mobile
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- cmp.tab-bar
- plt.ios-hig
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: NN/g — Discoverable Navigation on Mobile
  url: https://www.nngroup.com/articles/find-navigation-mobile-even-hamburger/
  type: research
  accessed: '2026-11-28'
  note: ≤ 4 mục thì hiện trực tiếp; nếu giấu thì nút menu nổi bật, có nhãn.
maintainers:
- '@bynne2602'
symptom: App 3–5 khu vực nhưng dùng drawer/hamburger thay vì tab bar.
why_bad: Giảm khả năng khám phá và tần suất dùng; trái quy ước iOS.
detect:
  method: manual
fix:
- cmp.tab-bar
- plt.ios-hig
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Hamburger Hides Primary Nav · Giấu điều hướng chính trong hamburger

## Tổng quan

Các khu vực chính của app mobile bị giấu sau nút menu.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** App 3–5 khu vực nhưng dùng drawer/hamburger thay vì tab bar.

**Vì sao tệ:** Giảm khả năng khám phá và tần suất dùng; trái quy ước iOS.

**Phát hiện:** manual

**Sửa bằng:** `cmp.tab-bar`, `plt.ios-hig`

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Đã quét bằng `uid check` hoặc review tay

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs anti.hamburger-hides-primary-nav --all`.
