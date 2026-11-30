---
id: ind.education
kind: industry
name: Education
name_vi: Giáo dục
aliases:
- edtech
- e-learning
- lms
- khóa học
- trường học
summary: 'Motivation and progress: clear course structure, visible progress, low-friction practice, age-appropriate tone.'
summary_vi: 'Động lực và tiến độ: cấu trúc khóa học rõ, tiến độ hiển thị, luyện tập ít rào cản, giọng điệu hợp lứa tuổi.'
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
- education
tags:
- industry
- education
use_when:
- LMS, khóa học online, app học, trường học
avoid_when:
- —
related:
- sty.playful
- sty.claymorphism
- cmp.progress
- cmp.video-player
anti_patterns:
- anti.color-only-status
- anti.autoplay-with-sound
sources:
- title: webapp-ui-design — industry recipes
  url: own:webflow-research/webapp-ui-design-skill/references/industry-recipes.md
  type: own
maintainers:
- '@bynne2602'
user_expectations:
- biết mình đang ở đâu trong khóa (tiến độ %)
- video có phụ đề, tốc độ phát
- học tiếp từ chỗ dừng
- phụ huynh/giáo viên xem báo cáo
trust_signals:
- giảng viên thật + kinh nghiệm
- giáo trình chi tiết
- cảm nhận học viên, kết quả trước/sau
- chứng nhận
regulations:
- COPPA (trẻ < 13, Mỹ) / quy định bảo vệ dữ liệu trẻ em
- 'Nghị định 13/2023: dữ liệu trẻ em cần đồng ý của phụ huynh'
data_density: comfortable
color_semantics:
  đúng/sai: xanh/đỏ + icon ✓✗ + chữ
  tiến độ: màu thương hiệu
must_have_patterns:
- ptn.onboarding
- ptn.empty-state
- ptn.notifications
forbidden:
- gamification gây nghiện cho trẻ (streak ép buộc)
- quảng cáo trong app cho trẻ em
checklist:
- Tiến độ hiển thị
- Phụ đề video
---

# Education · Giáo dục

## Tổng quan

Động lực và tiến độ: cấu trúc khóa học rõ, tiến độ hiển thị, luyện tập ít rào cản, giọng điệu hợp lứa tuổi.

## Khi nào dùng / không dùng

**Dùng khi**

- LMS, khóa học online, app học, trường học

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- biết mình đang ở đâu trong khóa (tiến độ %)
- video có phụ đề, tốc độ phát
- học tiếp từ chỗ dừng
- phụ huynh/giáo viên xem báo cáo

**Tín hiệu tin cậy:**
- giảng viên thật + kinh nghiệm
- giáo trình chi tiết
- cảm nhận học viên, kết quả trước/sau
- chứng nhận

**Quy định cần biết:**
- COPPA (trẻ < 13, Mỹ) / quy định bảo vệ dữ liệu trẻ em
- Nghị định 13/2023: dữ liệu trẻ em cần đồng ý của phụ huynh

**Mật độ dữ liệu:** comfortable

**Ngữ nghĩa màu:** đúng/sai: xanh/đỏ + icon ✓✗ + chữ; tiến độ: màu thương hiệu

**Pattern bắt buộc:** `ptn.onboarding`, `ptn.empty-state`, `ptn.notifications`

**Cấm:**
- gamification gây nghiện cho trẻ (streak ép buộc)
- quảng cáo trong app cho trẻ em

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Tiến độ hiển thị
- [ ] Phụ đề video

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.education --all`.
