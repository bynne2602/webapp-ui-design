# Vietnamese UI

Entity `fnd.vietnamese-typography`.

## Chữ
- Font phải đủ dấu tổ hợp + dựng sẵn (NFC). Test chuỗi: `Ặ Ẫ Ở Ữ Ỵ — Thiết kế giao diện người dùng`.
- line-height body ≥ 1.5 (token `font.line-height.vietnamese` = 1.6); heading ≥ 1.2 để dấu không chạm dòng trên.
- Tránh `text-transform: uppercase` cho câu dài; chữ hoa có dấu cao, dễ chạm.
- Chuỗi tiếng Việt dài hơn tiếng Anh ~15–30% → nút/tab không cố định width.
- Không ngắt từ giữa âm tiết; dùng `word-break: normal; overflow-wrap: anywhere` cho URL/mã.

## Định dạng (`lang="vi"`, `Intl` locale `vi-VN`)
| Loại | Đúng | Sai |
|---|---|---|
| Tiền | `1.250.000 ₫` hoặc `1.250.000đ` | `₫1,250,000` |
| Số thập phân | `12,5%` | `12.5%` |
| Ngày | `28/11/2026` · `Thứ Bảy, 28 tháng 11` | `11/28/2026` |
| Giờ | `14:30` | `2:30 PM` (trừ khi sản phẩm chọn) |
| Điện thoại | `0912 345 678` | — |

```js
new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' }).format(1250000) // "1.250.000 ₫"
new Intl.DateTimeFormat('vi-VN').format(d) // "28/11/2026"
```

## Văn phong
- Xưng hô nhất quán (“bạn”), ngắn, động từ đầu nút: “Lưu thay đổi”, “Thanh toán”.
- Lỗi nói cách sửa: “Số điện thoại cần 10 chữ số” thay vì “Không hợp lệ”.
- Không confirmshaming (“Không, tôi không muốn tiết kiệm”) — `anti.confirmshaming`.
- Địa chỉ: Tỉnh/Thành → Phường/Xã → số nhà (theo đơn vị hành chính hiện hành, kiểm lại khi có thay đổi).
