---
id: ind.government
kind: industry
name: Government & Public Services
name_vi: Chính phủ / dịch vụ công
aliases:
- public service
- gov
- dịch vụ công
- cổng thông tin
- e-government
summary: 'Everyone must succeed first time: plain language, one thing per page, check answers, error summaries, accessibility by default.'
summary_vi: 'Ai cũng phải làm được ngay lần đầu: ngôn ngữ đơn giản, mỗi trang một việc, kiểm tra câu trả lời, tóm tắt lỗi, tiếp cận mặc định.'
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
- government
tags:
- industry
- government
- accessibility
use_when:
- cổng dịch vụ công, khai báo, cấp phép, thuế
avoid_when:
- —
related:
- a11y.wcag-22-aa
- ptn.multi-step-form
- cmp.stepper
anti_patterns:
- anti.placeholder-as-label
- anti.disabled-button-no-reason
sources:
- title: GOV.UK Design System
  url: https://design-system.service.gov.uk/
  type: guideline
  accessed: '2026-11-28'
- title: GOV.UK — Government design principles
  url: https://www.gov.uk/guidance/government-design-principles
  type: guideline
  accessed: '2026-11-28'
- title: Supernova — Top 10 government design systems
  url: https://www.supernova.io/blog/top-10-government-design-systems-enhancing-digital-public-services
  type: article
  accessed: '2026-11-28'
- title: webapp-ui-design — nghiên cứu ngành 11/2026
  url: own:docs/research/industries.md
  type: own
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
user_expectations:
- biết cần chuẩn bị gì và mất bao lâu
- lưu và quay lại
- mã hồ sơ + trạng thái
- hỗ trợ khi bị kẹt
trust_signals:
- tên miền .gov.vn
- dấu hiệu nhận diện chính thức
- chính sách bảo mật rõ
regulations:
- tiếp cận cho người khuyết tật
- Nghị định 13/2023 dữ liệu cá nhân
- Luật giao dịch điện tử
data_density: comfortable
color_semantics:
  chủ đạo: tối giản, contrast cao; màu chỉ cho trạng thái
must_have_patterns:
- ptn.multi-step-form
- ptn.form-validation
- ptn.error-state
forbidden:
- CAPTCHA khó không có thay thế
- hết phiên không cảnh báo
- PDF làm form chính
industry_constraints:
  pattern:
    notes:
    - question pages, check answers, confirmation page, task list, step-by-step navigation (GOV.UK)
  cmp.announcement-bar:
    notes:
    - phase banner BETA + link góp ý
checklist:
- Một câu hỏi mỗi trang khi phức tạp
- Có bước kiểm tra
- Error summary
---

# Government & Public Services · Chính phủ / dịch vụ công

## Tổng quan

Ai cũng phải làm được ngay lần đầu: ngôn ngữ đơn giản, mỗi trang một việc, kiểm tra câu trả lời, tóm tắt lỗi, tiếp cận mặc định.

## Khi nào dùng / không dùng

**Dùng khi**

- cổng dịch vụ công, khai báo, cấp phép, thuế

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- biết cần chuẩn bị gì và mất bao lâu
- lưu và quay lại
- mã hồ sơ + trạng thái
- hỗ trợ khi bị kẹt

**Tín hiệu tin cậy:**
- tên miền .gov.vn
- dấu hiệu nhận diện chính thức
- chính sách bảo mật rõ

**Quy định cần biết:**
- tiếp cận cho người khuyết tật
- Nghị định 13/2023 dữ liệu cá nhân
- Luật giao dịch điện tử

**Mật độ dữ liệu:** comfortable

**Ngữ nghĩa màu:** chủ đạo: tối giản, contrast cao; màu chỉ cho trạng thái

**Pattern bắt buộc:** `ptn.multi-step-form`, `ptn.form-validation`, `ptn.error-state`

**Cấm:**
- CAPTCHA khó không có thay thế
- hết phiên không cảnh báo
- PDF làm form chính

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Một câu hỏi mỗi trang khi phức tạp
- [ ] Có bước kiểm tra
- [ ] Error summary

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.government --all`.
