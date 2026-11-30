# Workflow: audit-ui — chấm điểm UI theo 6 trục

**Input:** ảnh chụp, URL, file HTML hoặc repo · **Engine:** `uid check ux|contrast|a11y|responsive|motion|target-size`, `uid analyze` · **Output:** bảng điểm 6 trục + danh sách lỗi có ID + bản sửa ưu tiên

## Bước

1. **Chốt context** (`discover-context.md`): nền tảng, form factor, ngành. Audit iOS mà chấm theo luật web là sai.
2. **Chạy máy trước, người sau:**
   ```bash
   $S analyze html page.html          # cấu trúc, gợi ý entity
   $S check ux page.html              # luật tĩnh → anti.*
   $S check contrast --preset minimal # token
   $S check a11y http://localhost:3000   # cần Playwright, trả mã 2 nếu chưa cài
   $S check responsive http://localhost:3000 --viewports 390x844,768x1024,1280x800
   ```
   Kết quả máy chỉ là **bằng chứng**, không phải điểm cuối.
3. **Chấm 6 trục, mỗi trục 0–5**, ghi bằng chứng cụ thể (vị trí, ảnh, selector):

| # | Trục | Câu hỏi | Entity tra |
|---|---|---|---|
| 1 | Phân cấp thị giác | 3 giây đầu mắt rơi đâu? Có 1 CTA chính không? | `ux.visual-hierarchy`, `ux.gestalt`, `anti.multiple-primary-cta` |
| 2 | Quy ước nền tảng | Dùng đúng điều hướng, back, menu của nền tảng? | `plt.*` → `must_follow`, `anti.hamburger-on-desktop`, `anti.web-chrome-in-desktop-app` |
| 3 | Accessibility | Contrast, focus, label, target, không chỉ màu? | `a11y.wcag-22-aa`, `anti.low-contrast-text`, `anti.unlabeled-icon-button` |
| 4 | Độ phủ states | Có loading, empty, error, disabled có lý do, offline? | `ptn.loading-state`, `ptn.empty-state`, `ptn.error-state`, `anti.disabled-button-no-reason` |
| 5 | Responsive | 390 / 768 / 1280 có tràn ngang, bố cục kéo giãn? | `lay.tablet-split`, `anti.stretched-phone-layout` |
| 6 | Motion & hiệu năng | Có reduced-motion? CLS? animation > 500ms? | `mot.reduced-motion`, `anti.layout-shift-on-load`, `anti.scroll-jacking` |

4. **Mức nghiêm trọng:** `blocker` (chặn tác vụ / vi phạm WCAG A) · `major` (WCAG AA, sai quy ước nền tảng) · `minor` (thẩm mỹ, nhất quán).
5. **Mỗi lỗi một dòng:** `[major] anti.placeholder-as-label — form đăng ký, 3 ô — sửa: thêm <label> hiển thị (cmp.text-field)`.
6. **Top 3 sửa trước** theo (nghiêm trọng × số màn hình bị ảnh hưởng ÷ công sức).
7. Nếu được yêu cầu sửa luôn → `redesign-ui.md` hoặc `accessibility-fix.md`.

## Mẫu đầu ra

```
## Điểm: 19/30
| Trục | Điểm | Ghi chú |
| Phân cấp | 3 | 2 nút primary cạnh nhau ở hero |
...
## Lỗi (7) — 1 blocker, 4 major, 2 minor
## Sửa trước: 1) … 2) … 3) …
```

## Lưu ý
- Không chấm điểm thẩm mỹ theo gu cá nhân; dẫn về `sty.*` mà sản phẩm chọn.
- Dark pattern (`anti.confirmshaming`, `anti.hidden-costs`, `anti.forced-account-creation`) luôn ít nhất `major`.
- Link mở tab mới không báo trước → `anti.unannounced-new-tab` (minor).
