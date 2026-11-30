# Workflow: generate-ui — một màn hình / component, tham số theo nền tảng

**Input:** brief hoặc yêu cầu · **Engine:** `search`, `show`, `refs` · **Output:** Brief → Tokens → Code (đủ states) → Checklist

Một workflow cho web, mobile, tablet, desktop; khác nhau nằm ở tham số `--platform` / `--form-factor` và override của entity.

## Bước

1. Có 5 facet chưa? Chưa → `discover-context.md`.
2. **Tìm entity** (3–8 cái, không hơn):
   ```bash
   uid search "<màn hình/thành phần>" --platform P --form-factor F --industry I --limit 6
   uid show <id1> <id2> --platform P --form-factor F --industry I
   ```
   Lấy 1 layout (`lay.*`) nếu là cả màn, các `cmp.*`, `ptn.*` cho hành vi, 1 `sty.*`.
3. **Xem reference** (tùy chọn): `uid refs <id> --platform P` — học bố cục, **không chép** thương hiệu.
4. **Token**: dự án có token → dùng; chưa có → chọn preset theo `references/design-directions.md` (`uid tokens export --to <fw> --preset <p>`).
5. **Viết code**:
   - Framework theo repo (`uid analyze repo`). `show --full` cho code mẫu `implementations`.
   - Web chưa có thư viện component → dùng `kit/` (kit.css, kit.js, icons.svg) thay vì viết lại nút/menu/dialog.
   - Theo `native_equivalent` khi là app native (SwiftUI `TabView`, Compose `NavigationBar`…).
   - Mọi state trong `states` của từng component + empty/error/loading của dữ liệu.
   - Áp `notes` đã resolve (override nền tảng/thiết bị/ngành).
6. **Kiểm**: web → `uid critique <file>` rồi tự nhìn ảnh theo `references/visual-rubric.md` (≤ 3 vòng); thêm `uid check contrast`, `uid check motion`. Native → `check contrast/motion` + tự kiểm ảnh preview.
7. **Checklist** theo `references/output-contract.md`.

## Tham số theo nền tảng (tóm tắt)

| | web desktop | web phone | iOS | Android | desktop app |
|---|---|---|---|---|---|
| Điều hướng | top nav / `cmp.sidebar` | header + menu, CTA hiện | `cmp.tab-bar` + stack | `cmp.tab-bar` (NavigationBar) / rail | `cmp.sidebar` + `cmp.menu-bar` |
| Vùng chạm | ≥ 24px | ≥ 44px | 44pt | 48dp | ≥ 24px |
| Overlay | `cmp.dialog`, `cmp.popover` | `cmp.sheet` | sheet/alert | ModalBottomSheet | dialog/flyout |
| Hover | có | không | không | không | có |

## Lỗi hay gặp
`anti.multiple-primary-cta`, `anti.placeholder-as-label`, `anti.hover-only-disclosure`, `anti.stretched-phone-layout`.
