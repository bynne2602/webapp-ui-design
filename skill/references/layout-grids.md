# Layout grids

Entity `fnd.grid-12-col`, `fnd.spacing-scale`, `fnd.density`, `lay.*`.

| Form factor | Cột | Margin | Gutter | Ghi chú |
|---|---|---|---|---|
| phone (< 640) | 4 | 16 | 16 | 1 cột nội dung, tab bar đáy |
| tablet (640–1023) | 8 | 24 | 20–24 | rail + 2 pane (`lay.tablet-split`) |
| desktop (1024–1439) | 12 | 32 | 24 | sidebar 240–280 |
| wide (≥ 1440) | 12 | auto (container max 1200–1440) | 24–32 | không kéo giãn chữ |

## Spacing (bội 4)
`space.1`=4 · `2`=8 · `3`=12 · `4`=16 · `6`=24 · `8`=32 · `12`=48 · `16`=64 · `24`=96. Trong component 4–16; giữa nhóm 24–32; giữa section 64–128.

## Layout theo mục đích
| Mục đích | Entity | Khung |
|---|---|---|
| Landing / marketing | `lay.landing-page` | hero → logo → feature → proof → pricing → FAQ → CTA |
| SaaS dashboard | `lay.saas-dashboard` | sidebar + topbar + KPI + chart + table |
| Admin / CRUD | `lay.admin-panel` | sidebar + list + filter + detail drawer |
| Danh sách–chi tiết | `lay.master-detail` | 2 pane, phone thành push |
| Feed | `lay.feed` | 1 cột 600–680, rail phụ desktop |
| Sản phẩm | `lay.product-detail` | gallery + buy box sticky |
| Bài viết | `lay.blog-article` | prose 680, TOC desktop |
| Portfolio | `lay.portfolio` | grid ảnh, case study |
| Editor / IDE | `lay.desktop-editor`, `lay.ide-like` | toolbar + panes resize được |
| Bento | `sty.bento` | grid 4–6 cột, ô span khác nhau, 1 ý mỗi ô |

```css
.grid { display:grid; grid-template-columns: repeat(var(--cols,4), minmax(0,1fr)); gap: var(--space-4); }
@media (min-width: 640px){ .grid{ --cols: 8; gap: var(--space-6);} }
@media (min-width: 1024px){ .grid{ --cols: 12; } }
```
