# 12 · Các design system chuẩn (DS)

Tóm tắt bằng lời của dự án những điểm cốt lõi cần nhớ khi thiết kế cho từng nền tảng. **Không chép nguyên văn**; mở link gốc khi cần chi tiết. Luật nền tảng thắng phong cách (`SKILL.md` luật 1).

## DS-01 · Material Design 3 (Android, web Google) — khi làm Android hoặc người dùng yêu cầu Material
- **Màu**: hệ vai trò (primary, secondary, tertiary, error, surface nhiều cấp `surface-container-lowest…highest`, `on-*`, outline). Bảng màu sinh từ một màu gốc bằng không gian HCT (dynamic color); có thể lấy từ hình nền người dùng trên Android 12+.
- **Chữ**: 5 nhóm × 3 cỡ — display, headline, title, body, label (large/medium/small). Body large 16sp.
- **Hình khối**: thang bo góc từ none → extra-large → full; thành phần lớn bo nhiều hơn.
- **Độ cao**: thể hiện chủ yếu bằng **tông surface** (càng cao càng đậm tông màu chính) thay vì bóng; 6 cấp 0–5.
- **Chuyển động**: token duration short/medium/long/extra-long, easing emphasized / standard (MOT-01, MOT-02).
- **Bố cục**: window size classes compact / medium / expanded (+ large, extra-large); canonical layouts list–detail, supporting pane, feed.
- **Điều hướng**: navigation bar (compact), navigation rail (medium+), navigation drawer; top app bar; FAB cho hành động chính của màn.
- **Vùng chạm** 48×48dp. Back hệ thống và cử chỉ predictive back.
**Link.** [m3.material.io](https://m3.material.io/) · [Color roles](https://m3.material.io/styles/color/roles) · [Type scale tokens](https://m3.material.io/styles/typography/type-scale-tokens) · [Elevation](https://m3.material.io/styles/elevation/overview) · [Easing & duration](https://m3.material.io/styles/motion/easing-and-duration/tokens-specs) · [Android — Window size classes](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes)

## DS-02 · Apple Human Interface Guidelines (iOS, iPadOS, macOS, watchOS, visionOS)
- **Nguyên tắc**: giao diện nhường chỗ cho nội dung, phân cấp rõ, nhất quán với hệ thống; dùng thành phần hệ thống trước khi tự dựng.
- **Chữ**: SF Pro / phông hệ thống với **Dynamic Type** (các kiểu Large Title, Title 1–3, Headline, Body 17pt, Callout, Subheadline, Footnote, Caption). Phải chịu được cỡ chữ trợ năng lớn.
- **Màu**: màu hệ thống động tự đổi theo light/dark và tương phản cao; màu nhấn (tint) một màu cho các phần tử tương tác; nền phân cấp (system background / secondary / tertiary).
- **Vật liệu**: lớp mờ trong suốt (materials) cho thanh điều hướng, sheet, sidebar — tôn trọng "Giảm độ trong suốt".
- **Điều hướng iOS**: tab bar dưới (3–5 mục) cho phần chính, navigation stack có nút Back trên trái, sheet cho tác vụ phụ, không hamburger cho mục chính.
- **iPad/macOS**: sidebar + split view; macOS có menu bar, phím tắt chuẩn (⌘N, ⌘S, ⌘W, ⌘,), cửa sổ thay đổi kích thước.
- **Vùng chạm** 44×44pt. Biểu tượng: SF Symbols, đồng bộ với chữ.
- **Chuyển động**: có mục đích, ngắn, tôn trọng "Giảm chuyển động".
**Link.** [HIG](https://developer.apple.com/design/human-interface-guidelines) · [Typography](https://developer.apple.com/design/human-interface-guidelines/typography) · [Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode) · [Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars) · [Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets) · [Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars) · [Motion](https://developer.apple.com/design/human-interface-guidelines/motion) · [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)

## DS-03 · Fluent 2 (Windows, Microsoft 365, web Microsoft)
- **Màu**: hệ trung tính nhiều bậc + màu thương hiệu 16 tông; token theo vai trò (neutral foreground/background/stroke, brand, status).
- **Chữ**: Segoe UI Variable trên Windows; thang chữ caption → display với tên rõ ràng (Caption, Body, Subtitle, Title, Large title, Display).
- **Độ cao**: bóng hai lớp (key + ambient) theo cấp 2/4/8/16/28/64; dark mode bóng đậm hơn.
- **Hình khối**: bo nhỏ (2–8px) — tính cách gọn, chuyên nghiệp.
- **Vật liệu Windows**: Mica (nền cửa sổ), Acrylic (lớp nổi tạm thời) — giống quy tắc kính ở COL-07.
- **Desktop**: menu, menu ngữ cảnh, phím tắt, access key, list–details, chế độ tương phản cao.
- **Khoảng cách**: bội số 4 epx.
**Link.** [fluent2.microsoft.design](https://fluent2.microsoft.design/) · [Color](https://fluent2.microsoft.design/color) · [Typography](https://fluent2.microsoft.design/typography) · [Elevation](https://fluent2.microsoft.design/elevation) · [Design tokens](https://fluent2.microsoft.design/design-tokens) · [Windows — Spacing](https://learn.microsoft.com/en-us/windows/apps/design/style/spacing) · [Windows — Menus & context menus](https://learn.microsoft.com/en-us/windows/apps/design/controls/menus-and-context-menus) · [Windows — List/details](https://learn.microsoft.com/en-us/windows/apps/design/controls/list-details)

## DS-04 · GOV.UK Design System (dịch vụ công, form phức tạp)
Chuẩn mực cho **dịch vụ công và form**, được kiểm nghiệm với người dùng thật quy mô lớn. Áp dụng tinh thần cho cổng dịch vụ công, ngân hàng, bảo hiểm Việt Nam.
- **Một việc mỗi trang** (one thing per page) cho quy trình dài; trang "Kiểm tra câu trả lời" trước khi gửi.
- Label rõ, hint dưới label, lỗi dưới ô + **tóm tắt lỗi** đầu trang có link.
- Nút chính màu xanh lá, nhãn động từ; nút "Bắt đầu" có mũi tên.
- Chữ to (body 19px desktop), contrast cao, focus vàng đậm rất rõ.
- Không dựa vào JavaScript cho chức năng cốt lõi; hoạt động cả khi JS lỗi.
- Ngôn ngữ đơn giản, không thuật ngữ hành chính khi có từ thường.
**Link.** [design-system.service.gov.uk](https://design-system.service.gov.uk/) · [Validation](https://design-system.service.gov.uk/patterns/validation/) · [Error message](https://design-system.service.gov.uk/components/error-message/) · [Text input](https://design-system.service.gov.uk/components/text-input/) · [Writing for user interfaces](https://www.gov.uk/service-manual/design/writing-for-user-interfaces)

## DS-05 · Khác để tham khảo cấu trúc
| Hệ | Mạnh ở | Link |
|---|---|---|
| IBM Carbon | dashboard, bảng dữ liệu doanh nghiệp, lưới 2x | [carbondesignsystem.com](https://carbondesignsystem.com/) |
| Atlassian | công cụ cộng tác, mật độ, viết UI | [atlassian.design](https://atlassian.design/) |
| Shopify Polaris | admin thương mại điện tử, nội dung | [polaris.shopify.com](https://polaris.shopify.com/) |
| WAI-ARIA APG | hành vi bàn phím/ARIA cho mọi widget | [w3.org/WAI/ARIA/apg](https://www.w3.org/WAI/ARIA/apg/) |

## DS-06 · Bảng quy đổi nhanh giữa nền tảng
| Khái niệm | Web | iOS | Android (M3) | Windows (Fluent) |
|---|---|---|---|---|
| Vùng chạm tối thiểu | 24 CSS px (AA), 44 khuyến nghị touch | 44×44 pt | 48×48 dp | 40×40 epx (chuột), 44 touch |
| Body text | 16px | 17pt | 16sp (body large) | 14px (Body 1) |
| Điều hướng chính phone | bottom nav / top nav | tab bar | navigation bar | — |
| Quay lại | nút Back trình duyệt | nút Back trên trái + vuốt cạnh | Back hệ thống / cử chỉ | nút Back trên tiêu đề cửa sổ |
| Hành động chính | nút đặc | nút trên nav bar / nút đặc | FAB hoặc nút filled | nút accent |
| Lớp tạm | dialog, popover | sheet, popover (iPad) | dialog, bottom sheet | dialog, flyout |
| Mờ trong suốt | `backdrop-filter` (có fallback) | materials | — (dùng tông surface) | Mica, Acrylic |
