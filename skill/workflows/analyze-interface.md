# Workflow: analyze-interface — ảnh/URL → entity ID + đặc trưng style

**Input:** screenshot hoặc URL · **Engine:** `analyze screenshot`, `analyze url` · **Output:** danh sách entity ID + đặc trưng

## Bước

1. **Ảnh:** `uid analyze screenshot shot.png` → palette, theme sáng/tối, form factor, lề nội dung, số cột ước lượng, phash.
   **URL/HTML:** `uid analyze url https://…` (hoặc `analyze html file.html`) → fonts, màu, cỡ chữ, spacing, radius, landmark, entity đoán từ DOM.
   *Lưu ý:* phát hiện vùng component trên ảnh chưa có model (P3) — bạn tự nhìn ảnh và đặt tên.
2. **Map sang entity:** với mỗi vùng nhìn thấy, `uid search "<mô tả>" --platform …` lấy ID gần nhất. Ghi `entity`, vị trí (bbox ước lượng), state, độ tin cậy.
3. **Đặc trưng style:** so `visual_traits` của `sty.*` gần nhất (`uid show sty.glassmorphism`).
4. **Token ước lượng:** palette → vai trò (`references/color-roles.md`); cỡ chữ → `fnd.type-scale`; radius → `fnd.radius`.
5. **Ghi nhận lỗi** nhìn thấy → `anti.*` (đưa sang `audit-ui.md` nếu cần chấm điểm).
6. Có thể lưu thành annotation (`templates/reference.json`, `pipeline/annotate/guidelines.md`).

## Output mẫu
```
style: sty.dark-tech (+ sty.bento)   theme: dark   form factor: desktop
layout: lay.saas-dashboard
components: cmp.sidebar, cmp.stat-tile ×4, cmp.chart, cmp.data-table
anti: anti.color-only-status (delta chỉ có màu)
```
