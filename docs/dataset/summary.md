# Bộ dữ liệu giao diện site thật — tóm tắt

Chụp 279 site trong 32 ngành (ngày 29/11/2026, desktop 1440×900 + phone 390×844, chế độ sáng và tối). Kết quả: ok 225, skipped-robots 40, http-403 11, http-404 1, http-405 1, error 1.
Ảnh chụp chỉ lưu nội bộ trên máy nghiên cứu (không phát hành). `sites.csv` chứa số đo từng site, `visual-notes.jsonl` chứa ghi chú bố cục bằng mắt.

**Lưu ý khi đọc số đo.** 45/222 site có chữ chính và nền đo được không đủ tương phản (< 3:1) vì chữ nằm trên ảnh/video hoặc có lớp phủ cookie; các site này bị loại khỏi bảng màu nguyên mẫu. Một số site được tính là "nền tối" chỉ vì modal/overlay đang mở lúc chụp, nên tỷ lệ nền tối 20% có thể cao hơn thực tế. 30/225 site có màn đầu bị popup, cookie, loader hoặc trang xác minh che.

## Màu
- Nền tối làm mặc định: 45 site (20%, có lẫn overlay — xem lưu ý).
- Diện tích nền có màu (không trung tính) trên tổng nền: trung vị 1%, 75% site ≤ 10%, 90% ≤ 30%.
- Có ít nhất một gradient (khối > 4.000px²): 130 site (59%); gradient chiếm ≥ 5% diện tích trang: 89 (40%). Phần lớn là lớp phủ trên ảnh/video và nền chuyển tông nhẹ; xem ghi chú bằng mắt.
- Chữ gradient: 20 site (9%). Bóng phát sáng (glow): 10 (5%). Màu neon > 1% diện tích: 1 (< 1%). Kính mờ (backdrop-filter): 60 (27%), chủ yếu ở header dính và menu.

## Font (font chính theo diện tích chữ)

- Inter (gộp Inter, inter, Inter Variable): 31
- Open Sans: 6
- Arial: 7
- Roboto: 5
- Noto Sans: 3
- Be Vietnam Pro, ui-sans-serif, Nunito Sans, Public Sans, -apple-system, SF Pro Display, Plus Jakarta Sans: mỗi font 2
- Còn lại là font riêng của thương hiệu (mỗi font 1 site).

## Thư viện nhận diện được

nextjs 87 · tailwind 70 · swiper 42 · slick 21 · wordpress 16 · shopify 8 · lenis 7 · gsap 5 · nuxt 5 · lottie 4 · splide 4 · webflow 2 · framer 2 · threejs 1 · gatsby 1

## Theo ngành

| Ngành | Site ok | Nền tối | Có gradient lớn | Glow/neon |
|---|---|---|---|---|
| agency | 7 | 3 | 0 | 0 |
| ai | 5 | 1 | 2 | 0 |
| architecture-interior | 5 | 0 | 1 | 0 |
| automotive | 7 | 2 | 4 | 1 |
| beauty | 7 | 2 | 1 | 0 |
| developer-tools | 3 | 2 | 3 | 0 |
| ecommerce-fashion | 6 | 1 | 2 | 0 |
| ecommerce-general | 9 | 1 | 4 | 0 |
| education | 11 | 1 | 6 | 3 |
| entertainment | 7 | 5 | 2 | 0 |
| events-ticketing | 5 | 3 | 2 | 0 |
| fintech | 12 | 3 | 3 | 1 |
| fitness | 6 | 2 | 2 | 0 |
| food-beverage | 14 | 2 | 2 | 0 |
| gaming | 4 | 1 | 2 | 0 |
| government | 8 | 0 | 0 | 0 |
| hardware | 5 | 2 | 2 | 0 |
| healthcare | 7 | 0 | 4 | 0 |
| home-furniture | 5 | 0 | 2 | 0 |
| insurance | 5 | 1 | 3 | 1 |
| legal | 6 | 1 | 3 | 0 |
| logistics | 8 | 0 | 5 | 0 |
| media | 8 | 0 | 3 | 0 |
| nonprofit | 7 | 1 | 3 | 0 |
| pets | 3 | 1 | 0 | 0 |
| productivity | 10 | 2 | 6 | 1 |
| real-estate | 5 | 1 | 3 | 0 |
| recruitment-hr | 5 | 0 | 4 | 1 |
| saas | 16 | 4 | 10 | 3 |
| sports-outdoor | 3 | 0 | 0 | 0 |
| telecom-utility | 3 | 1 | 0 | 0 |
| travel | 10 | 2 | 5 | 0 |

Site bị robots.txt chặn hoặc trả lỗi không được chụp; danh sách trong `sites.csv` (cột status).
