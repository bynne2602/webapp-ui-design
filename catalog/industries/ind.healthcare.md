---
id: ind.healthcare
kind: industry
name: Healthcare
name_vi: Y tế
aliases:
- clinic
- hospital
- telehealth
- phòng khám
- bệnh viện
summary: 'Calm, legible, inclusive: plain language, large type, booking without friction, privacy everywhere.'
summary_vi: 'Điềm tĩnh, dễ đọc, bao trùm: ngôn ngữ đơn giản, chữ lớn, đặt lịch không rào cản, quyền riêng tư ở mọi nơi.'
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
- healthcare
tags:
- industry
- healthcare
- trust
use_when:
- phòng khám, bệnh viện, khám từ xa, nhà thuốc
avoid_when:
- —
related:
- sty.warm-light
- a11y.text-scaling
- cmp.date-picker
anti_patterns:
- anti.low-contrast-text
- anti.motion-without-reduced-fallback
sources:
- title: webapp-ui-design — industry recipes
  url: own:webflow-research/webapp-ui-design-skill/references/industry-recipes.md
  type: own
maintainers:
- '@bynne2602'
user_expectations:
- đặt lịch trong 3 bước, chọn bác sĩ/khung giờ rõ
- thông tin bác sĩ, chuyên khoa, giá dịch vụ
- nhắc lịch, chỉ đường
- người lớn tuổi đọc được (chữ ≥ 18px)
trust_signals:
- chứng chỉ hành nghề, giấy phép cơ sở
- ảnh bác sĩ và không gian thật
- câu chuyện bệnh nhân (có đồng ý)
- bảo mật hồ sơ sức khỏe
regulations:
- HIPAA (Mỹ) / GDPR dữ liệu nhạy cảm / Nghị định 13/2023 (dữ liệu sức khỏe là dữ liệu nhạy cảm)
- quy định quảng cáo dịch vụ y tế
data_density: spacious
color_semantics:
  nền: kem/trắng ấm, tránh đỏ chói
  cảnh báo: vàng/cam kèm chữ; đỏ chỉ cho khẩn cấp
must_have_patterns:
- ptn.form-validation
- ptn.authentication
- ptn.notifications
- ptn.error-state
forbidden:
- thuật ngữ y khoa không giải thích
- animation mạnh/nhấp nháy
- hiện thông tin sức khỏe trong push/lock screen
industry_constraints:
  component:
    notes:
    - cỡ chữ body 18px, vùng chạm 48px+
  motion:
    notes:
    - chuyển động nhẹ, không nảy, không parallax
checklist:
- Chữ ≥ 18px
- Không lộ dữ liệu trong thông báo
---

# Healthcare · Y tế

## Tổng quan

Điềm tĩnh, dễ đọc, bao trùm: ngôn ngữ đơn giản, chữ lớn, đặt lịch không rào cản, quyền riêng tư ở mọi nơi.

## Khi nào dùng / không dùng

**Dùng khi**

- phòng khám, bệnh viện, khám từ xa, nhà thuốc

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- đặt lịch trong 3 bước, chọn bác sĩ/khung giờ rõ
- thông tin bác sĩ, chuyên khoa, giá dịch vụ
- nhắc lịch, chỉ đường
- người lớn tuổi đọc được (chữ ≥ 18px)

**Tín hiệu tin cậy:**
- chứng chỉ hành nghề, giấy phép cơ sở
- ảnh bác sĩ và không gian thật
- câu chuyện bệnh nhân (có đồng ý)
- bảo mật hồ sơ sức khỏe

**Quy định cần biết:**
- HIPAA (Mỹ) / GDPR dữ liệu nhạy cảm / Nghị định 13/2023 (dữ liệu sức khỏe là dữ liệu nhạy cảm)
- quy định quảng cáo dịch vụ y tế

**Mật độ dữ liệu:** spacious

**Ngữ nghĩa màu:** nền: kem/trắng ấm, tránh đỏ chói; cảnh báo: vàng/cam kèm chữ; đỏ chỉ cho khẩn cấp

**Pattern bắt buộc:** `ptn.form-validation`, `ptn.authentication`, `ptn.notifications`, `ptn.error-state`

**Cấm:**
- thuật ngữ y khoa không giải thích
- animation mạnh/nhấp nháy
- hiện thông tin sức khỏe trong push/lock screen

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Chữ ≥ 18px
- [ ] Không lộ dữ liệu trong thông báo

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.healthcare --all`.
