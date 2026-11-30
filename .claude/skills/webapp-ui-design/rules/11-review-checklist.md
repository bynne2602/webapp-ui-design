# 11 · Checklist review cuối và cách chấm điểm

Chạy checklist này trên **ảnh chụp thật** của giao diện (phone + desktop, light + dark) và trên code. Mỗi mục: ✅ đạt · ⚠️ lỗi nhỏ · ❌ lỗi lớn. Mục có nhãn **[CHẶN]** mà ❌ thì không được giao, bất kể tổng điểm.

## Cách chấm
- Mỗi nhóm có trọng số. Điểm nhóm = (số ✅ + 0,5 × số ⚠️) / tổng mục × trọng số.
- **Tổng ≥ 85 và không có [CHẶN] ❌** → giao. 70–84 → sửa rồi chấm lại. < 70 → xem lại hướng thiết kế.
- Ghi kết quả vào phần Checklist của output (Brief → Tokens → Code → Checklist), mỗi ❌/⚠️ kèm mã luật và cách sửa.

## A. Bố cục và đồ họa — 15 điểm
- [ ] Nhóm rõ: khoảng cách giữa nhóm ≥ 2× trong nhóm (VIS-01)
- [ ] Cùng chức năng cùng diện mạo (VIS-02)
- [ ] Nheo mắt thấy ngay điểm quan trọng nhất (VIS-04)
- [ ] **[CHẶN]** Mỗi vùng nhìn chỉ một CTA đặc (VIS-05)
- [ ] Bám ≤ 3–4 đường căn dọc; không trộn căn giữa/trái trong một cột (VIS-06)
- [ ] Màn đầu trả lời: đây là gì, cho ai, làm gì tiếp (VIS-12)
- [ ] Ảnh cùng tỷ lệ trong một danh sách (VIS-11)

## B. Chữ — 15 điểm
- [ ] Cỡ chữ đều thuộc thang, ≤ 7 cỡ/màn (TYP-01)
- [ ] Line-height đúng theo cỡ; tiếng Việt body ≥ 1.5 (TYP-02)
- [ ] Đoạn văn ≤ 75 ký tự/dòng (TYP-03)
- [ ] ≤ 2 họ font, weight ≤ 3 mức (TYP-04)
- [ ] **[CHẶN]** Dấu tiếng Việt hiển thị đúng font, không bị cắt (TYP-05)
- [ ] Số trong bảng tabular, căn phải; tiền/ngày đúng định dạng VN (TYP-06)
- [ ] Chuỗi dài, email, URL không tràn; không cắt giá/tên (TYP-07)

## C. Màu — 15 điểm
- [ ] Màu nhấn ≤ ~10% diện tích (COL-01)
- [ ] Component chỉ dùng token vai trò (COL-03)
- [ ] **[CHẶN]** Chữ ≥ 4.5:1 (lớn ≥ 3:1), thành phần UI ≥ 3:1 — cả light và dark (COL-04)
- [ ] Dark mode là bảng riêng, không đen tuyền + neon (COL-05, THM-03, THM-05)
- [ ] Contrast đạt trên **mọi** mặt nền (bg, subtle, surface, raised, overlay) ở mọi theme (THM-06)
- [ ] Theo hệ thống mặc định, công tắc 3 trạng thái, không loé trắng khi tải, có `color-scheme` (THM-07)
- [ ] Logo, ảnh, biểu đồ, focus, ô nhập ổn ở theme tối (THM-09, THM-10, THM-11)
- [ ] **[CHẶN]** Không gradient ngoài 5 trường hợp được phép; không gradient chữ/nút (COL-06)
- [ ] **[CHẶN]** Không neon diện rộng, không glow (COL-07)
- [ ] Không thông tin nào chỉ truyền bằng màu (COL-09)
- [ ] Biểu đồ an toàn mù màu, có nhãn trực tiếp (COL-10)

## D. Lưới và chi tiết — 10 điểm
- [ ] Khoảng cách thuộc thang 4/8 (GRD-01)
- [ ] Lưới cột theo breakpoint; desktop không phải phone phóng to (GRD-02)
- [ ] **[CHẶN]** Không cuộn ngang ở 320px, phóng chữ 200% không mất nội dung (RSP-02)
- [ ] Từng component đổi bố cục theo bảng RSP-05 (navbar, hero, card, bảng, form, bảng giá, footer…)
- [ ] Hover có phương án cho chạm; dùng `svh/dvh`, vùng an toàn cho thanh dưới (RSP-06, RSP-07, RSP-08)
- [ ] Bo góc theo thang, bo lồng nhau khớp (GRD-04)
- [ ] Bóng theo cấp elevation, trung tính (GRD-05)
- [ ] **[CHẶN]** Vùng chạm ≥ 24px (44pt iOS / 48dp Android cho touch) (GRD-06)

## E. Tương tác và UX — 15 điểm
- [ ] Phản hồi mọi thao tác; trạng thái hệ thống rõ (UX-01 #1, UX-07)
- [ ] Có hoàn tác/huỷ cho thao tác phá huỷ (UX-01 #3)
- [ ] Theo quy ước nền tảng (UX-04, `12-design-systems.md`)
- [ ] Mọi thứ bấm được trông bấm được (UX-09)
- [ ] Không dark pattern (UX-10, BHV-12)
- [ ] Tiêu đề và chữ đầu dòng đủ nghĩa khi chỉ quét; thông tin quan trọng không nằm trong ảnh (BHV-01, BHV-03)
- [ ] Giá, phí, liên hệ, chính sách hiển thị trước khi bắt nhập thông tin (BHV-07, BHV-08)
- [ ] Nút có nhãn động từ cụ thể, đủ 6 trạng thái (CMP-07)

## F. Component và trạng thái — 10 điểm
- [ ] Form: label hiển thị, lỗi dưới ô, không disable nút gửi (CMP-01)
- [ ] Điều hướng: biết đang ở đâu, đúng kiểu cho nền tảng (CMP-02)
- [ ] Bảng: căn đúng, header dính, sắp xếp/lọc rõ, phone có phương án (CMP-03)
- [ ] **[CHẶN]** Có đủ trạng thái rỗng/tải/lỗi cho mọi khối dữ liệu (CMP-05)
- [ ] Overlay đúng loại, không modal khi vào trang (CMP-06)

## G. Chuyển động — 5 điểm
- [ ] Thời lượng 150–300ms phần lớn, easing đúng hướng (MOT-01, MOT-02)
- [ ] Chuyển động có mục đích, không fade-up mọi section (MOT-03)
- [ ] **[CHẶN]** Có bản reduced motion (MOT-04)

## H. Accessibility — 10 điểm
- [ ] **[CHẶN]** Dùng được hoàn toàn bằng bàn phím, focus thấy rõ, không bị che (A11Y-02)
- [ ] Landmark, heading, tên trợ năng, `lang="vi"` (A11Y-03)
- [ ] Không vỡ ở zoom 200% và rộng 320px (1.4.4, 1.4.10)
- [ ] Thông báo trạng thái đọc được qua `aria-live` (4.1.3)

## I. Nội dung — 5 điểm
- [ ] Một kiểu xưng hô, câu ngắn chủ động (CNT-01)
- [ ] **[CHẶN]** Không số liệu/testimonial/logo bịa (CNT-04, AI-06, AI-08, AI-16)
- [ ] Lỗi nói cách sửa (CNT-03)
- [ ] Một bộ icon, không emoji làm icon (CNT-06)

## J. Chống "chất AI" — trừ điểm
Mỗi dấu hiệu AI-01…AI-20 còn tồn tại: **−2 điểm**. ≥ 3 dấu hiệu: xem lại hướng thiết kế.

---
Bản rút gọn 12 câu cho người chấm bằng mắt: `references/visual-rubric.md`.
