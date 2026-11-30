# Workflow: build-design-system — token 3 tầng, theme, component nền

**Input:** màu brand, style, nền tảng đích · **Engine:** `uid tokens generate|export|get`, `check contrast` · **Output:** preset DTCG + file export + bảng role + component nền

**Luật theme:** `rules/15-theming-dark-light.md` (THM-01…13): bộ token tối thiểu mỗi theme, ma trận contrast, đổi theme không nháy. Kiểm: `python tools/audit_themes.py`.

## Bước

1. **3 tầng token** (`references/color-roles.md`):
   - primitive: `color.blue.600`, `space.4`, `radius.md` — giá trị thô.
   - semantic: `color.action.primary`, `color.text.muted`, `color.surface.raised` — ý nghĩa, đổi theo theme.
   - component: `button.primary.bg`, `input.border.focus` — chỉ khi component cần lệch semantic.
   Component **chỉ** tham chiếu semantic/component, không chạm primitive.
2. **Sinh preset từ brand:**
   ```bash
   $S tokens generate --brand-color "#0f766e" --name clinic --preset minimal
   $S check contrast --preset clinic       # light, dark, high-contrast
   ```
   Lỗi contrast → đổi bậc màu, không hạ chuẩn.
3. **Theme:** light + dark bắt buộc (`fnd.dark-mode`: dark không phải đảo màu, surface nâng bằng sáng hơn, không bằng bóng). High-contrast cho app công/sức khỏe.
4. **Type scale** (`fnd.type-scale`, `references/typography-scales.md`): ≤ 7 cỡ, line-height tiếng Việt ≥ 1.5 cho body (`fnd.vietnamese-typography`).
5. **Spacing/radius/elevation:** `fnd.spacing-scale` (bội 4), `fnd.radius` (1 họ, ≤ 4 cấp), `fnd.elevation`.
6. **Motion token:** `mot.duration-scale`, `mot.easing-standard`; reduced-motion đặt duration = 0 (export CSS đã làm sẵn).
7. **Export theo nền tảng:**
   ```bash
   $S tokens export --preset clinic --to css,tailwind,swiftui,compose,flutter,figma --out ./design-tokens
   ```
8. **Component nền tối thiểu:** `cmp.button`, `cmp.icon-button`, `cmp.text-field`, `cmp.select`, `cmp.checkbox`, `cmp.switch`, `cmp.card`, `cmp.dialog`, `cmp.toast`, `cmp.tabs`, `cmp.badge`, `cmp.avatar`, `cmp.skeleton`. Mỗi cái đủ states trong `uid show <id>`.
9. **Tài liệu:** bảng role → giá trị light/dark, quy tắc dùng, ví dụ đúng/sai.

## Tránh
Đặt tên token theo màu (`blue-button`); > 1 họ radius; shadow thay cho border trong dark mode; `anti.low-contrast-text` ở `color.text.muted`.
