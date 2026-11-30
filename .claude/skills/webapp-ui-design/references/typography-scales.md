# Typography scales

Token `font.size.*`, `font.line-height.*`, `font.weight.*` · Entity `fnd.type-scale`, `fnd.font-pairing`, `fnd.vietnamese-typography`.

## Thang mặc định (ratio ~1.25, base 16px)
| Token | px | Dùng | line-height |
|---|---|---|---|
| `font.size.xs` | 12 | chú thích, badge | 1.5 |
| `font.size.sm` | 14 | label, bảng dày | 1.5 |
| `font.size.base` | 16 | body (tối thiểu cho input mobile để iOS không zoom) | 1.6 tiếng Việt |
| `font.size.lg` | 18 | body lớn, lead | 1.6 |
| `font.size.xl`–`2xl` | 20–24 | tiêu đề card, H3 | 1.35 |
| `font.size.3xl`–`4xl` | 30–36 | H2 | 1.2 |
| `font.size.5xl`+ / `display` | 48+ | hero | 1.05–1.1, tracking âm nhẹ |

## Luật
- ≤ 2 họ font (1 sans + tuỳ chọn 1 serif/mono). ≤ 7 cỡ trên một màn hình.
- Độ dài dòng 60–75 ký tự (`size.container.md` hoặc `max-width: 70ch`).
- Số trong bảng: `font-variant-numeric: tabular-nums`.
- Display dùng `clamp(2.5rem, 5vw + 1rem, 4.5rem)`.
- Mobile: body 16–17, không dưới 14 cho nội dung.

## Theo phong cách
| Style | Gợi ý |
|---|---|
| `sty.minimal`, `sty.swiss` | 1 sans grotesk, tương phản cỡ mạnh |
| `sty.editorial` | serif display + sans body |
| `sty.neo-brutalism` | grotesk đậm/condensed, mono phụ |
| `sty.corporate-trust` | sans trung tính, weight 400/600 |
| `sty.playful` | sans tròn, weight 600–800 |

Font hỗ trợ tiếng Việt tốt: Inter, Be Vietnam Pro, Manrope, Plus Jakarta Sans, Lexend, Noto Sans/Serif, Lora, Source Serif. Kiểm dấu chồng (ặ, ỗ, ữ) ở cỡ display.
