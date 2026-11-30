# 10 · Chống "chất AI" (AI)

"Chất AI" là những lựa chọn mặc định mà công cụ sinh UI hay lặp lại, khiến giao diện trông giống nhau, thiếu chủ ý, thiếu nội dung thật. Mỗi dấu hiệu dưới đây có cách phát hiện và cách sửa. Một trang có **≥ 3 dấu hiệu** thì làm lại phần hướng thiết kế (`references/design-directions.md`), không vá lẻ.

| ID | Dấu hiệu | Cách phát hiện | Sửa |
|---|---|---|---|
| AI-01 | **Gradient tím–xanh/hồng–cam** làm nền hero, nút, chữ | có `linear-gradient` đa hue; chữ `background-clip:text` | màu nền đặc trung tính, 1 màu nhấn từ brand (COL-06) |
| AI-02 | **Blob/aurora/mesh mờ** sau nội dung, hình cầu 3D bóng | phần tử trang trí `filter: blur()` lớn, ảnh "orb" | bỏ; dùng ảnh sản phẩm thật, hoặc để trắng có chủ đích |
| AI-03 | **Neon + glow**: nút lime/cyan phát sáng, viền sáng | `box-shadow` màu bão hoà, `text-shadow` sáng | COL-07: bóng trung tính theo elevation, nhấn bão hoà vừa |
| AI-04 | **Ba card giống hệt** (icon tròn + tiêu đề + 2 dòng) làm toàn bộ nội dung | ≥ 2 hàng card 3 cột cùng cấu trúc | đổi theo nội dung: danh sách có số, so sánh, ảnh thật + chú thích, bảng, quy trình có bước |
| AI-05 | **Emoji làm icon** (🚀 ✨ ⚡ trong tiêu đề, nút, tính năng) | ký tự emoji trong UI | bộ icon thống nhất (CNT-06) hoặc bỏ icon |
| AI-06 | **Số liệu bịa**: "10.000+ khách hàng", "99,9%", "4,9★" không nguồn | số tròn đẹp không có nguồn | bỏ, hoặc số thật có nguồn, hoặc ghi "(ví dụ)" ở mockup |
| AI-07 | **Khẩu hiệu rỗng**: "Nâng tầm…", "Giải pháp toàn diện", "Mở khoá tiềm năng", "Trải nghiệm đột phá" | tiêu đề không nói sản phẩm làm gì | tiêu đề cụ thể: ai, làm gì, kết quả gì (CNT-04) |
| AI-08 | **Logo đối tác giả/lấy của thương hiệu khác** | dải logo xám "Được tin dùng bởi" | chỉ đối tác thật có quyền dùng logo; không có thì bỏ |
| AI-09 | **Glassmorphism khắp nơi**: card kính trên nền gradient | nhiều `backdrop-filter` | chỉ cho lớp nổi tạm thời (COL-07) |
| AI-10 | **Mọi section fade-up khi cuộn**, chữ gõ từng ký tự, số đếm chạy | animation gắn IntersectionObserver cho mọi khối | MOT-03: chỉ chuyển động có mục đích |
| AI-11 | **Bo góc quá lớn đồng loạt** (24–32px cho mọi thứ), bóng to mềm mọi card | radius ≥ 24 ở nút/input; shadow blur ≥ 30 ở card | thang bo theo tính cách (GRD-04), elevation theo cấp (GRD-05) |
| AI-12 | **Font mặc định không chủ ý** (Inter/system cho mọi ngành), không thang | 1 font, cỡ lẻ | chọn cặp font theo hướng thiết kế (TYP-04), thang (TYP-01) |
| AI-13 | **Hero chiếm cả màn** với 1 câu + 2 nút, không thông tin | hero ≥ 100vh, < 20 từ | hero ≤ ~80vh, có giá trị cụ thể + bằng chứng thật + preview sản phẩm |
| AI-14 | **Màu nhấn tràn lan**: badge, icon, viền, chữ đều màu brand | diện tích nhấn > 15% | COL-01: nhấn ≤ 10%, một CTA đặc |
| AI-15 | **Thiếu trạng thái**: chỉ có màn "đẹp" đầy dữ liệu | không có empty/loading/error | CMP-05: thiết kế đủ trạng thái |
| AI-16 | **Testimonial giả** (ảnh người stock, tên chung chung, 5 sao đều) | không nguồn, không ngày | lời chứng thực thật có nguồn, hoặc bỏ |
| AI-17 | **Bảng giá 3 cột cùng chiều cao chữ "Most popular" nghiêng**, nút gradient | — | bảng giá rõ khác biệt giữa gói, so sánh chi tiết dạng bảng, giá VND đúng định dạng |
| AI-18 | **Chữ xám nhạt trên nền xám** "cho tinh tế" | contrast < 4.5 | COL-04 |
| AI-19 | **Dark mode = nền đen tuyền + chữ trắng tinh + nhấn neon** | `#000` + `#fff` + màu bão hoà | COL-05 |
| AI-20 | **Lặp cấu trúc trang mẫu**: hero → logo → 3 tính năng → testimonial → bảng giá → FAQ → CTA, cho mọi ngành | thứ tự section giống template | dựng theo việc người dùng ngành đó cần (`13-industries.md`) |

## Quan sát trên site thật
Bộ dữ liệu có ghi chú bằng mắt cho từng site (`docs/dataset/visual-notes.jsonl`). Phần lớn site thật không có dấu hiệu nào ở bảng trên; khi có, hay gặp nhất là chữ hoặc nút gradient, quầng gradient/glow sau hero, icon lấp lánh "AI", robot hoặc tên lửa 3D phát sáng, emoji trong tiêu đề. Những site được ghi "tốt" thay chúng bằng ảnh thật, UI sản phẩm thật, một màu thương hiệu đặc, typography lớn và chi tiết chỉ ngành đó có (ô tra mã vận đơn, thẻ quyên góp, bộ đếm số liệu thật). Số đếm cụ thể: `14-color-library.md` mục PAL-00.

Ảnh minh họa: `examples/ai-generic-vs-specific.webp`.

## Kiểm nhanh trước khi giao
1. Che logo đi: trang này có thể là của bất kỳ công ty nào khác không? Có → thiếu nội dung cụ thể.
2. Có gradient đa hue, glow, blob, emoji nào không? Có → bỏ.
3. Mỗi con số trên trang có nguồn không?
4. Có ít nhất một chi tiết chỉ ngành/sản phẩm này mới có (ảnh thật, bảng giá thật, quy trình thật, giờ mở cửa, bản đồ, mã vận đơn…)?

**Nguồn.** [NN/g — Glassmorphism](https://www.nngroup.com/articles/glassmorphism/) · [NN/g — Trustworthiness in Web Design](https://www.nngroup.com/articles/trustworthy-design/) · [NN/g — Scrolljacking 101](https://www.nngroup.com/articles/scrolljacking-101/) · [Deceptive Design](https://www.deceptive.design/types/fake-urgency) · quan sát trên bộ dữ liệu site thật của dự án (`14-color-library.md`, `13-industries.md`).
