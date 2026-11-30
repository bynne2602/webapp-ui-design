---
trigger: model_decision
description: Bộ quy chuẩn thiết kế UI và thiết kế đồ họa có nguồn chính thống (Gestalt, phân cấp, typography, màu, lưới, luật UX, WCAG 2.2, Material 3, Apple HIG, Fluent, GOV.UK) kèm ví dụ đúng/sai, công thức 32 ngành, kho màu, sáng/tối, responsive, hành vi người dùng và thư viện component đo từ site thật. Dùng khi tạo, sửa, review hoặc port giao diện web, mobile, tablet, desktop (landing page, dashboard, form, app flow, design system).
---
<!-- GENERATED bởi tools/sync_skill.py từ skill/ — đừng sửa tay, sửa skill/ hoặc adapters/templates/ rồi chạy `uid sync-skill` -->
# webapp-ui-design (Windsurf rule)

### Bộ quy chuẩn

Đọc `skill/rules/` theo chủ đề (mục lục: `skill/rules/README.md`): nguyên tắc đồ họa, typography, màu, lưới, luật UX, component, chuyển động, accessibility, nội dung, chống "chất AI", checklist review, design system, 32 ngành, kho màu, sáng/tối, responsive, hành vi người dùng, thư viện component đo từ site thật. Mỗi luật có mã, ví dụ đúng/sai và nguồn.

### Tra cứu thêm (tuỳ chọn)

Engine `uid` (Python ≥ 3.10, `pip install -e .` hoặc wrapper `skill/scripts/uid`) giúp tìm entity trong catalog và xuất token:

```bash
skill/scripts/uid search "<nhu cầu>" --platform <web|ios|android|windows|macos> --form-factor <phone|tablet|desktop> --limit 5
skill/scripts/uid show <id> --platform <p> --form-factor <ff> --industry <i>
skill/scripts/uid related <id>            # entity liên quan + anti-pattern
skill/scripts/uid tokens export --to css|tailwind|swiftui|compose|flutter --preset <p>
skill/scripts/uid check ux <file.html> ; skill/scripts/uid check contrast
```

### Luật bắt buộc

1. **Quy ước nền tảng thắng phong cách.** iOS dùng tab bar, không hamburger cho mục chính; Android giữ Back hệ thống; desktop có menu và phím tắt (`skill/rules/12-design-systems.md`).
2. **Phân cấp rõ, một điểm nhấn.** Mỗi vùng nhìn chỉ một nút đặc; nhóm bằng khoảng cách; bám ít đường căn (`skill/rules/01-visual-principles.md` VIS-01, VIS-04, VIS-05, VIS-06).
3. **Chỉ dùng token và thang.** Màu theo vai trò, chữ theo thang modular, khoảng cách bội số 4/8, bo góc và bóng theo cấp (`skill/rules/02`, `skill/rules/03` COL-03, `skill/rules/04`).
4. **Contrast và accessibility là sàn.** WCAG 2.2 AA: chữ 4.5:1, chữ lớn và thành phần UI 3:1, focus thấy rõ, vùng chạm ≥ 24px (44pt iOS, 48dp Android), label cho mọi input, không chỉ dựa vào màu; kiểm ở mọi theme sáng/tối (`skill/rules/08-accessibility.md`, `skill/rules/15-theming-dark-light.md`).
5. **Không gradient, neon, glow theo mặc định.** Chỉ 5 trường hợp gradient được phép; không chữ/nút gradient; không màu neon diện rộng; kính mờ chỉ cho lớp nổi tạm thời (`skill/rules/03-color.md` COL-06, COL-07).
6. **Đủ trạng thái.** Thành phần: default, hover, focus-visible, pressed, disabled, loading. Dữ liệu: rỗng, đang tải, lỗi, offline, không quyền, thành công (`skill/rules/06` CMP-05).
7. **Responsive theo thiết bị**, không kéo giãn layout phone lên desktop; mỗi component đổi bố cục theo bảng RSP-05 (`skill/rules/04` GRD-02, `skill/rules/16-responsive.md`).
8. **Chuyển động có mục đích và có reduced motion** (`skill/rules/07-motion.md`).
9. **Tiếng Việt đúng.** Font đủ dấu, line-height cao hơn, chuỗi dài hơn, ₫ và ngày theo locale, một kiểu xưng hô (`skill/rules/02` TYP-05, TYP-06, `skill/rules/09-content.md`, `skill/references/vietnamese-ui.md`).
10. **Không "chất AI", không sao chép, không bịa.** Học cấu trúc, không lấy logo, ảnh, câu chữ của bên khác; không số liệu, testimonial, logo đối tác bịa; không emoji thay icon (`skill/rules/10-anti-ai.md`).

### Workflow

| Yêu cầu | Workflow |
|---|---|
| Chưa rõ nền tảng/ngành/đối tượng | `skill/workflows/discover-context.md` |
| Màn hình / component bất kỳ | `skill/workflows/generate-ui.md` |
| Landing page, trang marketing | `skill/workflows/generate-landing-page.md` |
| Dashboard, admin, bảng số liệu | `skill/workflows/generate-dashboard.md` |
| Nhiều màn hình, luồng người dùng | `skill/workflows/generate-app-flow.md` |
| Phân tích ảnh chụp / URL | `skill/workflows/analyze-interface.md` |
| “Làm giống ảnh này” | `skill/workflows/reference-to-code.md` |
| Chấm điểm, review UI | `skill/workflows/audit-ui.md` |
| Làm lại UI cũ | `skill/workflows/redesign-ui.md` |
| Design system, token, theme | `skill/workflows/build-design-system.md` |
| Chuyển web → iOS/Android/desktop | `skill/workflows/adapt-platform.md` |
| Responsive phone/tablet/desktop | `skill/workflows/responsive-adapt.md` |
| Đặc tả animation | `skill/workflows/motion-spec.md` |
| Sửa lỗi accessibility | `skill/workflows/accessibility-fix.md` |
| Bàn giao cho dev/designer | `skill/workflows/handoff.md` |

Thứ tự kết quả: **Brief → Tokens → Code → Checklist** (`skill/references/output-contract.md`).
