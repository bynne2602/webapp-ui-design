# 08 · Accessibility (A11Y)

Sàn bắt buộc: **WCAG 2.2 mức AA** (gồm mọi tiêu chí mức A và AA). Bảng dưới liệt kê đủ 55 tiêu chí, diễn giải bằng lời ngắn + việc cần làm trong thiết kế. Link "Understanding" của W3C có giải thích đầy đủ: `https://www.w3.org/WAI/WCAG22/Understanding/<tên>.html`.

## A11Y-01 · Checklist WCAG 2.2 AA đầy đủ — PHẢI

### 1. Nhận biết được
| SC | Mức | Tên | Việc cần làm |
|---|---|---|---|
| 1.1.1 | A | Non-text Content | ảnh mang tin có `alt` mô tả mục đích; ảnh trang trí `alt=""`; icon nút có tên |
| 1.2.1 | A | Audio-only / Video-only | có bản chữ hoặc mô tả thay thế |
| 1.2.2 | A | Captions (Prerecorded) | video có tiếng có phụ đề |
| 1.2.3 | A | Audio Description or Media Alternative | video có mô tả âm thanh hoặc bản chữ |
| 1.2.4 | AA | Captions (Live) | phát trực tiếp có phụ đề |
| 1.2.5 | AA | Audio Description (Prerecorded) | video có mô tả âm thanh |
| 1.3.1 | A | Info and Relationships | cấu trúc thật bằng heading, list, table, label, fieldset — không chỉ bằng hình thức |
| 1.3.2 | A | Meaningful Sequence | thứ tự DOM = thứ tự đọc hợp lý |
| 1.3.3 | A | Sensory Characteristics | không hướng dẫn chỉ bằng "nút tròn bên phải", "ô màu xanh" |
| 1.3.4 | AA | Orientation | không khoá dọc/ngang trừ khi bắt buộc |
| 1.3.5 | AA | Identify Input Purpose | `autocomplete` đúng cho trường thông tin cá nhân |
| 1.4.1 | A | Use of Color | không chỉ dùng màu (COL-09) |
| 1.4.2 | A | Audio Control | âm thanh tự phát > 3s có nút dừng/tắt tiếng |
| 1.4.3 | AA | Contrast (Minimum) | chữ 4.5:1, chữ lớn 3:1 (COL-04) |
| 1.4.4 | AA | Resize Text | phóng to 200% không mất nội dung/chức năng |
| 1.4.5 | AA | Images of Text | không dùng ảnh chụp chữ thay chữ thật (trừ logo) |
| 1.4.10 | AA | Reflow | ở 320 CSS px rộng không cuộn ngang (trừ bảng, bản đồ) |
| 1.4.11 | AA | Non-text Contrast | viền input, icon, focus, biểu đồ ≥ 3:1 |
| 1.4.12 | AA | Text Spacing | tăng line-height 1.5, khoảng đoạn 2×, letter 0.12em, word 0.16em không vỡ |
| 1.4.13 | AA | Content on Hover or Focus | tooltip/popover đóng được bằng Esc, rê chuột vào được, không tự biến mất |

### 2. Thao tác được
| SC | Mức | Tên | Việc cần làm |
|---|---|---|---|
| 2.1.1 | A | Keyboard | mọi chức năng dùng được bằng bàn phím |
| 2.1.2 | A | No Keyboard Trap | không kẹt focus (trừ trong modal có lối ra) |
| 2.1.4 | A | Character Key Shortcuts | phím tắt một ký tự tắt/đổi được hoặc chỉ khi focus |
| 2.2.1 | A | Timing Adjustable | giới hạn thời gian có thể tắt/gia hạn (phiên đăng nhập: báo trước, cho gia hạn) |
| 2.2.2 | A | Pause, Stop, Hide | nội dung chuyển động/tự cập nhật > 5s có nút dừng |
| 2.3.1 | A | Three Flashes | không nháy > 3 lần/giây |
| 2.4.1 | A | Bypass Blocks | link "Bỏ qua tới nội dung chính", landmark |
| 2.4.2 | A | Page Titled | `<title>` mô tả trang: "Giỏ hàng · Tên cửa hàng" |
| 2.4.3 | A | Focus Order | thứ tự Tab hợp lý |
| 2.4.4 | A | Link Purpose (In Context) | link nói rõ đích; không "Xem thêm" ×10 mà không ngữ cảnh |
| 2.4.5 | AA | Multiple Ways | ≥ 2 cách tìm trang (menu + tìm kiếm/sitemap) |
| 2.4.6 | AA | Headings and Labels | heading và label mô tả đúng |
| 2.4.7 | AA | Focus Visible | focus luôn thấy rõ |
| 2.4.11 | AA | Focus Not Obscured (Minimum) | phần tử đang focus không bị header dính, cookie banner, chat bubble che hoàn toàn |
| 2.5.1 | A | Pointer Gestures | thao tác nhiều ngón/vẽ đường có cách thay bằng một chạm |
| 2.5.2 | A | Pointer Cancellation | kích hoạt khi nhả (up), cho phép trượt ra để huỷ |
| 2.5.3 | A | Label in Name | tên trợ năng chứa chữ hiển thị trên nút |
| 2.5.4 | A | Motion Actuation | lắc/nghiêng có cách thay và tắt được |
| 2.5.7 | AA | Dragging Movements | kéo thả có cách thay bằng chạm/nút (nút ↑↓, menu "Di chuyển tới") |
| 2.5.8 | AA | Target Size (Minimum) | đích chạm ≥ 24×24 CSS px hoặc đủ khoảng cách |

### 3. Hiểu được
| SC | Mức | Tên | Việc cần làm |
|---|---|---|---|
| 3.1.1 | A | Language of Page | `<html lang="vi">` |
| 3.1.2 | AA | Language of Parts | đoạn tiếng Anh có `lang="en"` |
| 3.2.1 | A | On Focus | focus không tự gây chuyển trang/mở popup |
| 3.2.2 | A | On Input | đổi giá trị không tự gửi form/đổi trang mà không báo trước |
| 3.2.3 | AA | Consistent Navigation | điều hướng lặp lại cùng thứ tự giữa các trang |
| 3.2.4 | AA | Consistent Identification | cùng chức năng cùng tên/icon |
| 3.2.6 | A | Consistent Help | liên hệ/trợ giúp ở cùng vị trí trên các trang |
| 3.3.1 | A | Error Identification | lỗi được chỉ ra bằng chữ |
| 3.3.2 | A | Labels or Instructions | có label/hướng dẫn cho input |
| 3.3.3 | AA | Error Suggestion | gợi ý cách sửa |
| 3.3.4 | AA | Error Prevention (Legal, Financial, Data) | giao dịch quan trọng: xem lại, xác nhận hoặc hoàn tác được |
| 3.3.7 | A | Redundant Entry | không bắt nhập lại thông tin đã nhập trong cùng quy trình |
| 3.3.8 | AA | Accessible Authentication (Minimum) | đăng nhập không bắt giải đố nhận thức; cho dán mật khẩu, dùng trình quản lý mật khẩu, passkey, magic link |

### 4. Bền vững
| SC | Mức | Tên | Việc cần làm |
|---|---|---|---|
| 4.1.2 | A | Name, Role, Value | component tuỳ biến có role/tên/trạng thái đúng (ưu tiên phần tử HTML gốc) |
| 4.1.3 | AA | Status Messages | thông báo trạng thái ("Đã thêm vào giỏ", "12 kết quả") được đọc qua `role=status`/`aria-live` mà không chuyển focus |

**Nguồn.** [W3C — WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [W3C — What's New in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/) · [WebAIM — WCAG 2.2 checklist](https://webaim.org/standards/wcag/wcag22)

## A11Y-02 · Bàn phím và focus — PHẢI
- Dùng phần tử gốc (`button`, `a href`, `input`, `select`, `details`) trước khi tự dựng; `div onclick` là lỗi.
- Thứ tự Tab theo thứ tự đọc; không dùng `tabindex` dương.
- **Vòng focus**: `:focus-visible`, nét 2px liền, offset 2px, màu `focus.ring` ≥ 3:1 với cả nền và phần tử; không `outline: none` mà không thay thế.
- Phím chuẩn: Enter/Space kích hoạt nút; Esc đóng lớp nổi; mũi tên di chuyển trong nhóm (tab, menu, radio, listbox — mẫu "roving tabindex"); Home/End tới đầu/cuối.
- Modal: focus vào phần tử đầu (hoặc tiêu đề) khi mở, bẫy focus, trả focus khi đóng.
- Link "Bỏ qua tới nội dung chính" là phần tử Tab đầu tiên.
- Header dính không che phần tử đang focus (`scroll-padding-top`).
**Nguồn.** [WAI-ARIA APG — Developing a Keyboard Interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) · [WCAG 2.2 — 2.4.7 Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html) · [WCAG 2.2 — 2.4.11 Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)

## A11Y-03 · Screen reader — PHẢI
- Landmark: `header`, `nav` (có `aria-label` nếu nhiều nav), `main` (một), `aside`, `footer`.
- Heading đủ cấp, không nhảy cấp vì kích thước: một `h1` mỗi trang.
- Tên trợ năng: nút icon có `aria-label`; ảnh có `alt`; input liên kết label bằng `for`/`id`.
- Trạng thái: `aria-expanded`, `aria-selected`, `aria-current="page"`, `aria-invalid`, `aria-busy`.
- Thông báo động: `role="status"` (lịch sự) cho xác nhận; `role="alert"` chỉ cho lỗi khẩn.
- "No ARIA is better than bad ARIA": chỉ thêm ARIA khi HTML gốc không đủ; dựng widget theo đúng mẫu APG.
- Kiểm thật bằng VoiceOver (iOS/macOS), TalkBack (Android), NVDA (Windows).
**Nguồn.** [W3C — ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) · [W3C WAI — Images tutorial](https://www.w3.org/WAI/tutorials/images/) · [WCAG 2.2 — 4.1.3 Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)

## A11Y-04 · Native — PHẢI
iOS: hỗ trợ Dynamic Type, VoiceOver label/trait, vùng chạm 44pt, "Giảm chuyển động", "Tăng tương phản". Android: `contentDescription`, vùng chạm 48dp, font scale đến 200%, TalkBack. Windows: Narrator, chế độ tương phản cao (forced colors), phím tắt + access key.
**Nguồn.** [Apple HIG — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) · [Android — Accessibility (Compose)](https://developer.android.com/develop/ui/compose/accessibility) · [Microsoft — Accessibility in Windows apps](https://learn.microsoft.com/en-us/windows/apps/design/accessibility/accessibility)
