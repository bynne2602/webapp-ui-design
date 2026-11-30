# 09 · Nội dung: chữ trên UI, ảnh, icon, minh hoạ (CNT)

Nội dung mẫu theo ngành và microcopy có sẵn ở `references/vietnamese-content.md`. File này là **luật**.

---

## CNT-01 · Giọng và xưng hô tiếng Việt — PHẢI
**Luật.**
- Chọn **một** cách xưng hô và giữ suốt sản phẩm. Mặc định: gọi người dùng là **"bạn"**, sản phẩm xưng **"chúng tôi"** hoặc tránh xưng (câu chủ động không chủ ngữ: "Đã lưu thay đổi").
- Ngân hàng, bảo hiểm, chính phủ, y tế: trang trọng, "Quý khách" chỉ ở văn bản chính thức (email, hợp đồng), UI vẫn nên "bạn" hoặc không xưng để ngắn.
- Sản phẩm cho giới trẻ có thể thân mật hơn nhưng **không** dùng teencode, không đùa trong thông báo lỗi hay khi mất tiền/dữ liệu.
- Câu ngắn, thể chủ động, một ý mỗi câu. Từ Việt thông dụng thay từ Anh khi có ("Đăng nhập", "Tải lên", "Cài đặt"); giữ thuật ngữ tiếng Anh khi người dùng ngành quen hơn (dashboard, API, KPI).
- Viết hoa chữ đầu câu cho tiêu đề, nút, menu ("Thêm sản phẩm mới"), không viết Hoa Mỗi Chữ.
**Sai.** Trộn "Bạn", "Quý khách", "mình", "cậu" trên cùng app; "Oops! Có gì đó sai sai rồi 😅" khi thanh toán thất bại.
**Nguồn.** [GOV.UK Service Manual — Writing for user interfaces](https://www.gov.uk/service-manual/design/writing-for-user-interfaces) · [Material — Communication / writing (codelab)](https://codelabs.developers.google.com/codelabs/material-communication-guidance) · [Apple HIG — Writing](https://developer.apple.com/design/human-interface-guidelines/writing)

## CNT-02 · Nút và link — PHẢI
- Nhãn nút = **động từ + đối tượng/kết quả**, 1–4 từ: "Đặt lịch khám", "Tải hoá đơn PDF", "Thanh toán 349.000 ₫".
- Nút trong dialog lặp lại động từ của tiêu đề: tiêu đề "Xoá dự án?" → nút "Xoá dự án" / "Huỷ".
- Link nói đích: "Xem chính sách đổi trả" thay vì "Bấm vào đây".
- Tránh: "OK", "Submit", "Khám phá ngay", "Tìm hiểu thêm" lặp nhiều lần không ngữ cảnh, "Bắt đầu hành trình".
**Nguồn.** [WCAG 2.2 — 2.4.4 Link Purpose (In Context)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html) · [GOV.UK — Button](https://design-system.service.gov.uk/components/button/)

## CNT-03 · Thông báo lỗi — PHẢI
Cấu trúc: **chuyện gì xảy ra** (bằng lời thường) + **vì sao** (nếu giúp được) + **làm gì tiếp**. Không đổ lỗi người dùng, không mã lỗi trần, không "Đã có lỗi xảy ra" chung chung.
| Sai | Đúng |
|---|---|
| Lỗi 500 | Chưa tải được đơn hàng. Kiểm tra kết nối rồi bấm Thử lại. |
| Email không hợp lệ | Nhập email đầy đủ, ví dụ ten@congty.vn |
| Bạn đã nhập sai mật khẩu | Mật khẩu chưa đúng. Còn 2 lần thử trước khi tài khoản tạm khoá 15 phút. |
| Thanh toán thất bại | Ngân hàng chưa xác nhận giao dịch. Tiền chưa bị trừ. Thử lại hoặc chọn phương thức khác. |
**Nguồn.** [NN/g — Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/) · [GOV.UK — Error message](https://design-system.service.gov.uk/components/error-message/)

## CNT-04 · Tiêu đề, mô tả, số liệu — PHẢI
- Tiêu đề nói **cụ thể** sản phẩm làm gì cho ai (VIS-12). Không khẩu hiệu rỗng: "Giải pháp toàn diện", "Nâng tầm trải nghiệm", "Kỷ nguyên mới".
- **Không bịa số liệu**: số khách hàng, %, đánh giá sao, logo đối tác phải có thật và có nguồn. Mockup thì đánh dấu "(ví dụ)".
- Định dạng số, tiền, ngày theo TYP-06.
- Giữ cùng một tên cho cùng một thứ (không lúc "Đơn hàng", lúc "Order", lúc "Giao dịch").
**Nguồn.** [NN/g — Trustworthiness in Web Design](https://www.nngroup.com/articles/trustworthy-design/) · [Deceptive Design — Fake social proof (các mẫu lừa)](https://www.deceptive.design/types/fake-urgency)

## CNT-05 · Ảnh — PHẢI
- Ảnh **thật, cụ thể**: sản phẩm, nơi chốn, người dùng thật (có quyền sử dụng). Ảnh stock "người cười bắt tay" làm giảm tin cậy.
- Ảnh nội dung có `alt` mô tả mục đích; ảnh trang trí `alt=""`.
- Tỷ lệ ảnh nhất quán trong một danh sách (VIS-11); `object-fit: cover` + điểm lấy nét đúng chủ thể.
- Chữ trên ảnh cần lớp phủ đủ contrast (COL-04).
- Định dạng hiện đại (AVIF/WebP), `width`/`height` hoặc `aspect-ratio` để tránh CLS, `loading="lazy"` dưới màn đầu.
- **Không** dùng ảnh/logo/minh hoạ của thương hiệu khác; không dùng ảnh do AI tạo có chữ méo, tay sai, giả làm ảnh thật.
**Nguồn.** [W3C WAI — Images tutorial](https://www.w3.org/WAI/tutorials/images/) · [web.dev — Cumulative Layout Shift](https://web.dev/articles/cls) · [NN/g — Trustworthiness in Web Design](https://www.nngroup.com/articles/trustworthy-design/)

## CNT-06 · Icon — PHẢI
- Một bộ icon duy nhất (cùng lưới 24, cùng độ dày nét 1.5–2px, cùng kiểu đầu nét/góc), cỡ 16/20/24.
- Icon phổ biến (tìm, đóng, menu, giỏ, home) có thể đứng một mình; icon ít phổ biến **phải có nhãn chữ**.
- Không dùng **emoji** làm icon giao diện (hiển thị khác nhau giữa hệ điều hành, khó kiểm soát màu/cỡ, đọc to lên rất lạ).
- Icon chức năng contrast ≥ 3:1. Icon trong nút cùng màu chữ nút.
- Trên iOS dùng SF Symbols, Android dùng Material Symbols khi làm native.
**Nguồn.** [NN/g — Icon Usability](https://www.nngroup.com/articles/icon-usability/) · [Material 3 — Icons](https://m3.material.io/styles/icons/overview) · [Apple HIG — SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols)

## CNT-07 · Minh hoạ — NÊN
- Minh hoạ phục vụ một vai trò: giải thích khái niệm, empty state, onboarding, lỗi 404. Không minh hoạ chỉ để lấp hero.
- Một phong cách cho cả sản phẩm (nét/khối, bảng màu lấy từ token, ít màu).
- Minh hoạ người: đa dạng, không rập khuôn; không dùng phong cách "người tay dài thân tím" đại trà.
- Tránh "blob" mờ, khối 3D bóng loáng, hình cầu gradient đặt sau nội dung (xem AI-02).
**Nguồn.** `catalog/foundations/fnd.illustration.md` · [NN/g — Visual Design Glossary](https://www.nngroup.com/articles/visual-design-cheat-sheet/)
