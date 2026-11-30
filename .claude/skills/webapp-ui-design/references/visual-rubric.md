# Vòng render → critique → sửa (bắt buộc cho mọi UI web)

Máy đo được những gì đo được; phần còn lại agent phải **tự nhìn ảnh**.

## Quy trình
1. `uid critique page.html --sizes phone,desktop --themes light,dark` → ảnh PNG + `critique.md`.
2. Sửa theo danh sách *theo thứ tự* (critical → major → minor). Không sửa minor trước major.
3. Mở từng ảnh, trả lời 8 câu dưới đây bằng **có/không + lý do 1 dòng**. Mỗi "không" là một việc sửa.
4. Chạy lại. Tối đa 3 vòng. Ghi điểm trước/sau vào Checklist của output.
5. Đạt = điểm máy ≥ 85, không còn critical/major, và ≥ 7/8 câu "có".

## 8 câu tự nhìn
| # | Câu hỏi | Lỗi hay gặp ở UI do AI tạo |
|---|---|---|
| 1 | Tiêu điểm 3 giây: nhìn lướt có biết trang nói gì, làm gì tiếp? | Hero chung chung, tiêu đề kiểu "Nâng tầm trải nghiệm" |
| 2 | Chỉ một hành động chính mỗi màn? | 3 nút cùng màu nhấn cạnh nhau |
| 3 | Khoảng trắng có nhịp (trong nhóm < giữa nhóm < giữa section)? | Mọi khoảng cách bằng nhau → phẳng |
| 4 | Mép trái thẳng hàng xuyên suốt? | Card lệch vài px, icon không cùng trục chữ |
| 5 | Một màu nhấn, dùng cho thứ quan trọng? | Gradient tím-xanh khắp nơi, emoji làm icon |
| 6 | Ba cấp chữ phân biệt bằng cỡ + đậm + màu? | Chỉ đổi cỡ, chữ phụ quá nhạt |
| 7 | Chi tiết hoàn thiện: icon cùng nét, bóng cùng hướng, số tabular? | Bóng đổ nặng, viền + bóng + nền cùng lúc |
| 8 | Mobile là thiết kế riêng (tab bar/sheet, chạm ≥ 44px)? | Desktop bóp nhỏ, menu hamburger che nội dung chính |

## Dark theme — kiểm riêng
- Không có khối nền trắng đột ngột (đừng dùng `bg-inverse` cho section lớn).
- Bóng đổ gần như vô hình trong dark → phân lớp bằng nền `surface-raised` + viền mảnh.
- Ảnh/minh hoạ nền trắng cần viền hoặc nền riêng.

## "Chất AI phèn" — dấu hiệu cần xoá
Gradient tím/hồng mặc định, glassmorphism không lý do, 3 card icon-tiêu đề-mô tả giống hệt nhau làm toàn bộ nội dung,
tiêu đề sáo rỗng ("Unlock", "Elevate", "Nâng tầm"), số liệu bịa tròn (10x, 99%), avatar testimonial ngẫu nhiên,
emoji thay icon, mọi thứ căn giữa, mọi section cùng chiều cao. Thay bằng: nội dung thật của ngành, một chi tiết riêng
(ảnh sản phẩm thật, số liệu có nguồn, bố cục bất đối xứng có chủ đích), tham chiếu `uid refs` có nguồn thật.
