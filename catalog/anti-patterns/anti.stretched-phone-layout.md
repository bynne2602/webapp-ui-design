---
id: anti.stretched-phone-layout
kind: anti-pattern
name: Stretched Phone Layout
name_vi: Kéo giãn giao diện phone
summary: Phone UI simply scaled up on tablets/desktop.
summary_vi: Giao diện điện thoại bị kéo giãn trên tablet/desktop.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
tags:
- anti-pattern
- responsive
- tablet
use_when:
- audit-ui, review PR, kiểm output của generate-*
avoid_when:
- —
related:
- lay.tablet-split
- cmp.split-view
- plt.ipados
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
maintainers:
- '@bynne2602'
symptom: Một cột rộng 1000px+, tab bar dài, chữ dòng > 100 ký tự.
why_bad: Lãng phí không gian, dòng quá dài, trái quy ước iPadOS/Android lớn.
detect:
  method: visual
  rule: responsive
fix:
- lay.tablet-split
- cmp.split-view
- plt.ipados
severity: major
checklist:
- Đã quét bằng `uid check` hoặc review tay
---

# Stretched Phone Layout · Kéo giãn giao diện phone

## Tổng quan

Giao diện điện thoại bị kéo giãn trên tablet/desktop.

## Khi nào dùng / không dùng

**Dùng khi**

- audit-ui, review PR, kiểm output của generate-*

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Mức độ:** major

**Triệu chứng:** Một cột rộng 1000px+, tab bar dài, chữ dòng > 100 ký tự.

**Vì sao tệ:** Lãng phí không gian, dòng quá dài, trái quy ước iPadOS/Android lớn.

**Phát hiện:** visual — luật `responsive`

**Sửa bằng:** `lay.tablet-split`, `cmp.split-view`, `plt.ipados`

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

Chưa có reference đã duyệt. Thử `uid refs anti.stretched-phone-layout --all`.
