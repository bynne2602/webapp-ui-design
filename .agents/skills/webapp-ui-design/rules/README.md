# Bộ quy chuẩn thiết kế (rules)

Đây là phần lõi của skill. Mỗi luật có **ID cố định**, **luật**, **vì sao**, ví dụ **Đúng / Sai**, cách **kiểm**, và **nguồn** chính thống. Agent đọc file theo chủ đề cần dùng, không cần chạy lệnh nào.

| File | Chủ đề | Mã luật |
|---|---|---|
| `01-visual-principles.md` | Nguyên tắc đồ họa: Gestalt, phân cấp, tương phản, căn lề, lặp lại, khoảng trắng, nhịp đọc, cân bằng, tỷ lệ | `VIS-*` |
| `02-typography.md` | Thang chữ, line-height, độ dài dòng, cặp font, tiếng Việt, chi tiết chữ, cắt chữ | `TYP-*` |
| `03-color.md` | 60-30-10, phối màu, vai trò màu, contrast WCAG/APCA, dark mode, gradient/neon, bảng màu từ brand, màu biểu đồ | `COL-*` |
| `04-grid-spacing-elevation.md` | Thang 4/8, lưới cột, baseline, bo góc, bóng, elevation | `GRD-*` |
| `05-ux-laws.md` | 10 heuristic Nielsen, Fitts, Hick, Jakob, Miller, Tesler, Doherty, tải nhận thức, affordance | `UX-*` |
| `06-components-patterns.md` | Form, điều hướng, bảng, dashboard, trạng thái màn hình, overlay, nút | `CMP-*` |
| `07-motion.md` | Thời lượng, easing, mục đích, reduced motion | `MOT-*` |
| `08-accessibility.md` | Checklist WCAG 2.2 AA, bàn phím, focus, screen reader | `A11Y-*` |
| `09-content.md` | Viết chữ trên UI tiếng Việt, ảnh, icon, minh họa | `CNT-*` |
| `10-anti-ai.md` | Dấu hiệu UI "chất AI" và cách sửa | `AI-*` |
| `11-review-checklist.md` | Checklist review cuối, chấm điểm theo nhóm luật | — |
| `12-design-systems.md` | Tóm tắt Material 3, Apple HIG, Fluent 2, GOV.UK (lời của mình + link) | `DS-*` |
| `13-industries.md` | Công thức layout + màu cho 30+ ngành, có site tham khảo | `IND-*` |
| `14-color-library.md` | Kho bảng màu theo vai trò, đã kiểm contrast | `PAL-*` |
| `15-theming-dark-light.md` | Sáng / tối / tương phản cao: token 2 chế độ, độ cao bằng tông nền, đổi theme không nháy, ảnh, biểu đồ, focus | `THM-*` |
| `16-responsive.md` | Phone / tablet / desktop: breakpoint, chữ co giãn, cách 14 loại component đổi bố cục, chạm và chuột, ma trận kiểm | `RSP-*` |
| `17-user-behavior.md` | Hành vi người dùng có nghiên cứu: quét, chú ý, mùi thông tin, quyết định, cầm máy, tin tưởng, form, chờ, lỗi, người dùng Việt | `BHV-*` |
| `18-component-library.md` | Thư viện component tách từ site thật: số mẫu, biến thể và tỷ lệ cho từng loại | `LIB-*` |
| `examples/` | Ảnh minh họa Đúng / Sai, tự dựng, không dùng ảnh của bên khác | — |

## Cách dùng
1. Xác định loại màn hình → đọc `13-industries.md` (ngành) và `12-design-systems.md` (nền tảng).
2. Dựng bố cục theo `01`, `04`, `16`; chữ theo `02`; màu theo `03` + `14` + `15`; hiểu người dùng theo `17`.
3. Thành phần theo `06` + biến thể thật ở `18`, chuyển động theo `07`, chữ trên UI theo `09`.
4. Trước khi giao: chạy hết `11-review-checklist.md`, đối chiếu `10-anti-ai.md`, `08-accessibility.md`.

## Mức độ
- **PHẢI**: vi phạm là lỗi, không giao.
- **NÊN**: mặc định làm; bỏ phải có lý do ghi trong Brief.
- **CÂN NHẮC**: kỹ thuật tuỳ ngữ cảnh.

## Nguồn và bản quyền
Nội dung là tóm tắt bằng lời của dự án, không chép nguyên văn. Mỗi luật dẫn link tới nguồn gốc để người đọc kiểm chứng. Con số cụ thể (4.5:1, 24px, 44pt, 48dp, 400ms…) lấy từ chính văn bản nguồn được dẫn. Chỗ nào là quy ước nghề chứ không phải chuẩn (ví dụ 60-30-10) thì ghi rõ là "quy ước".
