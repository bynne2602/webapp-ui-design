---
name: webapp-ui-design
description: Bộ quy chuẩn thiết kế UI và thiết kế đồ họa có nguồn chính thống (Gestalt, phân cấp, typography, màu, lưới, luật UX, WCAG 2.2, Material 3, Apple HIG, Fluent, GOV.UK) kèm ví dụ đúng/sai, công thức 32 ngành, kho màu, sáng/tối, responsive, hành vi người dùng và thư viện component đo từ site thật. Dùng khi tạo, sửa, review hoặc port giao diện web, mobile, tablet, desktop (landing page, dashboard, form, app flow, design system).
---

# webapp-ui-design

Skill này là **bộ quy chuẩn thiết kế** để agent làm giao diện đúng nguyên tắc, không phải một ứng dụng. Mọi thứ cần dùng nằm trong file Markdown; không bắt buộc chạy lệnh nào. Mỗi luật có mã (`VIS-04`, `COL-06`…), lý do, ví dụ đúng/sai và link nguồn để kiểm chứng.

## 1. Đọc gì, khi nào

| Bước | Đọc | Để |
|---|---|---|
| Hiểu bối cảnh | `rules/13-industries.md` (ngành) · `rules/12-design-systems.md` (nền tảng) | biết người dùng cần gì, khung trang, quy ước nền tảng |
| Chọn hướng | `references/design-directions.md` · `rules/14-color-library.md` | chọn 1 hướng thiết kế + 1 bảng màu có lý do |
| Hiểu người dùng | `rules/17-user-behavior.md` | cách người dùng quét, chú ý, quyết định, cầm máy, tin tưởng |
| Bố cục | `rules/01-visual-principles.md` · `rules/04-grid-spacing-elevation.md` · `rules/16-responsive.md` | nhóm, phân cấp, căn lề, lưới, khoảng cách, đổi bố cục phone/tablet/desktop |
| Chữ và màu | `rules/02-typography.md` · `rules/03-color.md` · `rules/15-theming-dark-light.md` | thang chữ, tiếng Việt, contrast, sáng/tối/tương phản cao, gradient/neon |
| Thành phần | `rules/06-components-patterns.md` · `rules/05-ux-laws.md` · `rules/18-component-library.md` | form, điều hướng, bảng, dashboard, trạng thái, overlay, nút; biến thể đo từ site thật |
| Chuyển động | `rules/07-motion.md` | thời lượng, easing, reduced motion |
| Chữ trên UI | `rules/09-content.md` · `references/vietnamese-content.md` | xưng hô, nút, lỗi, ảnh, icon |
| Trước khi giao | `rules/11-review-checklist.md` · `rules/10-anti-ai.md` · `rules/08-accessibility.md` | chấm điểm, bắt lỗi "chất AI", WCAG 2.2 AA |

Ảnh minh hoạ đúng/sai: `rules/examples/*.webp`. Danh mục đầy đủ: `rules/README.md`.

## 2. Chốt bối cảnh trước khi làm

Ghi vào Brief 5 thông tin: **bề mặt** (website, web app, app native, desktop), **nền tảng** (web, iOS, Android, Windows, macOS), **thiết bị** (phone, tablet, desktop), **ngành**, **hướng thiết kế**. Thiếu thì giả định hợp lý và ghi rõ là giả định. Chi tiết: `workflows/discover-context.md`.

## 3. Chọn workflow

| Yêu cầu | Workflow |
|---|---|
| Chưa rõ nền tảng/ngành/đối tượng | `workflows/discover-context.md` |
| Màn hình / component bất kỳ | `workflows/generate-ui.md` |
| Landing page, trang marketing | `workflows/generate-landing-page.md` |
| Dashboard, admin, bảng số liệu | `workflows/generate-dashboard.md` |
| Nhiều màn hình, luồng người dùng | `workflows/generate-app-flow.md` |
| Phân tích ảnh chụp / URL | `workflows/analyze-interface.md` |
| “Làm giống ảnh này” | `workflows/reference-to-code.md` |
| Chấm điểm, review UI | `workflows/audit-ui.md` |
| Làm lại UI cũ | `workflows/redesign-ui.md` |
| Design system, token, theme | `workflows/build-design-system.md` |
| Chuyển web → iOS/Android/desktop | `workflows/adapt-platform.md` |
| Responsive phone/tablet/desktop | `workflows/responsive-adapt.md` |
| Đặc tả animation | `workflows/motion-spec.md` |
| Sửa lỗi accessibility | `workflows/accessibility-fix.md` |
| Bàn giao cho dev/designer | `workflows/handoff.md` |

## 4. Luật bắt buộc

1. **Quy ước nền tảng thắng phong cách.** iOS dùng tab bar, không hamburger cho mục chính; Android giữ Back hệ thống; desktop có menu và phím tắt (`rules/12-design-systems.md`).
2. **Phân cấp rõ, một điểm nhấn.** Mỗi vùng nhìn chỉ một nút đặc; nhóm bằng khoảng cách; bám ít đường căn (`rules/01-visual-principles.md` VIS-01, VIS-04, VIS-05, VIS-06).
3. **Chỉ dùng token và thang.** Màu theo vai trò, chữ theo thang modular, khoảng cách bội số 4/8, bo góc và bóng theo cấp (`rules/02`, `rules/03` COL-03, `rules/04`).
4. **Contrast và accessibility là sàn.** WCAG 2.2 AA: chữ 4.5:1, chữ lớn và thành phần UI 3:1, focus thấy rõ, vùng chạm ≥ 24px (44pt iOS, 48dp Android), label cho mọi input, không chỉ dựa vào màu; kiểm ở mọi theme sáng/tối (`rules/08-accessibility.md`, `rules/15-theming-dark-light.md`).
5. **Không gradient, neon, glow theo mặc định.** Chỉ 5 trường hợp gradient được phép; không chữ/nút gradient; không màu neon diện rộng; kính mờ chỉ cho lớp nổi tạm thời (`rules/03-color.md` COL-06, COL-07).
6. **Đủ trạng thái.** Thành phần: default, hover, focus-visible, pressed, disabled, loading. Dữ liệu: rỗng, đang tải, lỗi, offline, không quyền, thành công (`rules/06` CMP-05).
7. **Responsive theo thiết bị**, không kéo giãn layout phone lên desktop; mỗi component đổi bố cục theo bảng RSP-05 (`rules/04` GRD-02, `rules/16-responsive.md`).
8. **Chuyển động có mục đích và có reduced motion** (`rules/07-motion.md`).
9. **Tiếng Việt đúng.** Font đủ dấu, line-height cao hơn, chuỗi dài hơn, ₫ và ngày theo locale, một kiểu xưng hô (`rules/02` TYP-05, TYP-06, `rules/09-content.md`, `references/vietnamese-ui.md`).
10. **Không "chất AI", không sao chép, không bịa.** Học cấu trúc, không lấy logo, ảnh, câu chữ của bên khác; không số liệu, testimonial, logo đối tác bịa; không emoji thay icon (`rules/10-anti-ai.md`).

## 5. Output

Mọi kết quả theo thứ tự (`references/output-contract.md`):

1. **Brief**: 5 thông tin bối cảnh, giả định, hướng thiết kế + lý do, mã luật và công thức ngành đã dùng.
2. **Tokens**: bảng màu theo vai trò (từ `rules/14-color-library.md` hoặc sinh từ màu brand theo COL-08), thang chữ, spacing, radius, elevation.
3. **Code**: đúng framework của dự án, dùng token, đủ trạng thái.
4. **Checklist**: chấm theo `rules/11-review-checklist.md`; mỗi lỗi ghi mã luật và cách sửa. Chỉ giao khi ≥ 85 điểm và không lỗi [CHẶN].

## 6. Tài nguyên kèm theo (tuỳ chọn)

- `kit/`: bộ CSS/JS và icon tự vẽ (`kit/icons.svg`) dùng được ngay cho web.
- `references/`: bảng tra nhanh (vai trò màu, thang chữ, lưới, chuyển động, nền tảng, nội dung mẫu tiếng Việt, rubric chấm bằng mắt).
- `catalog/` của repo (nếu có): 239 mục tra cứu theo ID (`cmp.*`, `ptn.*`, `anti.*`…).
- Engine `uid` (chỉ có trong repo đầy đủ, cần Python): tìm entity, xuất token sang CSS/Tailwind/SwiftUI/Compose/Flutter, render và chấm trang HTML. Không có engine thì làm hoàn toàn theo các file Markdown ở trên.

```bash
S=.agents/skills/webapp-ui-design/scripts/uid
$S search "bottom navigation" --platform ios --form-factor phone --limit 5
$S tokens export --to css --preset minimal
$S critique page.html        # render phone/desktop × light/dark và chấm điểm
```
