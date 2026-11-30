---
id: ind.legal
kind: industry
name: Legal & Professional Services
name_vi: Luật / dịch vụ chuyên nghiệp
aliases:
- law firm
- lawyer
- attorney
- accounting
- consulting
- văn phòng luật
- kế toán
- tư vấn
summary: 'Credibility and clarity: plain-language practice areas, real people, visible contact and intake, transparent fees where possible.'
summary_vi: 'Uy tín và rõ ràng: lĩnh vực hành nghề bằng lời dễ hiểu, người thật, liên hệ và tiếp nhận hồ sơ dễ thấy, phí minh bạch khi có thể.'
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
- legal
tags:
- industry
- professional
- trust
use_when:
- văn phòng luật, kế toán, tư vấn, kiến trúc
avoid_when:
- —
related:
- sty.editorial
- ptn.section-team
anti_patterns:
- anti.ai-generic-look
sources:
- title: Clio — Best law firm websites
  url: https://www.clio.com/en-gb/blog/best-law-firm-websites/
  type: article
  accessed: '2026-11-28'
- title: webapp-ui-design — nghiên cứu ngành 11/2026
  url: own:docs/research/industries.md
  type: own
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
user_expectations:
- hiểu ngay văn phòng có làm vụ việc của mình không
- biết chi phí/cách tính phí
- gặp được luật sư cụ thể
- liên hệ nhanh, bảo mật
trust_signals:
- hồ sơ luật sư có ảnh thật, chứng chỉ
- case study/bài phân tích chuyên môn (Macfarlanes)
- đánh giá khách hàng
- giấy phép hành nghề
regulations:
- quy tắc đạo đức nghề luật về quảng cáo (không hứa kết quả)
- bảo mật thông tin khách hàng
data_density: comfortable
color_semantics:
  chủ đạo: trung tính sâu + 1 màu nhấn; serif tiêu đề hợp (sty.editorial)
must_have_patterns:
- ptn.section-team
- ptn.multi-step-form
- ptn.section-faq
forbidden:
- hứa thắng kiện
- ảnh stock búa gỗ/cán cân
- form liên hệ 15 ô
industry_constraints:
  pattern:
    notes:
    - 'intake: một ô “Mô tả vấn đề của bạn” trước, chi tiết sau (Winckworth Sherwood)'
    - 3 lối vào theo loại khách + phí công khai (Maples Solicitors)
checklist:
- Lĩnh vực bằng lời dễ hiểu
- Ảnh người thật
- Liên hệ trên mọi trang
---

# Legal & Professional Services · Luật / dịch vụ chuyên nghiệp

## Tổng quan

Uy tín và rõ ràng: lĩnh vực hành nghề bằng lời dễ hiểu, người thật, liên hệ và tiếp nhận hồ sơ dễ thấy, phí minh bạch khi có thể.

## Khi nào dùng / không dùng

**Dùng khi**

- văn phòng luật, kế toán, tư vấn, kiến trúc

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- hiểu ngay văn phòng có làm vụ việc của mình không
- biết chi phí/cách tính phí
- gặp được luật sư cụ thể
- liên hệ nhanh, bảo mật

**Tín hiệu tin cậy:**
- hồ sơ luật sư có ảnh thật, chứng chỉ
- case study/bài phân tích chuyên môn (Macfarlanes)
- đánh giá khách hàng
- giấy phép hành nghề

**Quy định cần biết:**
- quy tắc đạo đức nghề luật về quảng cáo (không hứa kết quả)
- bảo mật thông tin khách hàng

**Mật độ dữ liệu:** comfortable

**Ngữ nghĩa màu:** chủ đạo: trung tính sâu + 1 màu nhấn; serif tiêu đề hợp (sty.editorial)

**Pattern bắt buộc:** `ptn.section-team`, `ptn.multi-step-form`, `ptn.section-faq`

**Cấm:**
- hứa thắng kiện
- ảnh stock búa gỗ/cán cân
- form liên hệ 15 ô

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Lĩnh vực bằng lời dễ hiểu
- [ ] Ảnh người thật
- [ ] Liên hệ trên mọi trang

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.legal --all`.
