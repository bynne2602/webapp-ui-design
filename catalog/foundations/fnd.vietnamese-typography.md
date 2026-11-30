---
id: fnd.vietnamese-typography
kind: foundation
name: Vietnamese Typography
name_vi: Chữ tiếng Việt
aliases:
- vietnamese fonts
- tiếng việt
- dấu tiếng việt
- vi-VN
summary: Fonts with full Vietnamese diacritics, extra line-height for stacked marks, longer strings and vi-VN number/date/currency formats.
summary_vi: Font đủ dấu tiếng Việt, line-height cao hơn cho dấu chồng, chuỗi dài hơn và định dạng số/ngày/tiền vi-VN.
status: reviewed
version: 1
updated: '2026-11-28'
platforms:
- any
form_factors:
- any
themes:
- light
- dark
- high-contrast
tags:
- typography
- localization
- vietnamese
use_when:
- mọi giao diện có tiếng Việt
avoid_when:
- —
related:
- fnd.font-pairing
- fnd.type-scale
- cmp.text-field
- cmp.date-picker
anti_patterns:
- anti.low-contrast-text
tokens:
- font.line-height.vietnamese
- font.family.sans
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Vietnamese Typography (Donny Trương)
  url: https://vietnamesetypography.com/
  type: article
  accessed: '2026-11-28'
  note: Kiểm dấu phụ và dấu thanh xếp chồng; nhiều font hỗ trợ sai tổ hợp này.
maintainers:
- '@bynne2602'
scale:
  font đủ dấu (Google Fonts): Be Vietnam Pro, Inter, Roboto, Noto Sans/Serif, Montserrat, Lexend, Source Serif 4, Nunito
  line-height: body 1.6 (thay vì 1.5); tiêu đề ≥ 1.2 để dấu không chạm dòng trên
  độ dài chuỗi: dài hơn tiếng Anh ~20–35%
  tiền tệ: 1.250.000 ₫ (Intl.NumberFormat('vi-VN',{style:'currency',currency:'VND'}))
  ngày: '28/11/2026; thứ: T2…CN; tuần bắt đầu thứ Hai'
  giờ: '24h: 14:30'
rules:
- không dùng font thiếu dấu rồi để trình duyệt ghép font khác (dấu lệch)
- 'không viết hoa toàn bộ đoạn dài: dấu trên chữ hoa bị chật'
- tránh line-height < 1.1 với chữ có dấu
- để nút co giãn theo nội dung, không cố định bề rộng
- sắp xếp theo locale (Intl.Collator('vi'))
token_group: font
checklist:
- Test chuỗi “Ượng Ỷ Ữ Ộ” ở mọi cỡ
- Định dạng ₫ đúng
- Nút không cắt chữ
---

# Vietnamese Typography · Chữ tiếng Việt

## Tổng quan

Font đủ dấu tiếng Việt, line-height cao hơn cho dấu chồng, chuỗi dài hơn và định dạng số/ngày/tiền vi-VN.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi giao diện có tiếng Việt

**Không dùng khi**

- —

## Giải phẫu & biến thể

- font đủ dấu (Google Fonts): Be Vietnam Pro, Inter, Roboto, Noto Sans/Serif, Montserrat, Lexend, Source Serif 4, Nunito
- line-height: body 1.6 (thay vì 1.5); tiêu đề ≥ 1.2 để dấu không chạm dòng trên
- độ dài chuỗi: dài hơn tiếng Anh ~20–35%
- tiền tệ: 1.250.000 ₫ (Intl.NumberFormat('vi-VN',{style:'currency',currency:'VND'}))
- ngày: 28/11/2026; thứ: T2…CN; tuần bắt đầu thứ Hai
- giờ: 24h: 14:30

**Luật:**
- không dùng font thiếu dấu rồi để trình duyệt ghép font khác (dấu lệch)
- không viết hoa toàn bộ đoạn dài: dấu trên chữ hoa bị chật
- tránh line-height < 1.1 với chữ có dấu
- để nút co giãn theo nội dung, không cố định bề rộng
- sắp xếp theo locale (Intl.Collator('vi'))

**Nhóm token:** `font`

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Test chuỗi “Ượng Ỷ Ữ Ộ” ở mọi cỡ
- [ ] Định dạng ₫ đúng
- [ ] Nút không cắt chữ

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs fnd.vietnamese-typography --all`.
