# Nội dung mẫu tiếng Việt (thay lorem ipsum)

Dùng nội dung **có vẻ thật của đúng ngành**: tên riêng Việt, giá VND, địa chỉ, giờ mở cửa. Ghi "(giả định cho ví dụ)" khi là sản phẩm không có thật.
Không bịa số liệu "chứng minh" (khách hàng, tăng trưởng %) trong UI sẽ phát hành; khi là mockup, đánh dấu số liệu là ví dụ.

## Quy ước
- Tiền: `349.000 ₫` (dấu chấm ngăn nghìn, khoảng trắng hẹp trước ₫); số lớn rút gọn: `182,5 tr ₫`, `1,2 tỷ ₫` (dấu phẩy thập phân).
- Ngày: `28/11/2026`, `Thứ Bảy, 28/11`; giờ `9:00–21:00` (gạch nối en, 24h).
- SĐT: `028 1234 567`, `0903 123 456`, tổng đài `1900 1234`; luôn là `tel:` link.
- Địa chỉ: `12 Lý Tự Trọng, P. Bến Nghé, Q.1, TP.HCM` — khi cần ngắn: `Q.1, TP.HCM`.
- Tên người: Nguyễn Minh Anh, Trần Gia Huy, Lê Thu Hà, Phạm Quốc Bảo, Võ Ngọc Lan, Đặng Hoàng Nam. Tránh "Nguyễn Văn A".
- Nút: động từ + kết quả: "Đặt bàn tối nay", "Gửi hồ sơ", "Tra cứu", "Thêm vào giỏ · 349.000 ₫". Tránh "Submit", "OK", "Khám phá ngay".

## Theo ngành (tiêu đề hero · mô tả · CTA)
| Ngành | Tiêu đề | Mô tả | CTA chính / phụ |
|---|---|---|---|
| Nhà hàng | Phở bò Nam Định, nấu từ 4 giờ sáng | Nước dùng hầm 12 tiếng, bánh phở tráng mỗi ngày. Mở cửa 6:00–22:00. | Đặt món giao tận nơi / Đặt bàn |
| Khách sạn | Mười hai phòng nhìn ra phố cổ | Nhà phố 1930 phục dựng, cách Hồ Gươm 4 phút đi bộ. | Kiểm tra phòng trống / Xem phòng |
| Luật | Tranh chấp hợp đồng thương mại, xử lý trong 30 ngày đầu | 14 luật sư, 9 năm tại TP.HCM. Báo phí trước khi nhận vụ việc. | Mô tả vụ việc của bạn / Xem phí |
| Từ thiện | 200.000 ₫ là một tuần sữa cho một em ở điểm trường Pá Ngăm | Báo cáo chi tiêu công khai mỗi quý, kiểm toán độc lập. | Ủng hộ hằng tháng / Ủng hộ một lần |
| Fitness | Lớp boxing 45 phút, tối đa 12 người | 3 phòng tập ở Q.1, Q.3, Thảo Điền. Buổi đầu miễn phí. | Đặt buổi thử / Xem lịch lớp |
| Logistics | Tra vận đơn | Nhập tối đa 20 mã, cách nhau bằng dấu phẩy. | Tra cứu / Báo giá nhanh |
| Ô tô | Cấu hình xe của bạn | Giá lăn bánh tạm tính cập nhật theo từng lựa chọn. | Đặt lái thử / Tìm đại lý |
| Dịch vụ công | Đăng ký tạm trú trực tuyến | Mất khoảng 10 phút. Chuẩn bị: CCCD, hợp đồng thuê nhà (ảnh chụp). | Bắt đầu |
| Phòng khám | Đặt lịch khám nhi, có kết quả trong ngày | Bác sĩ trực từ 7:00–20:00, kể cả Chủ nhật. | Chọn giờ khám / Gọi tổng đài |
| SaaS | Biên bản cuộc họp tự viết trong 30 giây | Nghe cuộc họp, tách ý chính, việc cần làm và người phụ trách. | Dùng thử 14 ngày / Xem cách hoạt động |

## Microcopy trạng thái
- Rỗng (lần đầu): "Chưa có hoá đơn nào" + "Tạo hoá đơn đầu tiên". Rỗng (lọc): "Không có kết quả cho “bàn gỗ óc chó”" + "Xoá bộ lọc".
- Lỗi mạng: "Mất kết nối. Thay đổi của bạn đã được lưu trên máy và sẽ gửi khi có mạng."
- Lỗi form: "Nhập số điện thoại 10 chữ số, ví dụ 0903 123 456" (nói cách sửa, không "Không hợp lệ").
- Xác nhận xoá: tiêu đề nêu đối tượng "Xoá dự án “Nhà phố Thủ Đức”?" + hậu quả + nút "Xoá vĩnh viễn" / "Huỷ".
- Toast: "Đã lưu thay đổi", "Đã xoá 3 ảnh · Hoàn tác".
- Popup từ chối: "Không, cảm ơn" (không mỉa mai).

## Icon & minh hoạ
- Icon: `kit/icons.svg` (tự vẽ, MIT/CC-BY). Không dùng emoji làm icon UI.
- Minh hoạ: hình khối phẳng dùng `--color-data-*` (xem `examples/06-kit-gallery/build.py` hàm `art()`); thay bằng ảnh thật của khách hàng khi có. Không lấy ảnh/logo của thương hiệu khác.


## Đánh giá, lời chứng thực, điểm sao
- Mỗi testimonial ghi nguồn (Google Maps, Zalo, khảo sát nội bộ) kèm tháng/năm. Không có nguồn thật thì ghi rõ "(ví dụ)" trong nội dung mẫu.
- Điểm "4,8/5 từ 312 đánh giá" phải có nơi đếm. Không có thì bỏ, đừng làm tròn cho đẹp.
- Không viết "chỉ còn N suất" nếu không lấy từ dữ liệu tồn kho thật (`anti.fake-urgency`).
- Thanh điểm theo hạng mục phải vẽ theo thang 0–5 thật; thanh 4,6 và 4,9 dài gần bằng nhau là vô nghĩa.
