---
id: ind.entertainment
kind: industry
name: Entertainment & Media
name_vi: Giải trí / media
aliases:
- streaming
- music
- video
- podcast
- phim
summary: Content-forward dark UI, fast browsing rows, seamless playback, personal continuity across devices.
summary_vi: UI tối đặt nội dung lên trước, hàng duyệt nhanh, phát mượt, xem tiếp liền mạch giữa thiết bị.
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
- entertainment
tags:
- industry
- entertainment
- media
use_when:
- video, nhạc, podcast, game
avoid_when:
- —
related:
- sty.dark-tech
- cmp.video-player
- cmp.carousel
- lay.feed
anti_patterns:
- anti.autoplay-with-sound
- anti.confirmshaming
sources:
- title: webapp-ui-design — industry recipes
  url: own:webflow-research/webapp-ui-design-skill/references/industry-recipes.md
  type: own
maintainers:
- '@bynne2602'
user_expectations:
- xem tiếp ngay từ màn đầu
- duyệt theo hàng ngang thể loại
- phát nền, PiP, tải offline
- phụ đề, chất lượng tùy chọn
trust_signals:
- bản quyền rõ
- giá gói minh bạch, hủy dễ
regulations:
- phân loại độ tuổi nội dung
data_density: comfortable
color_semantics:
  nền: đen sâu, chữ xám nhạt; accent dùng cho trạng thái đang phát
must_have_patterns:
- ptn.infinite-scroll
- ptn.loading-state
- ptn.authentication
forbidden:
- autoplay có tiếng khi mở trang
- hủy gói phải gọi điện
checklist:
- Xem tiếp
- Hủy dễ
---

# Entertainment & Media · Giải trí / media

## Tổng quan

UI tối đặt nội dung lên trước, hàng duyệt nhanh, phát mượt, xem tiếp liền mạch giữa thiết bị.

## Khi nào dùng / không dùng

**Dùng khi**

- video, nhạc, podcast, game

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- xem tiếp ngay từ màn đầu
- duyệt theo hàng ngang thể loại
- phát nền, PiP, tải offline
- phụ đề, chất lượng tùy chọn

**Tín hiệu tin cậy:**
- bản quyền rõ
- giá gói minh bạch, hủy dễ

**Quy định cần biết:**
- phân loại độ tuổi nội dung

**Mật độ dữ liệu:** comfortable

**Ngữ nghĩa màu:** nền: đen sâu, chữ xám nhạt; accent dùng cho trạng thái đang phát

**Pattern bắt buộc:** `ptn.infinite-scroll`, `ptn.loading-state`, `ptn.authentication`

**Cấm:**
- autoplay có tiếng khi mở trang
- hủy gói phải gọi điện

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Xem tiếp
- [ ] Hủy dễ

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.entertainment --all`.
