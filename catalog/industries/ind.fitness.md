---
id: ind.fitness
kind: industry
name: Fitness & Wellness
name_vi: Fitness / wellness
aliases:
- gym
- yoga
- pilates
- spa
- studio
- phòng tập
summary: 'Show the real experience and make booking a class two taps away: schedule filters, free trial, coaches, locations.'
summary_vi: 'Cho thấy trải nghiệm thật và đặt lớp trong hai chạm: lịch có bộ lọc, buổi thử miễn phí, huấn luyện viên, chi nhánh.'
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
- fitness
tags:
- industry
- fitness
- booking
use_when:
- gym, yoga, boxing, spa, studio, app tập luyện
avoid_when:
- —
related:
- sty.dark-tech
- sty.playful
- cmp.before-after
anti_patterns:
- anti.popup-on-load
sources:
- title: HubSpot — Fitness websites
  url: https://blog.hubspot.com/website/fitness-websites
  type: article
  accessed: '2026-11-28'
- title: webapp-ui-design — nghiên cứu ngành 11/2026
  url: own:docs/research/industries.md
  type: own
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
user_expectations:
- lịch lớp lọc theo ngày/HLV/loại
- buổi thử/ưu đãi người mới
- giá gói rõ
- ảnh/video không gian và người thật
trust_signals:
- HLV có chứng chỉ
- đánh giá
- ảnh trước/sau có đồng ý
- FAQ cho người mới
data_density: comfortable
color_semantics:
  năng lượng: 'tương phản mạnh, đen-trắng + 1 màu nhấn; wellness: pastel dịu (HealHaus)'
must_have_patterns:
- ptn.section-booking-widget
- ptn.section-team
- ptn.section-faq
- ptn.section-locations
forbidden:
- ảnh body-shaming
- vòng quay giảm giá trước khi xem giá (gây khó chịu)
- ẩn giá gói
checklist:
- Lịch lọc được
- Thử miễn phí nổi bật
- Ảnh thật
---

# Fitness & Wellness · Fitness / wellness

## Tổng quan

Cho thấy trải nghiệm thật và đặt lớp trong hai chạm: lịch có bộ lọc, buổi thử miễn phí, huấn luyện viên, chi nhánh.

## Khi nào dùng / không dùng

**Dùng khi**

- gym, yoga, boxing, spa, studio, app tập luyện

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- lịch lớp lọc theo ngày/HLV/loại
- buổi thử/ưu đãi người mới
- giá gói rõ
- ảnh/video không gian và người thật

**Tín hiệu tin cậy:**
- HLV có chứng chỉ
- đánh giá
- ảnh trước/sau có đồng ý
- FAQ cho người mới

**Mật độ dữ liệu:** comfortable

**Ngữ nghĩa màu:** năng lượng: tương phản mạnh, đen-trắng + 1 màu nhấn; wellness: pastel dịu (HealHaus)

**Pattern bắt buộc:** `ptn.section-booking-widget`, `ptn.section-team`, `ptn.section-faq`, `ptn.section-locations`

**Cấm:**
- ảnh body-shaming
- vòng quay giảm giá trước khi xem giá (gây khó chịu)
- ẩn giá gói

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Lịch lọc được
- [ ] Thử miễn phí nổi bật
- [ ] Ảnh thật

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.fitness --all`.
