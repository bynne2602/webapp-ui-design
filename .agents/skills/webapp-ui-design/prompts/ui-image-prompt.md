# Prompt: ảnh mockup UI (Midjourney / DALL·E / Imagen / Flux)

Sinh nhanh: `uid brief --purpose "<…>" --platform <p> --form-factor <ff> --industry <i> --style <s> --prompt image`

## Khung
```
{form_factor} {platform} UI screenshot of a {purpose} for a {industry} product,
{style} style: {visual_traits.color}, {visual_traits.surface}, {visual_traits.radius} corners,
{typography} typography, layout: {regions}, primary action: {primary_cta},
realistic content in Vietnamese, crisp 2x, flat front view, no device frame, no logos, no watermark
--ar {9:19.5 phone | 4:3 tablet | 16:10 desktop}
```

## Luật
- Không nêu tên thương hiệu/sản phẩm thật, không “in the style of <app>”.
- Ghi tỷ lệ theo form factor; nói rõ “no device frame” nếu cần ảnh phẳng.
- Ảnh sinh ra chỉ là **moodboard**: chữ trong ảnh AI thường sai dấu tiếng Việt; dựng lại bằng code + token.
- Muốn bộ nhiều màn hình đồng nhất: giữ nguyên câu style + màu, chỉ đổi `purpose`/`regions`.

## Ví dụ
```
phone iOS UI screenshot of a personal budget overview for a fintech product,
corporate-trust style: deep blue primary with green/red for gain/loss, white cards on light grey,
12px corners, clean sans typography, layout: balance header, 4 stat tiles, spending line chart, recent transactions list, bottom tab bar with 4 items,
realistic content in Vietnamese, crisp 2x, flat front view, no device frame, no logos --ar 9:19.5
```
