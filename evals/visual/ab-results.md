# A/B: có skill vs không skill (28/11/2026)

## Thiết lập
- 2 đề: **phòng khám nha khoa ở Đà Nẵng** (mục tiêu: đặt lịch) và **tour Hạ Long 2 ngày 1 đêm cho gia đình** (mục tiêu: đặt tour). Một file HTML tự chứa, phone 390px + desktop 1280px, sáng/tối.
- **A**: agent Claude, cấm đọc repo này, tự thiết kế từ kiến thức sẵn có.
- **B**: agent Claude, bắt buộc theo `skill/SKILL.md` (tra `uid`, chọn preset, dùng kit, vòng `uid critique` tối đa 3 lần).
- Chấm 2 cách:
  1. **Điểm máy** bằng `uid critique` (thước đo của chính skill, nên thiên về B).
  2. **Chấm mù**: một agent khác chỉ xem ảnh chụp đã đổi nhãn ngẫu nhiên (P/Q/R/S), chấm 12 câu trong `judge.md` (0–2 mỗi câu, tối đa 24).

## Kết quả

| Đề | Bản | Điểm máy | Lỗi major | Chấm mù /24 | Judge chọn |
|---|---|---|---|---|---|
| Nha khoa | A (không skill) | 63 — chưa đạt | 10 | 15 | |
| Nha khoa | **B (có skill)** | **100 — đạt** | 0 | **23** | ✓ |
| Hạ Long | A (không skill) | 64 — chưa đạt | 13 | 18 | |
| Hạ Long | **B (có skill)** | **100 — đạt** | 0 | **21** | ✓ |

Trang, ảnh thu nhỏ và báo cáo critique: `evals/visual/ab/<A|B>-<dental|tour>/`.

## Judge nói gì (tóm tắt)
- **Nha khoa:** B có form đặt lịch 3 bước ngay màn đầu, bảng giá niêm yết, quy trình lần đầu, bác sĩ, bản đồ, một màu nhấn, số liệu ghi "(ví dụ)". A chỉ hiện hero: phần dưới trống trong ảnh chụp vì hiệu ứng hiện-khi-cuộn đặt `opacity:0` sẵn. Đây một phần là hiện tượng của ảnh chụp toàn trang, nhưng cũng là lỗi thật khi JS chậm hoặc tắt. A còn có số liệu chứng thực không nguồn và dòng "còn 4 suất" kiểu khan hiếm giả.
- **Hạ Long:** cách biệt nhỏ hơn. A có lịch chọn ngày ấn tượng nhưng dùng hai màu nhấn tranh nhau, nhiều nút cam cùng cấp, chữ avatar khó đọc. B tiết chế hơn: một màu nhấn, một CTA đặc kèm tổng tiền, bảng giá đổi thành thẻ trên phone. B vẫn bị trừ điểm vì cột phải trống sau hero và review không ghi nguồn.

## Đọc kết quả cho đúng
- n = 2 đề, 1 judge, cùng họ model. Đây là tín hiệu, không phải bằng chứng thống kê.
- B được dùng `uid critique` để sửa, A không có công cụ đó. Đây chính là thứ skill mang lại, nhưng điểm máy vì vậy thiên về B. Điểm chấm mù mới là phần so sánh công bằng hơn.
- Lỗi lặp lại ở **cả hai** nhóm: testimonial/điểm đánh giá không ghi nguồn hoặc "ví dụ". Đã đưa vào việc cần làm cho `vietnamese-content.md`.

## Chạy lại
Xem quy trình trong `judge.md`. Nhãn mù được lưu ngoài repo để judge không thấy.
