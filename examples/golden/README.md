# Golden screens

8 trang mẫu, mỗi trang một ngành × một hướng thiết kế (`skill/references/design-directions.md`). Tất cả dùng **bộ kit** (`skill/kit/`), **token preset** (`tokens/presets/`), icon tự vẽ, minh hoạ SVG tự vẽ từ token. Không dùng logo, ảnh, câu chữ của thương hiệu thật; tên doanh nghiệp, số liệu, địa chỉ đều **giả định cho ví dụ**.

Mục đích: làm chuẩn so sánh ("đẹp tới mức này") cho agent và cho eval `python evals/run.py --suite visual`.

| Trang | Ngành × preset | Mẫu học từ research | Điểm máy |
|---|---|---|---|
| `01-restaurant-warm` | Nhà hàng × warm-commerce | Logo giữa, giờ/địa chỉ/điện thoại ngay màn đầu, menu HTML (không PDF) có nhóm dính, CTA bar dính trên phone | 100 |
| `02-hotel-luxe` | Khách sạn boutique × luxe | Thanh đặt phòng dính, giá **đã gồm thuế phí**, phòng 4:5 với CTA gạch chân, phone cuộn ngang | 98 |
| `03-law-editorial` | Văn phòng luật × editorial | Form mô tả vụ việc ngay hero, bảng lĩnh vực + phí công khai, người phụ trách | 100 |
| `04-nonprofit-playful` | Quỹ từ thiện × playful | Form ủng hộ trong hero, số tiền gắn với tác động, số liệu ghi nguồn, bảng chi tiêu | 100 |
| `05-fitness-darktech` | Phòng tập × dark-tech (tối) | Lịch lớp lọc được là nội dung chính; phone đổi bảng thành thẻ; FAQ người mới | 100 |
| `06-logistics-default` | Giao hàng × default | Ô tra vận đơn là hero, timeline trạng thái, tách đối tượng, báo giá nhanh | 100 |
| `07-auto-configurator-darktech` | Ô tô điện × dark-tech (sáng) | Configurator: phiên bản, màu, mâm, giá lăn bánh cập nhật | 100 |
| `08-gov-service-clinical` | Dịch vụ công × clinical | Một câu hỏi mỗi trang, tóm tắt lỗi đầu trang, lỗi inline, "lưu và làm tiếp" | 100 |

Điểm máy chi tiết: `scores.json`. Ảnh thu nhỏ: `shots/` (desktop 640px, phone 300px).

## Đã tự nhìn ảnh và sửa (vòng rubric)

- Khách sạn: hero cắt ảnh phòng bị lệch → thay bằng minh hoạ dãy nhà ống toàn chiều ngang; 4 ô màu phòng sặc sỡ → một tông trung tính đổi độ đậm (luxe tiết chế màu); phone xếp 4 phòng dọc quá dài → cuộn ngang có snap.
- Từ thiện: radio mặc định 100.000 ₫ nhưng nút ghi 200.000 ₫ → đồng bộ; minh hoạ 6 màu → 2 màu + màu nhấn.
- Phòng tập: tiêu đề hoa dính vào đoạn dẫn → thêm khoảng cách, line-height cho dấu tiếng Việt; bảng lịch trên phone bị ép chữ 1 từ/dòng → đổi thành thẻ.
- Dịch vụ công: ô "ngày" bị cắt chữ, "Đăng xuất" xuống dòng → nới rộng, nowrap.
- Chung: số tiền bị tách "₫" xuống dòng → nowrap cho số liệu; tiêu đề cột footer dùng font serif cỡ nhỏ → về sans (sửa trong kit).

## Chạy lại

```bash
python examples/golden/build.py
skill/scripts/uid critique examples/golden/01-restaurant-warm/index.html --out /tmp/crit
python evals/run.py --suite visual -v
```
