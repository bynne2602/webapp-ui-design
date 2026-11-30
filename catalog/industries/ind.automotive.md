---
id: ind.automotive
kind: industry
name: Automotive
name_vi: Ô tô / xe máy
aliases:
- car
- dealer
- ev
- xe hơi
- đại lý xe
summary: Immersive product + configurator with live price, model comparison, prominent dealer and test-drive booking.
summary_vi: Sản phẩm nhập vai + bộ cấu hình có giá trực tiếp, so sánh mẫu, tìm đại lý và đặt lái thử nổi bật.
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
- automotive
tags:
- industry
- automotive
- configurator
use_when:
- hãng xe, đại lý, xe điện, xe máy
avoid_when:
- —
related:
- sty.dark-tech
- sty.editorial
- ptn.section-configurator
anti_patterns:
- anti.autoplay-with-sound
- anti.scroll-jacking
sources:
- title: ColorWhistle — Automotive brand websites
  url: https://colorwhistle.com/automotive-brand-websites/
  type: article
  accessed: '2026-11-28'
- title: Smashing Magazine — Designing a perfect responsive configurator
  url: https://www.smashingmagazine.com/2018/02/designing-a-perfect-responsive-configurator/
  type: article
  accessed: '2026-11-28'
- title: webapp-ui-design — nghiên cứu ngành 11/2026
  url: own:docs/research/industries.md
  type: own
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
user_expectations:
- xem xe 360°/màu thật
- cấu hình có giá cập nhật
- so sánh phiên bản
- tìm đại lý gần + đặt lái thử
- ước tính trả góp
trust_signals:
- thông số kỹ thuật đầy đủ
- an toàn (chứng nhận)
- bảo hành
- đại lý chính hãng
data_density: comfortable
color_semantics:
  chủ đạo: nền tối/trung tính để màu xe nổi; 1 màu nhấn cho CTA
must_have_patterns:
- ptn.section-configurator
- ptn.section-comparison
- ptn.section-locations
forbidden:
- giá chỉ hiện sau form liên hệ khi đã có giá niêm yết
- giấu nút tìm đại lý (Lamborghini bị chê)
checklist:
- Giá trực tiếp
- Đại lý dễ thấy
- So sánh
---

# Automotive · Ô tô / xe máy

## Tổng quan

Sản phẩm nhập vai + bộ cấu hình có giá trực tiếp, so sánh mẫu, tìm đại lý và đặt lái thử nổi bật.

## Khi nào dùng / không dùng

**Dùng khi**

- hãng xe, đại lý, xe điện, xe máy

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- xem xe 360°/màu thật
- cấu hình có giá cập nhật
- so sánh phiên bản
- tìm đại lý gần + đặt lái thử
- ước tính trả góp

**Tín hiệu tin cậy:**
- thông số kỹ thuật đầy đủ
- an toàn (chứng nhận)
- bảo hành
- đại lý chính hãng

**Mật độ dữ liệu:** comfortable

**Ngữ nghĩa màu:** chủ đạo: nền tối/trung tính để màu xe nổi; 1 màu nhấn cho CTA

**Pattern bắt buộc:** `ptn.section-configurator`, `ptn.section-comparison`, `ptn.section-locations`

**Cấm:**
- giá chỉ hiện sau form liên hệ khi đã có giá niêm yết
- giấu nút tìm đại lý (Lamborghini bị chê)

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Giá trực tiếp
- [ ] Đại lý dễ thấy
- [ ] So sánh

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.automotive --all`.
