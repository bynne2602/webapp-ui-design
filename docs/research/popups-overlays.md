# Nghiên cứu: popup và lớp phủ (11/2026)

Tóm tắt bằng lời của mình. Số liệu chuyển đổi là **số do nhà cung cấp công bố**, chỉ để tham khảo, không phải chuẩn.

## Phân loại (gộp từ các nguồn)
| Loại | Chặn nền? | Kích hoạt | Dùng khi | HTML |
|---|---|---|---|---|
| Modal dialog | có | click | xác nhận, form ngắn, đăng nhập, xoá | `<dialog>` + `showModal()` |
| Alert dialog | có | hệ thống | cảnh báo ngắn quan trọng (hết phiên) | `<dialog role="alertdialog">` |
| Panel không chặn | không | click | thanh tìm, inspector, soạn thư | `<dialog popover="manual">` + `show()` |
| Popover / menu / hover card | không | click/hover | menu, chọn nhỏ, định nghĩa | `popover="auto"` (light-dismiss) |
| Toast | không | sự kiện | xác nhận kết quả | `popover="manual"` + `role=status` |
| Lightbox (ảnh/video) | có | click ảnh | xem ảnh lớn, gallery | `<dialog>` toàn màn |
| Bottom sheet | có/không | click | phone: lựa chọn, chi tiết | dialog neo đáy + kéo xuống đóng |
| Drawer / slide-over | có | click | giỏ hàng, bộ lọc, chi tiết | dialog neo cạnh |
| Slide-in góc | không | cuộn/thời gian | gợi ý nội dung, chat, newsletter | `popover="manual"` |
| Thanh nổi (sticky bar) | không | vào trang | free-ship, thông báo, đếm ngược thật | element trong luồng, không phủ |
| Cookie/consent | có thể | lần đầu | đồng ý cookie (GDPR/NĐ 13) | dialog không đóng bằng click ngoài |
| Exit-intent | có | chuột rời viewport (desktop) | giữ chân giỏ hàng, ưu đãi cuối | dialog; không có trên mobile thật |
| Teaser → popup | không → có | click | ưu đãi nhẹ nhàng (tab nhỏ cạnh màn hình) | nút neo + dialog |
| Full-screen takeover | có | — | gần như không bao giờ trên web | tránh |
| Spin-to-win / gamified | có | vào trang | TMĐT B2C khuyến mãi | cân nhắc kỹ — dễ thành dark pattern |

## Luật kỹ thuật — Chrome "Dialog" guide + hidde.blog
https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/dialog · https://hidde.blog/dialog-modal-popover-differences/
- Modal thật = phần còn lại **inert**. `<dialog>.showModal()` làm sẵn: không cần `role=dialog`, `aria-modal`, focus trap tự viết, hay bắt Esc.
- Dialog cần tên (`aria-labelledby`). Mở: focus vào hành động mặc định; với hành động phá huỷ → focus nút **an toàn** (Huỷ). Đóng: focus về trigger (trình duyệt tự làm).
- `closedby="any|closerequest|none"`; dùng sự kiện `cancel` để chặn mất dữ liệu chưa lưu.
- Không khoá cuộn bằng `overflow:hidden` trên body; dùng `overscroll-behavior: contain` cho dialog và `::backdrop`.
- `popover="auto"` tự đóng khi click ngoài và đóng popover khác; `manual` phải đóng chủ động. Top layer thoát `overflow:hidden`.
- Hỗ trợ popover: Chrome 116, Edge 115, Safari 17, Firefox 125.
- Ví dụ: Patagonia (consent dạng modal mờ nền), Google Docs (bảng chọn font light-dismiss), DuckDuckGo (popover cài đặt), GitHub (popout checkout repo).

## Đóng nhầm lớp phủ — NN/g "Accidental Overlay Dismissal"
https://www.nngroup.com/articles/accidental-overlay-dismissal/
- Ưu tiên trang riêng thay overlay khi nội dung dài; ưu tiên overlay **một phần** hơn toàn màn.
- **Không chồng overlay**. Luôn có nút đóng thấy rõ (kể cả bottom sheet).
- Nút Back của trình duyệt/hệ điều hành phải đóng overlay (như hoàn tác), không đá người dùng khỏi trang.
- Xấu: Walmart (X đóng cả chồng overlay, mất chỗ đang xem), Google Maps (vuốt xuống đóng nhiều sheet), Overstock (bấm ngoài mất lựa chọn). Tốt: Macy's (giỏ hàng overlay một phần), Best Buy (X rõ), Dillard's (Back đóng overlay), Revolve (dùng trang riêng).

## Popup marketing — Wisepops (38 loại) + Getsitecontrol
https://wisepops.com/blog/types-of-popups · https://getsitecontrol.com/blog/popup-design-examples/
- Phân loại theo định dạng (lightbox, slide-in, bar, full-screen) × kích hoạt (vào trang, cuộn, rời trang, click, hover) × mục tiêu.
- Thời điểm: chờ 5–15s hoặc cuộn ~50%; mobile ≥ 3s; **1 popup / phiên**; sau khi đóng ẩn ≥ 24h.
- Kích thước mobile ≤ ~30% chiều cao màn; nút X góc phải trên, vùng chạm ≥ 44px.
- 1 ô nhập chuyển đổi tốt nhất; nhiều bước (hỏi sở thích trước, rồi mới form) tốt hơn một bước.
- Popup do **người dùng bấm** (click trigger) chuyển đổi vượt trội (~37% theo Wisepops) so với tự bật (~3%) → ưu tiên teaser/nút.
- Đồng ý nhận tin: ô chưa tick sẵn + link chính sách quyền riêng tư; thu SĐT cần điều khoản.
- Ví dụ thật: Emma Sleep (welcome nhiều bước), Ben & Jerry's (promo nhỏ ở góc), reMarkable (popup gợi ý tài nguyên), Asphalte (khảo sát toàn màn), Attitude Hotels (popup video), OddBalls/Faguo (vòng quay).

## Kết luận đưa vào catalog
- Mỗi loại popup có entity riêng với **trigger, tần suất, cách đóng, HTML chuẩn**.
- `anti.popup-on-load` (bật popup che nội dung ngay khi vào), `anti.stacked-overlays`, `anti.fake-urgency` (đếm ngược giả).
