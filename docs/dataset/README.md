# Bộ dữ liệu giao diện site thật

Dùng để học **cấu trúc** (bố cục, điều hướng, cách dùng màu và chữ) từ site thật, làm bằng chứng cho luật trong `skill/rules/`. Không dùng để sao chép logo, ảnh, câu chữ hay màu thương hiệu.

| File | Nội dung |
|---|---|
| `summary.md` | Thống kê toàn bộ: màu, gradient/neon/glow, font, thư viện, theo ngành |
| `sites.csv` | Số đo từng site (màu theo vai trò, tỷ lệ gradient, glow, kính mờ, font, bo góc, thư viện) và trạng thái chụp |
| `visual-notes.jsonl` | Ghi chú bằng mắt từng site: bố cục, điều hướng, chữ, màu, điểm nên học, lỗi, dấu hiệu "chất AI" |

## Cách thu thập
- Danh sách: `pipeline/sites/dataset-v1.csv` (279 site, 32 ngành, 79 site Việt Nam).
- Chụp bằng `pipeline/collect/dataset_capture.py`: desktop 1440×900 và phone 390×844, chế độ sáng và tối, ngày 29/11/2026. Tôn trọng robots.txt: site chặn thì không chụp.
- Kết quả: 225 ok, 40 bị robots.txt chặn, 11 lỗi 403, 1 lỗi 404, 1 lỗi 405, 1 lỗi mạng. Danh sách từng site ở cột `status` của `sites.csv`.
- 30/225 site có màn đầu bị popup, cookie, loader hoặc trang xác minh che; ghi chú của các site này chỉ có dòng "ảnh bị che".

## Ảnh chụp
Ảnh chỉ lưu trên máy nghiên cứu, **không** nằm trong repo hay gói phát hành (bản quyền thuộc chủ site).

## Dựng lại phần skill từ dữ liệu
```bash
python tools/build_color_library.py   # skill/rules/14-color-library.md
python tools/build_industries.py      # skill/rules/13-industries.md
```

## Dataset component v6 (30/11/2026)
- Danh sách: `pipeline/sites/dataset-v2.csv` (1.062 site, 32 ngành, 298 site Việt Nam).
- Chụp bằng `pipeline/collect/component_capture.py` + `component_js.js` trên máy người dùng: trang chủ ở desktop 1440, tablet 820, phone 390, thêm một lượt `prefers-color-scheme: dark`; tối đa 3 trang phụ (bảng giá, đăng ký, liên hệ, sản phẩm) ở desktop và phone. Tôn trọng robots.txt.
- Kết quả: 806 site ok, 198 bị robots.txt chặn, 47 lỗi HTTP (39 lỗi 403, 4 lỗi 429, 3 lỗi 404, 1 lỗi 405), 11 lỗi script. 825 site có ít nhất một component (gồm vài site lỗi giữa chừng nhưng đã kịp đo trang chủ).
- 92.465 mẫu thuộc 26 loại (43.598 mẫu khác nhau khi đếm mỗi trang một lần). Số từng loại: `skill/rules/18-component-library.md`.
- `docs/dataset/components/<loại>.csv`: mỗi dòng một mẫu gồm site, ngành, ngôn ngữ, trang, khung, hộp, style đo được (nền, chữ, bo góc, viền, bóng, gradient, font…) và thuộc tính cấu trúc riêng của loại. Chỉ có nhãn ngắn (nhãn nút, CTA), không lưu nội dung, ảnh hay logo. Cột `crop` là đường dẫn ảnh cắt trên máy nghiên cứu; ảnh không phát hành.
- `components/summary.json`: số mẫu, số site, biến thể, trung vị theo loại.

```bash
python tools/build_component_library.py <comp-out>/components.jsonl --sites <comp-out>/sites-components.jsonl
# ghi docs/dataset/components/*, skill/rules/18-component-library.md và khối số đo trong 15, 16
```

## Bổ sung hằng ngày (từ 01/12/2026)
- Mỗi ngày máy nghiên cứu tự chụp thêm site thật mới (nguồn Tranco top 1M, bỏ site và thương hiệu đã có) tới khi mỗi loại trong 26 loại có ≥ 20 mẫu khác nhau mới, rồi dựng lại dataset, tăng patch version và push. Cách chạy: `pipeline/daily/README.md`.
- Báo cáo từng ngày: `docs/dataset/daily/<ngày>.md` (loại nào chưa đủ thì ghi rõ). Danh sách site: `pipeline/sites/daily/<ngày>.csv`.
