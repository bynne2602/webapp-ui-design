# Accessibility floor (không được thấp hơn)

Chuẩn: WCAG 2.2 AA (`a11y.wcag-22-aa`). Đây là sàn, không phải trần.

| Hạng mục | Ngưỡng | Entity | Kiểm |
|---|---|---|---|
| Contrast chữ | 4.5:1 (chữ ≥ 24px hoặc 18.66px đậm: 3:1) | `fnd.color-contrast` | `uid check contrast` |
| Contrast UI / icon / viền input | 3:1 | `fnd.color-contrast` | `uid check contrast` |
| High-contrast theme | 7:1 chữ, 4.5:1 UI | `fnd.color-contrast` | `--preset` + theme hc |
| Focus | thấy rõ, ≥ 2px, contrast 3:1, không bị che | `a11y.focus-visible` | `check ux` (outline-none) |
| Vùng chạm | 24×24 CSS px tối thiểu; 44 iOS; 48 Android | `a11y.target-size` | `check target-size --touch` |
| Label | mọi input có label hiển thị | `anti.placeholder-as-label` | `check ux` |
| Tên nút | icon button có tên truy cập | `anti.unlabeled-icon-button` | `check ux` |
| Màu | không truyền nghĩa chỉ bằng màu | `a11y.color-independence` | thủ công |
| Zoom / scale | 200% không mất nội dung; không chặn zoom | `a11y.text-scaling`, `anti.disabled-zoom` | `check ux` |
| Motion | `prefers-reduced-motion` có fallback | `mot.reduced-motion` | `check motion` |
| Bàn phím | đi hết bằng Tab, không bẫy focus (trừ dialog) | `int.focus-management` | thủ công |
| Screen reader | landmark, heading đúng thứ tự, live region | `a11y.screen-readers` | thủ công |
| Lỗi form | nêu lỗi + cách sửa cạnh field | `ptn.form-validation` | thủ công |
| Ảnh | alt có nghĩa / `alt=""` khi trang trí | `anti.missing-alt-text` | `check ux` |

## Snippet
```css
:focus-visible { outline: var(--focus-width, 2px) solid var(--color-focus-ring); outline-offset: 2px; }
.sr-only { position:absolute; width:1px; height:1px; padding:0; margin:-1px; overflow:hidden; clip:rect(0 0 0 0); white-space:nowrap; border:0; }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important; scroll-behavior: auto !important; } }
```
