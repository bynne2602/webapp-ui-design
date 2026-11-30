---
id: ind.nonprofit
kind: industry
name: Nonprofit & Charity
name_vi: Phi lợi nhuận / quỹ từ thiện
aliases:
- charity
- ngo
- donation
- fundraising
- quỹ
- từ thiện
summary: 'Make giving easy and impact visible: donate from every page, suggested amounts tied to impact, stories and transparent use of funds.'
summary_vi: 'Quyên góp dễ, tác động thấy được: nút quyên góp mọi trang, mức gợi ý gắn tác động, câu chuyện thật, minh bạch dùng tiền.'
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
- nonprofit
tags:
- industry
- nonprofit
- donation
use_when:
- quỹ, tổ chức phi lợi nhuận, chiến dịch gây quỹ, cộng đồng
avoid_when:
- —
related:
- sty.warm-light
- ptn.section-donation
anti_patterns:
- anti.confirmshaming
- anti.fake-urgency
sources:
- title: Donorbox — Best nonprofit websites
  url: https://donorbox.org/nonprofit-blog/great-nonprofit-websites
  type: article
  accessed: '2026-11-28'
- title: webapp-ui-design — nghiên cứu ngành 11/2026
  url: own:docs/research/industries.md
  type: own
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
user_expectations:
- biết tiền đi đâu
- quyên góp ≤ 3 bước, chọn một lần/hằng tháng
- nhận biên nhận
- câu chuyện người thật
trust_signals:
- báo cáo tài chính/kiểm toán
- số liệu tác động có nguồn
- giấy phép thành lập quỹ
- đối tác
regulations:
- quy định về quỹ xã hội, từ thiện (VN)
- bảo vệ dữ liệu nhà hảo tâm
data_density: spacious
color_semantics:
  donate: 'một màu nhấn ấm dành riêng cho nút Quyên góp (DIFFA: nút đỏ lớn mọi trang)'
must_have_patterns:
- ptn.section-donation
- ptn.section-stats
- ptn.section-story-timeline
forbidden:
- ảnh khai thác nỗi đau
- mặc định tick quyên góp định kỳ không báo
- phí xử lý ẩn
checklist:
- Donate mọi trang
- Mức gợi ý + tác động
- Minh bạch tài chính
---

# Nonprofit & Charity · Phi lợi nhuận / quỹ từ thiện

## Tổng quan

Quyên góp dễ, tác động thấy được: nút quyên góp mọi trang, mức gợi ý gắn tác động, câu chuyện thật, minh bạch dùng tiền.

## Khi nào dùng / không dùng

**Dùng khi**

- quỹ, tổ chức phi lợi nhuận, chiến dịch gây quỹ, cộng đồng

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- biết tiền đi đâu
- quyên góp ≤ 3 bước, chọn một lần/hằng tháng
- nhận biên nhận
- câu chuyện người thật

**Tín hiệu tin cậy:**
- báo cáo tài chính/kiểm toán
- số liệu tác động có nguồn
- giấy phép thành lập quỹ
- đối tác

**Quy định cần biết:**
- quy định về quỹ xã hội, từ thiện (VN)
- bảo vệ dữ liệu nhà hảo tâm

**Mật độ dữ liệu:** spacious

**Ngữ nghĩa màu:** donate: một màu nhấn ấm dành riêng cho nút Quyên góp (DIFFA: nút đỏ lớn mọi trang)

**Pattern bắt buộc:** `ptn.section-donation`, `ptn.section-stats`, `ptn.section-story-timeline`

**Cấm:**
- ảnh khai thác nỗi đau
- mặc định tick quyên góp định kỳ không báo
- phí xử lý ẩn

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Donate mọi trang
- [ ] Mức gợi ý + tác động
- [ ] Minh bạch tài chính

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.nonprofit --all`.
