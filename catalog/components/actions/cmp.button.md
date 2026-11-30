---
id: cmp.button
kind: component
name: Button
name_vi: Nút bấm
aliases:
- btn
- nút
- cta button
- call to action
summary: Triggers an action. One primary per view; secondary/tertiary for the rest.
summary_vi: Kích hoạt một hành động. Mỗi màn hình chỉ một nút primary, còn lại dùng secondary/tertiary.
status: stable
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
- action
- cta
- core
use_when:
- người dùng cần thực hiện một hành động (lưu, gửi, mua)
- điểm chuyển đổi chính của section
avoid_when:
- điều hướng sang trang khác mà không có tác dụng phụ → dùng link
- bật/tắt một trạng thái → dùng cmp.switch
related:
- cmp.icon-button
- cmp.fab
- cmp.segmented-control
- mot.button-press
- a11y.target-size
anti_patterns:
- anti.multiple-primary-cta
- anti.div-as-button
- anti.disabled-button-no-reason
tokens:
- button.primary.bg
- button.primary.fg
- button.radius
- button.height
- color.focus.ring
- size.target.min
platform_overrides:
  ios:
    notes:
    - nút primary toàn chiều ngang ở đáy màn hình cho flow tuyến tính
    - label Title Case/Sentence case theo HIG, không viết hoa
  android:
    notes:
    - 'Material 3: filled button cho primary, tonal cho nhấn mạnh vừa, chiều cao 40dp, vùng chạm 48dp'
  windows:
    notes:
    - accent button cho hành động mặc định của dialog; Enter kích hoạt nút mặc định
form_factor_overrides:
  phone:
    notes:
    - chiều cao ≥ 44–48px; nút chính đặt trong vùng ngón cái (nửa dưới)
  desktop:
    notes:
    - md 40px là mặc định; có thể dùng sm 32px trong toolbar dày
a11y:
- dùng <button>, không dùng div
- contrast label ≥ 4.5:1, viền/nền nút ≥ 3:1 với nền xung quanh
- vùng chạm ≥ 24×24px (2.5.8), ≥ 44px trên touch
- nút chỉ icon phải có aria-label
references:
- ref-000001
- ref-000002
- ref-000015
- ref-000039
sources:
- title: Material 3 — Buttons
  url: https://m3.material.io/components/all-buttons
  type: guideline
  accessed: '2026-11-28'
- title: 21st.dev — Balloon Button (Malay Patel, MIT)
  url: https://21st.dev/@pmalay694/components/balloon-button
  type: article
  accessed: '2026-11-28'
  note: bản gốc WebGL/three.js; catalog dùng bản CSS tự viết
- title: Duolingo — trang chủ (nút 3D có cạnh đáy)
  url: https://www.duolingo.com
  type: article
  accessed: '2026-11-28'
  note: quan sát cấu trúc nút, không lấy màu/thương hiệu
maintainers:
- '@bynne2602'
anatomy:
- container
- label
- leading icon (tùy chọn)
- trailing icon (tùy chọn)
- spinner (khi loading)
variants:
- name: primary
  use: hành động chính, tối đa 1/màn
- name: secondary
  use: hành động phụ cạnh primary
- name: tertiary / ghost
  use: hành động ít quan trọng, trong toolbar
- name: destructive
  use: xóa, hủy không hoàn tác — luôn kèm xác nhận
- name: link
  use: hành động nhẹ nằm trong văn bản
- name: soft / tonal
  use: nền nhạt của màu nhấn, chữ đậm màu nhấn — hành động phụ nhưng quan trọng (Material 3 tonal)
- name: outline
  use: viền 1–1.5px, nền trong — cạnh nút primary
- name: pill
  use: bo tròn hoàn toàn — playful, consumer app; không trộn với nút vuông trên cùng màn
- name: icon + label / arrow-slide
  use: mũi tên → dịch 2–4px khi hover; cho CTA điều hướng “Xem bảng giá →”
- name: pressable 3D
  use: cạnh đáy đặc (box-shadow 0 4px 0) lún xuống khi nhấn — giáo dục, game nhẹ (kiểu Duolingo)
- name: balloon (phồng)
  use: pill có gradient tròn + highlight trong + bóng mềm, nhấn thì nén lò xo (scale 0.94 → 1.02 → 1); playful/kids/F&B. Bản gốc WebGL (21st.dev)
    chỉ để tham khảo — dùng CSS
- name: brutal offset
  use: viền đen 2px + bóng cứng lệch, nhấn thì dịch vào chỗ bóng — sty.neo-brutalism
- name: sheen / shine
  use: vệt sáng quét qua 1 lần khi hover — chỉ 1 CTA marketing, tắt khi reduced motion
- name: magnetic
  use: nút hút nhẹ theo con trỏ ≤ 6px — agency/portfolio desktop; không dùng trong app, form
- name: text-underline
  use: link-button gạch chân vẽ dần — sty.luxe/editorial thay nút tô màu
sizes:
- name: sm
  height: 32px
- name: md
  height: 40px
- name: lg
  height: 48px (mặc định trên touch)
states:
- default
- hover
- focus-visible
- pressed
- disabled
- loading
behavior:
  role: button
  keyboard:
  - Enter/Space kích hoạt
  - Tab đi tới
  focus: focus ring 2px, offset 2px, màu color.focus.ring
content_rules:
- 'động từ + đối tượng: “Tạo dự án”, không “OK”'
- ≤ 3 từ ở nút primary; tiếng Việt dài hơn tiếng Anh ~30% → để nút co giãn
- không viết hoa toàn bộ trừ khi style yêu cầu (sty.neo-brutalism)
native_equivalent:
  ios: Button + .buttonStyle(.borderedProminent)
  android: Button / FilledTonalButton (Material 3)
  windows: Button (AccentButtonStyle)
  macos: Button (.borderedProminent)
checklist:
- Một primary mỗi vùng
- Có đủ 6 state
- Label là động từ
- Loading không làm nhảy layout
- Focus ring nhìn thấy trên mọi nền
- Một kiểu nút chính trên toàn site (không trộn balloon + brutal)
- Hiệu ứng hover/press có reduced-motion fallback
implementations:
  html-css: |-
    <button class="btn btn--primary" type="button">Tạo dự án</button>
    <style>
    .btn{display:inline-flex;align-items:center;gap:var(--space-2);min-height:var(--button-height);padding:0 var(--button-padding-x);
      border:0;border-radius:var(--button-radius);font:var(--font-weight-semibold) var(--font-size-sm)/1 var(--font-family-sans);cursor:pointer;
      transition:background-color var(--motion-duration-fast) var(--motion-easing-standard),transform var(--motion-duration-fast)}
    .btn--primary{background:var(--button-primary-bg);color:var(--button-primary-fg)}
    .btn--primary:hover{background:var(--button-primary-bg-hover)}
    .btn:active{transform:scale(.98)}
    .btn:focus-visible{outline:var(--focus-width) solid var(--focus-ring);outline-offset:var(--focus-offset)}
    .btn:disabled{opacity:.55;cursor:not-allowed}
    </style>
  swiftui: |-
    Button("Tạo dự án") { create() }
        .buttonStyle(.borderedProminent)
        .controlSize(.large)
  compose: |-
    Button(onClick = { create() }, modifier = Modifier.heightIn(min = 48.dp)) {
        Text("Tạo dự án")
    }
---

# Button · Nút bấm

## Tổng quan

Kích hoạt một hành động. Mỗi màn hình chỉ một nút primary, còn lại dùng secondary/tertiary.

## Khi nào dùng / không dùng

**Dùng khi**

- người dùng cần thực hiện một hành động (lưu, gửi, mua)
- điểm chuyển đổi chính của section

**Không dùng khi**

- điều hướng sang trang khác mà không có tác dụng phụ → dùng link
- bật/tắt một trạng thái → dùng cmp.switch

## Giải phẫu & biến thể

**Giải phẫu:** container · label · leading icon (tùy chọn) · trailing icon (tùy chọn) · spinner (khi loading)

**Biến thể:**
- `primary` — hành động chính, tối đa 1/màn
- `secondary` — hành động phụ cạnh primary
- `tertiary / ghost` — hành động ít quan trọng, trong toolbar
- `destructive` — xóa, hủy không hoàn tác — luôn kèm xác nhận
- `link` — hành động nhẹ nằm trong văn bản
- `soft / tonal` — nền nhạt của màu nhấn, chữ đậm màu nhấn — hành động phụ nhưng quan trọng (Material 3 tonal)
- `outline` — viền 1–1.5px, nền trong — cạnh nút primary
- `pill` — bo tròn hoàn toàn — playful, consumer app; không trộn với nút vuông trên cùng màn
- `icon + label / arrow-slide` — mũi tên → dịch 2–4px khi hover; cho CTA điều hướng “Xem bảng giá →”
- `pressable 3D` — cạnh đáy đặc (box-shadow 0 4px 0) lún xuống khi nhấn — giáo dục, game nhẹ (kiểu Duolingo)
- `balloon (phồng)` — pill có gradient tròn + highlight trong + bóng mềm, nhấn thì nén lò xo (scale 0.94 → 1.02 → 1); playful/kids/F&B. Bản gốc WebGL (21st.dev) chỉ để tham khảo — dùng CSS
- `brutal offset` — viền đen 2px + bóng cứng lệch, nhấn thì dịch vào chỗ bóng — sty.neo-brutalism
- `sheen / shine` — vệt sáng quét qua 1 lần khi hover — chỉ 1 CTA marketing, tắt khi reduced motion
- `magnetic` — nút hút nhẹ theo con trỏ ≤ 6px — agency/portfolio desktop; không dùng trong app, form
- `text-underline` — link-button gạch chân vẽ dần — sty.luxe/editorial thay nút tô màu

**Kích thước:** sm 32px, md 40px, lg 48px (mặc định trên touch)

**Nội dung:**
- động từ + đối tượng: “Tạo dự án”, không “OK”
- ≤ 3 từ ở nút primary; tiếng Việt dài hơn tiếng Anh ~30% → để nút co giãn
- không viết hoa toàn bộ trừ khi style yêu cầu (sty.neo-brutalism)

**Hành vi:** role `button`. Bàn phím: Enter/Space kích hoạt; Tab đi tới. Focus: focus ring 2px, offset 2px, màu color.focus.ring

## Theo nền tảng

- **iOS / iPadOS**: nút primary toàn chiều ngang ở đáy màn hình cho flow tuyến tính; label Title Case/Sentence case theo HIG, không viết hoa
- **Android**: Material 3: filled button cho primary, tonal cho nhấn mạnh vừa, chiều cao 40dp, vùng chạm 48dp
- **Windows**: accent button cho hành động mặc định của dialog; Enter kích hoạt nút mặc định
- **phone**: chiều cao ≥ 44–48px; nút chính đặt trong vùng ngón cái (nửa dưới)
- **desktop**: md 40px là mặc định; có thể dùng sm 32px trong toolbar dày

**Tương đương native:** ios: `Button + .buttonStyle(.borderedProminent)`; android: `Button / FilledTonalButton (Material 3)`; windows: `Button (AccentButtonStyle)`; macos: `Button (.borderedProminent)`

## Trạng thái

- `default`
- `hover` — chỉ khi input có hover (pointer); không dựa vào hover để lộ thông tin
- `focus-visible`
- `pressed` — scale 0.97–0.98 hoặc tối nền 1 bậc, ≤ 120ms
- `disabled` — giảm contrast nhưng vẫn đọc được; giải thích vì sao bị khóa ở gần đó
- `loading` — giữ nguyên bề rộng, thay label bằng spinner + aria-busy, chặn bấm lặp

## Accessibility

- dùng <button>, không dùng div
- contrast label ≥ 4.5:1, viền/nền nút ≥ 3:1 với nền xung quanh
- vùng chạm ≥ 24×24px (2.5.8), ≥ 44px trên touch
- nút chỉ icon phải có aria-label

## Code mẫu

**html-css**

```html
<button class="btn btn--primary" type="button">Tạo dự án</button>
<style>
.btn{display:inline-flex;align-items:center;gap:var(--space-2);min-height:var(--button-height);padding:0 var(--button-padding-x);
  border:0;border-radius:var(--button-radius);font:var(--font-weight-semibold) var(--font-size-sm)/1 var(--font-family-sans);cursor:pointer;
  transition:background-color var(--motion-duration-fast) var(--motion-easing-standard),transform var(--motion-duration-fast)}
.btn--primary{background:var(--button-primary-bg);color:var(--button-primary-fg)}
.btn--primary:hover{background:var(--button-primary-bg-hover)}
.btn:active{transform:scale(.98)}
.btn:focus-visible{outline:var(--focus-width) solid var(--focus-ring);outline-offset:var(--focus-offset)}
.btn:disabled{opacity:.55;cursor:not-allowed}
</style>
```

**swiftui**

```swift
Button("Tạo dự án") { create() }
    .buttonStyle(.borderedProminent)
    .controlSize(.large)
```

**compose**

```kotlin
Button(onClick = { create() }, modifier = Modifier.heightIn(min = 48.dp)) {
    Text("Tạo dự án")
}
```

## Checklist

- [ ] Một primary mỗi vùng
- [ ] Có đủ 6 state
- [ ] Label là động từ
- [ ] Loading không làm nhảy layout
- [ ] Focus ring nhìn thấy trên mọi nền
- [ ] Một kiểu nút chính trên toàn site (không trộn balloon + brutal)
- [ ] Hiệu ứng hover/press có reduced-motion fallback

## Reference tiêu biểu

- `ref-000001` — Lumen — landing SaaS AI (demo tự viết)
- `ref-000002` — Lumen — landing SaaS AI, mobile
- `ref-000015` — Hover & cursor: nút letter-roll, magnetic
- `ref-000039` — Mizlala — CTA tách riêng Pickup và Delivery
