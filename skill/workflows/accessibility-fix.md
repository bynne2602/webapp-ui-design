# Workflow: accessibility-fix — sửa lỗi a11y có kiểm chứng

**Input:** code/URL + (tuỳ chọn) báo cáo lỗi · **Engine:** `check ux|a11y|contrast|target-size` · **Output:** diff sửa + kết quả kiểm lại

## Bước

1. **Quét:**
   ```bash
   $S check ux src/page.html
   $S check a11y http://localhost:3000        # Playwright
   $S check target-size http://localhost:3000
   $S check contrast --preset <preset>
   ```
2. **Ưu tiên** theo WCAG 2.2 AA (`a11y.wcag-22-aa`): chặn bàn phím/đọc màn hình → contrast → target → còn lại.
3. **Sửa theo ID** — mỗi lỗi có `fix` trong `uid show anti.<id>`:

| Lỗi | Sửa |
|---|---|
| `anti.div-as-button` | `<button>`; nếu bất khả kháng: `role="button" tabindex="0"` + Enter/Space |
| `anti.unlabeled-icon-button` | `aria-label` hoặc chữ ẩn `.sr-only` |
| `anti.placeholder-as-label` | `<label for>` hiển thị; placeholder chỉ là ví dụ |
| `anti.removed-focus-outline` | `:focus-visible` dùng token `focus.ring` (`a11y.focus-visible`) |
| `anti.missing-alt-text` | alt mô tả; ảnh trang trí `alt=""` |
| `anti.color-only-status` | thêm icon/chữ (`a11y.color-independence`) |
| `anti.disabled-zoom` | bỏ `maximum-scale`, `user-scalable=no` |
| `anti.tiny-touch-target` | min 24px (web), 44 iOS, 48 Android (`a11y.target-size`) |
| `anti.toast-for-errors` | lỗi form hiển thị cạnh field, `aria-describedby` (`ptn.form-validation`) |
| `anti.low-contrast-text` | đổi bậc token, không thêm bóng chữ |

4. **Focus & thứ tự** (`int.focus-management`): dialog bẫy focus và trả lại khi đóng; route đổi → focus heading; skip link.
5. **Screen reader** (`a11y.screen-readers`): landmark (`header/nav/main`), heading tuần tự, live region cho toast/kết quả lọc.
6. **Text scaling** (`a11y.text-scaling`): 200% không mất nội dung; đơn vị `rem`.
7. **Kiểm lại** đúng lệnh ở bước 1; báo cáo trước/sau. Ghi rõ phần chưa kiểm được bằng máy (ví dụ: trải nghiệm VoiceOver thật).
