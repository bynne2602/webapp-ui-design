---
id: cmp.video-player
kind: component
name: Video Player
name_vi: Trình phát video
aliases:
- video
- media player
- hero video
summary: Video with accessible controls, captions, poster and sensible autoplay rules.
summary_vi: Video có điều khiển truy cập được, phụ đề, ảnh poster và quy tắc tự phát hợp lý.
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
input_modes:
- touch
- pointer
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- media
- entertainment
use_when:
- demo sản phẩm, khóa học, nền hero (tắt tiếng)
avoid_when:
- video nền có thông tin quan trọng không có bản chữ
related:
- cmp.image
- lay.landing-page
- ind.entertainment
anti_patterns:
- anti.autoplay-with-sound
tokens:
- radius.lg
- color.overlay.scrim
a11y:
- phụ đề (captions) cho video có lời
- video nền tự phát > 5s phải có nút dừng (2.2.2)
- overlay chữ trên video có lớp phủ 45–70%
references:
- ref-000061
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: W3C WAI — Making Audio and Video Media Accessible
  url: https://www.w3.org/WAI/media/av/
  type: spec
  accessed: '2026-11-28'
  note: Phụ đề, mô tả âm thanh, transcript, trình phát hỗ trợ trợ năng.
maintainers:
- '@bynne2602'
anatomy:
- poster
- play/pause
- timeline/scrubber
- volume
- captions toggle
- fullscreen
- PiP
variants:
- inline controls
- background loop (muted)
- lightbox
states:
- default
- loading
- error
- focus-visible
behavior:
  role: video + controls
  keyboard:
  - Space phát/dừng
  - ←/→ tua 5s
  - F toàn màn
  - C phụ đề
native_equivalent:
  ios: VideoPlayer (AVKit)
  android: Media3 PlayerView
checklist:
- Muted khi autoplay
- Có nút dừng
- Có phụ đề
---

# Video Player · Trình phát video

## Tổng quan

Video có điều khiển truy cập được, phụ đề, ảnh poster và quy tắc tự phát hợp lý.

## Khi nào dùng / không dùng

**Dùng khi**

- demo sản phẩm, khóa học, nền hero (tắt tiếng)

**Không dùng khi**

- video nền có thông tin quan trọng không có bản chữ

## Giải phẫu & biến thể

**Giải phẫu:** poster · play/pause · timeline/scrubber · volume · captions toggle · fullscreen · PiP

**Biến thể:**
- inline controls
- background loop (muted)
- lightbox

**Hành vi:** role `video + controls`. Bàn phím: Space phát/dừng; ←/→ tua 5s; F toàn màn; C phụ đề

## Theo nền tảng


**Tương đương native:** ios: `VideoPlayer (AVKit)`; android: `Media3 PlayerView`

## Trạng thái

- `default`
- `loading`
- `error`
- `focus-visible`

## Accessibility

- phụ đề (captions) cho video có lời
- video nền tự phát > 5s phải có nút dừng (2.2.2)
- overlay chữ trên video có lớp phủ 45–70%

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Muted khi autoplay
- [ ] Có nút dừng
- [ ] Có phụ đề

## Reference tiêu biểu

- `ref-000061` — Memphis Zoo — camera động vật trực tiếp; nút ủng hộ góc trên phải
