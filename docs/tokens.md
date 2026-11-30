# Design tokens

Định dạng [DTCG](https://www.designtokens.org/) (`$value`, `$type`, alias `{color.blue.600}`).

## 3 tầng
| Tầng | File | Ví dụ |
|---|---|---|
| primitive | `tokens/primitives/{color,size,type,motion}.tokens.json` | `color.blue.600`, `space.4`, `motion.duration.base` |
| semantic | `tokens/semantic/{light,dark,high-contrast}.tokens.json` | `color.action.primary`, `color.text.muted` |
| component | `tokens/component/components.tokens.json` | `button.primary.bg`, `input.border` |

Preset (`tokens/presets/*.tokens.json`) ghi đè semantic/component cho một phong cách: `minimal`, `glass`, `brutalist`, `fintech-trust`. Theme tối của preset nằm trong `$extensions["dev.uid"].themes.dark`.

## Lệnh
```bash
uid tokens list
uid tokens get color.action.primary --theme dark --preset fintech-trust
uid tokens export --to css,tailwind,swiftui,compose,flutter,figma,json --preset glass --out ./out
uid tokens generate --brand-color "#0f766e" --name clinic   # sinh preset từ màu brand, tự chọn bậc đạt contrast
uid check contrast --preset clinic
```

## Đầu ra
| Đích | File | Ghi chú |
|---|---|---|
| css | `tokens.css` | `:root` + `[data-theme=dark|high-contrast]` + `prefers-color-scheme` + reduced-motion đặt duration 0 |
| tailwind | `tailwind.tokens.cjs` (v3) + `tailwind.theme.css` (v4 `@theme`) | màu trỏ về CSS var để đổi theme |
| swiftui | `UIDTokens.swift` | màu động light/dark qua UIColor trait; space/radius CGFloat; Animation timingCurve |
| compose | `UidTokens.kt` | `lightColorScheme/darkColorScheme` + `UidColor.Light/Dark` (mọi role) + dp |
| flutter | `uid_tokens.dart` | `ColorScheme` + hằng số |
| figma | `figma.tokens.json` | định dạng Tokens Studio (light/dark set) |
| json | `tokens.resolved.json` | đã resolve alias |

Giá trị dạng `clamp()` (vd `space.section`) chỉ có ở CSS; native bỏ qua.
`tokens/exports/default/` được commit để người không chạy Python vẫn dùng được; preset khác export vào `dist/`.
