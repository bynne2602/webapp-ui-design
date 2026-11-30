# 13 · Công thức theo ngành (IND)

Mỗi ngành ghi: **người dùng cần gì**, **khung trang** (thứ tự section/màn chính), **màu** (hướng chung, không phải mã cố định — chọn bảng cụ thể ở `14-color-library.md`), **chữ**, **thành phần bắt buộc**, **tránh**. Hướng thiết kế (preset) xem `references/design-directions.md`. Site tham khảo ở cuối mỗi mục được chụp và đo trong bộ dữ liệu của dự án (`docs/dataset/`); học **cấu trúc**, không lấy logo, ảnh, câu chữ.

Quy ước chung cho mọi ngành: một CTA chính (VIS-05), không gradient/neon (COL-06, COL-07), số liệu có nguồn (CNT-04), đủ trạng thái (CMP-05).

## IND-01 · SaaS / phần mềm B2B (`saas`)
- **Người dùng cần:** hiểu sản phẩm làm gì trong 5 giây, thấy giao diện thật, biết giá, dùng thử không rủi ro.
- **Khung trang:** hero (giá trị cụ thể + ảnh chụp sản phẩm thật) → logo khách hàng thật → 3–4 việc sản phẩm giải quyết, mỗi việc kèm ảnh màn hình → tích hợp → bảng giá → bảo mật/tuân thủ → FAQ → CTA.
- **Màu:** nền trắng/xám rất nhạt, 1 màu nhấn bão hoà vừa (xanh dương, xanh lục, tím than), trung tính pha hue nhấn; dark mode tuỳ chọn.
- **Chữ:** 1 sans grotesk (Inter, Manrope, Be Vietnam Pro), tiêu đề 600–700, thang 1.25.
- **Bắt buộc:** ảnh chụp sản phẩm thật, bảng giá so sánh chi tiết, trang bảo mật, nút 'Đặt lịch demo' cho gói doanh nghiệp.
- **Tránh:** gradient tím–xanh, blob, 3 card icon giống nhau, 'Giải pháp toàn diện', số liệu tăng trưởng không nguồn.
- **Đo trên 16 site:** nền tối 4, gradient lớn (≥ 5% trang) 10.
- **Site tham khảo:** [linear.app](https://linear.app) · [stripe.com](https://stripe.com) · [notion.com](https://www.notion.com) · [vercel.com](https://vercel.com) · [figma.com](https://www.figma.com) · [framer.com](https://www.framer.com) · [loom.com](https://www.loom.com) · [intercom.com](https://www.intercom.com) · [attio.com](https://attio.com) · [resend.com](https://resend.com) · [posthog.com](https://posthog.com) · [supabase.com](https://supabase.com) · [clerk.com](https://clerk.com) · [cal.com](https://cal.com) · [base.vn](https://www.base.vn) (VN) · [misa.vn](https://misa.vn) (VN)
- **Học từ site thật:** Chip số liệu (pill đen + câu) làm bằng chứng xã hội gọn (base.vn) · Ảnh UI thật làm hero, mờ dần vào nền (linear.app) · Vạch ngắn ngăn tiêu đề và mô tả (misa.vn) · Câu tiêu đề + phần giải thích cùng cỡ chữ, khác màu (stripe.com).
- **Lỗi gặp trên site thật:** Từ khoá tiêu đề chữ gradient xanh-tím (base.vn) · Dải gradient lớn chiếm nửa màn (stripe.com).

## IND-02 · Fintech / ngân hàng / ví (`fintech`)
- **Người dùng cần:** tin cậy, an toàn, thấy rõ phí và lãi, thao tác tiền chính xác.
- **Khung trang:** app: số dư + hành động nhanh (chuyển, nạp, thanh toán) → giao dịch gần đây → ưu đãi; web: giá trị + phí rõ → tính năng bảo mật → hướng dẫn mở tài khoản → giấy phép/pháp lý.
- **Màu:** xanh dương/xanh lục đậm làm chủ, trung tính lạnh; tăng xanh, giảm đỏ theo quy ước VN (COL-11); không đỏ cho nút chính.
- **Chữ:** sans trung tính, số tabular-nums, số tiền lớn 600.
- **Bắt buộc:** định dạng tiền đúng (TYP-06), xác nhận trước khi chuyển (3.3.4), ẩn/hiện số dư, thông tin giấy phép, hotline.
- **Tránh:** neon/crypto aesthetic cho ngân hàng, animation đếm số dư, phí ẩn.
- **Đo trên 13 site:** nền tối 3, gradient lớn (≥ 5% trang) 3.
- **Site tham khảo:** [wise.com](https://wise.com) · [revolut.com](https://www.revolut.com) · [monzo.com](https://monzo.com) · [mercury.com](https://mercury.com) · [ramp.com](https://ramp.com) · [brex.com](https://www.brex.com) · [klarna.com](https://www.klarna.com) · [momo.vn](https://www.momo.vn) (VN) · [zalopay.vn](https://zalopay.vn) (VN) · [techcombank.com](https://techcombank.com) (VN) · [vpbank.com.vn](https://www.vpbank.com.vn) (VN) · [cake.vn](https://cake.vn) (VN) · [timo.vn](https://timo.vn) (VN)
- **Học từ site thật:** Tab tiện ích hàng ngang icon + nhãn 2 dòng (momo.vn) · Màu thương hiệu làm nền toàn trang, chữ rêu đậm đủ tương phản (wise.com) · Trang chủ là form tác vụ thật (nạp tiền) không cần banner (zalopay.vn) · Thẻ UI (số dư) đặt chồng lên ảnh người thật (revolut.com).
- **Lỗi gặp trên site thật:** Hộp QR nổi che nội dung (momo.vn) · Cổng chọn quốc gia chắn nội dung chính (klarna.com).

## IND-03 · Thương mại điện tử thời trang (`ecommerce-fashion`)
- **Người dùng cần:** xem sản phẩm đẹp và thật, chọn size đúng, đổi trả dễ.
- **Khung trang:** header (tìm kiếm, giỏ) → banner bộ sưu tập (ảnh thật) → danh mục → lưới sản phẩm (ảnh 3:4/4:5) → trang sản phẩm: gallery, size, bảng size, chính sách đổi trả, đánh giá có ảnh.
- **Màu:** gần như đơn sắc (đen/trắng/be), màu đến từ ảnh; nhấn rất ít; sale có thể đỏ.
- **Chữ:** serif display hoặc grotesk mảnh cho thương hiệu, sans cho UI; chữ hoa nhãn nhỏ có letter-spacing.
- **Bắt buộc:** ảnh cùng tỷ lệ, hover đổi ảnh thứ hai, bảng size, phí ship trước checkout, bộ lọc size/màu/giá.
- **Tránh:** popup giảm giá ngay khi vào, đếm ngược giả, ảnh stock.
- **Đo trên 7 site:** nền tối 1, gradient lớn (≥ 5% trang) 2.
- **Site tham khảo:** [everlane.com](https://www.everlane.com) · [allbirds.com](https://www.allbirds.com) · [gymshark.com](https://www.gymshark.com) · [ganni.com](https://www.ganni.com) · [routine.vn](https://routine.vn) (VN) · [coolmate.me](https://www.coolmate.me) (VN) · [patagonia.com](https://www.patagonia.com)
- **Học từ site thật:** Hàng danh mục bằng ảnh sản phẩm cắt nền + nhãn in hoa (routine.vn) · Tiện ích (search, account, bag) viết bằng chữ thay icon (everlane.com) · Mũi tên carousel vuông viền mảnh góc phải ảnh (coolmate.me) · Header nổi bo góc lồng trong khung hero, tạo cảm giác 'khay' (allbirds.com).
- **Lỗi gặp trên site thật:** Tooltip quảng cáo club nổi che header (coolmate.me) · Modal chọn quốc gia che giữa hero (allbirds.com).

## IND-04 · Sàn / bán lẻ tổng hợp (`ecommerce-general`)
- **Người dùng cần:** tìm nhanh, so giá, tin người bán, giao nhanh.
- **Khung trang:** tìm kiếm to ở đầu → danh mục → khuyến mãi → gợi ý cá nhân hoá → lưới sản phẩm dày (giá, giảm, đánh giá, nơi bán, thời gian giao).
- **Màu:** trắng + 1 màu thương hiệu mạnh (cam, đỏ, xanh) cho CTA và giá giảm; nền xám nhạt tách khối.
- **Chữ:** sans dày, giá đậm, tabular-nums.
- **Bắt buộc:** tìm kiếm không dấu, bộ lọc facet, so sánh, phí ship, đánh giá có số lượng thật.
- **Tránh:** quá nhiều banner tự chạy, badge đỏ khắp nơi.
- **Đo trên 9 site:** nền tối 1, gradient lớn (≥ 5% trang) 4.
- **Site tham khảo:** [ikea.com](https://www.ikea.com) · [tiki.vn](https://tiki.vn) (VN) · [lazada.vn](https://www.lazada.vn) (VN) · [thegioididong.com](https://www.thegioididong.com) (VN) · [cellphones.com.vn](https://cellphones.com.vn) (VN) · [fptshop.com.vn](https://fptshop.com.vn) (VN) · [bachhoaxanh.com](https://www.bachhoaxanh.com) (VN) · [hasaki.vn](https://hasaki.vn) (VN) · [target.com](https://www.target.com)
- **Học từ site thật:** Dải cam kết (hàng thật, hoàn tiền, đổi trả) ngay dưới header (tiki.vn) · Khối màu thương hiệu đặc làm CTA lớn cạnh ảnh (ikea.com) · Cột QR tải app cạnh banner chính (lazada.vn) · Tab bar đáy 5 mục trên phone (cellphones.com.vn).
- **Lỗi gặp trên site thật:** Phone không responsive (tiki.vn) · Phone hiển thị bản desktop thu nhỏ, không responsive (lazada.vn).

## IND-05 · Nhà hàng / đồ uống (`food-beverage`)
- **Người dùng cần:** xem món và giá, giờ mở cửa, địa chỉ, đặt bàn/đặt giao.
- **Khung trang:** ảnh món thật lớn → giờ + địa chỉ + nút đặt → thực đơn có giá → không gian → bản đồ chi nhánh → đặt bàn.
- **Màu:** ấm (kem, nâu, đỏ gạch, xanh rêu) hoặc theo nhận diện; ảnh món là màu chính.
- **Chữ:** serif hoặc display có cá tính cho tiêu đề, sans dễ đọc cho thực đơn.
- **Bắt buộc:** thực đơn HTML (không PDF), giờ mở cửa, bản đồ, gọi điện 1 chạm, đặt bàn.
- **Tránh:** thực đơn chỉ là ảnh, nhạc tự phát, intro animation.
- **Đo trên 14 site:** nền tối 2, gradient lớn (≥ 5% trang) 2.
- **Site tham khảo:** [sweetgreen.com](https://www.sweetgreen.com) · [shakeshack.com](https://shakeshack.com) · [chipotle.com](https://www.chipotle.com) · [bluebottlecoffee.com](https://bluebottlecoffee.com) · [starbucks.com](https://www.starbucks.com) · [highlandscoffee.com.vn](https://www.highlandscoffee.com.vn) (VN) · [phuclong.com.vn](https://phuclong.com.vn) (VN) · [thecoffeehouse.com](https://thecoffeehouse.com) (VN) · [pizza4ps.com](https://pizza4ps.com) (VN) · [kfcvietnam.com.vn](https://kfcvietnam.com.vn) (VN) · [dominos.com](https://www.dominos.com) · [oatly.com](https://www.oatly.com) · [saffysla.com](https://saffysla.com) · [elizabethsrestaurantnola.com](https://elizabethsrestaurantnola.com)
- **Học từ site thật:** Logo giữa, menu chia 2 bên đối xứng (highlandscoffee.com.vn) · Ảnh cận cảnh thực phẩm chiếm toàn màn (sweetgreen.com) · Chọn phương thức nhận hàng ngay header (phuclong.com.vn) · Nút 'đặt lại' (reorder) cho khách quen ngay header (shakeshack.com).
- **Lỗi gặp trên site thật:** Nút giỏ + Zalo nổi chồng nhau (phuclong.com.vn) · Điều khoản chữ rất nhỏ trên ảnh (chipotle.com).

## IND-06 · Du lịch / khách sạn / vé (`travel`)
- **Người dùng cần:** tìm theo ngày và số người, thấy giá tổng thật, ảnh phòng thật, chính sách huỷ.
- **Khung trang:** ô tìm kiếm (điểm đến, ngày, khách) ngay hero → kết quả có bộ lọc + bản đồ → chi tiết: gallery, tiện nghi, giá tổng, chính sách huỷ, đánh giá → đặt.
- **Màu:** trắng + 1 màu nhấn; khách sạn cao cấp: trung tính ấm, ít màu, ảnh lớn.
- **Chữ:** khách sạn cao cấp: serif display; đặt vé: sans rõ, số to.
- **Bắt buộc:** date range picker, giá tổng gồm thuế phí, chính sách huỷ rõ, ảnh thật.
- **Tránh:** 'chỉ còn 1 phòng' giả, phí lộ ở bước cuối.
- **Đo trên 10 site:** nền tối 2, gradient lớn (≥ 5% trang) 5.
- **Site tham khảo:** [airbnb.com](https://www.airbnb.com) · [booking.com](https://www.booking.com) · [aman.com](https://www.aman.com) · [acehotel.com](https://acehotel.com) · [thehoxton.com](https://thehoxton.com) · [vietjetair.com](https://www.vietjetair.com) (VN) · [vietnamairlines.com](https://www.vietnamairlines.com) (VN) · [vinpearl.com](https://vinpearl.com) (VN) · [mytour.vn](https://mytour.vn) (VN) · [refineryhotelnewyork.com](https://www.refineryhotelnewyork.com)
- **Học từ site thật:** Tiền tệ + ngôn ngữ hiển thị sẵn trên header (vietjetair.com) · Search bar chia ô có nhãn+placeholder, nút submit tròn màu nhấn ở cuối (airbnb.com) · Widget đặt vé: mã sân bay lớn + chip tên thành phố + nút đảo chiều (vietnamairlines.com) · Thanh tìm kiếm viền vàng dày nổi bật như 'khung' hành động chính (booking.com).
- **Lỗi gặp trên site thật:** Thông tin đường bay/giá nằm trong ảnh (vietjetair.com) · Hai modal đăng nhập chồng lên nhau che hero (booking.com).

## IND-07 · Y tế / phòng khám / nhà thuốc (`healthcare`)
- **Người dùng cần:** đặt lịch dễ, biết bác sĩ, giá, giờ, đường đi; thông tin đáng tin.
- **Khung trang:** đặt lịch/tìm bác sĩ ở đầu → chuyên khoa → bác sĩ (ảnh, bằng cấp) → bảng giá → địa chỉ, giờ → bài viết có người duyệt chuyên môn.
- **Màu:** xanh dương/xanh ngọc nhạt, trắng, trung tính; tránh đỏ làm chủ đạo; contrast cao vì người dùng lớn tuổi.
- **Chữ:** sans dễ đọc, body ≥ 17px, line-height thoáng.
- **Bắt buộc:** đặt lịch theo khung giờ trống, hotline, thông tin bác sĩ, bảo mật dữ liệu sức khoẻ.
- **Tránh:** ảnh stock bác sĩ cười, chữ nhỏ, hứa hẹn chữa khỏi.
- **Đo trên 7 site:** nền tối 0, gradient lớn (≥ 5% trang) 4.
- **Site tham khảo:** [headspace.com](https://www.headspace.com) · [vinmec.com](https://www.vinmec.com) (VN) · [nhathuoclongchau.com.vn](https://nhathuoclongchau.com.vn) (VN) · [pharmacity.vn](https://www.pharmacity.vn) (VN) · [hellobacsi.com](https://hellobacsi.com) (VN) · [medlatec.vn](https://medlatec.vn) (VN) · [oscarhealth.com](https://www.oscarhealth.com)
- **Học từ site thật:** Thẻ 3 tác vụ chính (gọi, đặt lịch, tìm bác sĩ) chồng lên banner (vinmec.com) · Minh hoạ nhân vật đơn giản mang biểu cảm thương hiệu (headspace.com) · Ô search có nút mic + quét ảnh đơn thuốc (nhathuoclongchau.com.vn) · Badge số lượng nhỏ trên link (ví dụ số việc đang tuyển) (oscarhealth.com).
- **Lỗi gặp trên site thật:** Khiên 3D phát sáng trong banner (vinmec.com) · Mascot 3D chiếm mép trái (nhathuoclongchau.com.vn).

## IND-08 · Giáo dục / khoá học (`education`)
- **Người dùng cần:** biết học gì, ai dạy, học phí, lịch, kết quả đầu ra thật.
- **Khung trang:** giá trị khoá học → lộ trình/giáo trình → giảng viên → lịch khai giảng + học phí → cảm nhận học viên có nguồn → đăng ký/tư vấn.
- **Màu:** 1 màu chủ (xanh, cam, xanh lá), nền sáng; trẻ em có thể nhiều màu nhưng ≤ 3 màu bão hoà.
- **Chữ:** sans thân thiện, tiêu đề đậm.
- **Bắt buộc:** giáo trình mở rộng được, lịch khai giảng, học phí rõ, form tư vấn ngắn.
- **Tránh:** cam kết đầu ra không chứng minh, countdown tuyển sinh giả.
- **Đo trên 11 site:** nền tối 1, gradient lớn (≥ 5% trang) 6.
- **Site tham khảo:** [duolingo.com](https://www.duolingo.com) · [coursera.org](https://www.coursera.org) · [khanacademy.org](https://www.khanacademy.org) · [masterclass.com](https://www.masterclass.com) · [brilliant.org](https://brilliant.org) · [edx.org](https://www.edx.org) · [hocmai.vn](https://hocmai.vn) (VN) · [elsaspeak.com](https://elsaspeak.com) · [prep.vn](https://prep.vn) (VN) · [fpt.edu.vn](https://www.fpt.edu.vn) (VN) · [rmit.edu.vn](https://www.rmit.edu.vn) (VN)
- **Học từ site thật:** Ảnh đen trắng với viền màu dưới phân biệt từng đơn vị (fpt.edu.vn) · Nút 3D có viền đáy đậm (nút ấn được), chính/phụ xếp dọc (duolingo.com) · Ô search lớn 'bạn tìm gì' + chip lối tắt phổ biến (rmit.edu.vn) · Tab chuyển đối tượng ở thanh trên cùng (coursera.org).
- **Lỗi gặp trên site thật:** Nền xám tối + chữ nhỏ in hoa khó đọc (fpt.edu.vn) · Banner quảng cáo chữ to trong ảnh (coursera.org).

## IND-09 · Bất động sản (`real-estate`)
- **Người dùng cần:** tìm theo khu vực, giá, diện tích; xem ảnh/bản đồ; liên hệ nhanh.
- **Khung trang:** tìm kiếm (khu vực, loại, giá) → kết quả danh sách + bản đồ → chi tiết: ảnh, giá, diện tích, pháp lý, vị trí, tiện ích quanh → liên hệ môi giới.
- **Màu:** trung tính sang (trắng, xám ấm, xanh đậm/đen), ảnh là trọng tâm.
- **Chữ:** serif hoặc grotesk sang cho dự án cao cấp; sans cho trang tìm kiếm.
- **Bắt buộc:** bộ lọc giá/diện tích, bản đồ, thông tin pháp lý, giá/m², nút gọi/Zalo.
- **Tránh:** ảnh phối cảnh trình bày như ảnh thật, giá 'liên hệ' cho mọi tin.
- **Đo trên 5 site:** nền tối 1, gradient lớn (≥ 5% trang) 3.
- **Site tham khảo:** [compass.com](https://www.compass.com) · [rightmove.co.uk](https://www.rightmove.co.uk) · [batdongsan.com.vn](https://batdongsan.com.vn) (VN) · [chotot.com](https://www.chotot.com) (VN) · [opendoor.com](https://www.opendoor.com)
- **Học từ site thật:** Khối search có tab loại giao dịch ngay trên ô nhập (batdongsan.com.vn) · Tab loại giao dịch dính liền ô search (compass.com) · Tab bar đáy với nút đăng tin nổi ở giữa (chotot.com) · Hero = một ô nhập địa chỉ để nhận báo giá (opendoor.com).
- **Lỗi gặp trên site thật:** Sticker quảng cáo app nổi đè nội dung (chotot.com).

## IND-10 · Ô tô / xe máy (`automotive`)
- **Người dùng cần:** xem mẫu xe và màu thật, cấu hình, giá lăn bánh, đặt lái thử, tìm đại lý.
- **Khung trang:** mẫu xe (ảnh/video lớn) → dòng xe → cấu hình (màu, phiên bản) với giá cập nhật → thông số → đặt lái thử → đại lý.
- **Màu:** trung tính tối hoặc sáng, màu đến từ xe; nhấn tiết chế.
- **Chữ:** grotesk rộng/đậm cho tên xe, sans cho thông số.
- **Bắt buộc:** bộ cấu hình có giá trực tiếp, so sánh phiên bản, ước tính trả góp, đặt lái thử.
- **Tránh:** video nền tự phát có tiếng, scroll-jacking.
- **Đo trên 7 site:** nền tối 2, gradient lớn (≥ 5% trang) 4.
- **Site tham khảo:** [polestar.com](https://www.polestar.com) · [rivian.com](https://rivian.com) · [vinfastauto.com](https://vinfastauto.com) (VN) · [porsche.com](https://www.porsche.com) · [toyota.com.vn](https://www.toyota.com.vn) (VN) · [honda.com.vn](https://www.honda.com.vn) (VN) · [lucidmotors.com](https://lucidmotors.com)
- **Học từ site thật:** Segment toggle cá nhân/dịch vụ + tab mẫu xe ngay dưới hero (vinfastauto.com) · Header nổi bo góc trong lề, tách khỏi ảnh (rivian.com) · Tab loại xe + danh sách xe có giá và nhãn khuyến mãi (toyota.com.vn) · Nút trắng rộng, chữ in hoa nhỏ giãn, sang (lucidmotors.com).
- **Lỗi gặp trên site thật:** Tagline nằm trong ảnh (vinfastauto.com) · Banner chữ trong ảnh bị cắt bởi carousel peek (toyota.com.vn).

## IND-11 · Logistics / vận chuyển (`logistics`)
- **Người dùng cần:** tra vận đơn ngay, báo giá nhanh, biết thời gian giao.
- **Khung trang:** ô tra vận đơn ở hero → báo giá nhanh → dịch vụ → mạng lưới/bưu cục → doanh nghiệp/API.
- **Màu:** 1 màu thương hiệu mạnh (cam, đỏ, vàng, xanh) + trung tính; trạng thái theo màu chuẩn có icon.
- **Chữ:** sans dày, mã vận đơn mono hoặc tabular.
- **Bắt buộc:** tra nhiều mã, timeline trạng thái, tính cước, tìm bưu cục.
- **Tránh:** hero chỉ có ảnh xe tải và khẩu hiệu.
- **Đo trên 8 site:** nền tối 0, gradient lớn (≥ 5% trang) 5.
- **Site tham khảo:** [flexport.com](https://www.flexport.com) · [maersk.com](https://www.maersk.com) · [ghn.vn](https://ghn.vn) (VN) · [ghtk.vn](https://ghtk.vn) (VN) · [ahamove.com](https://www.ahamove.com) (VN) · [viettelpost.com.vn](https://viettelpost.com.vn) (VN) · [goshippo.com](https://goshippo.com) · [easypost.com](https://www.easypost.com)
- **Học từ site thật:** Ô tra mã vận đơn đặt ngay header (ghn.vn) · Mono in hoa cho nav và nút tạo chất kỹ thuật/vận hành (flexport.com) · Ảnh thật cơ sở vận hành thay minh hoạ (ghtk.vn) · Thẻ công cụ có tab (tracking/lịch) chồng lên đáy hero (maersk.com).
- **Lỗi gặp trên site thật:** Popup xin quyền thông báo ngay lúc vào (ghn.vn) · Tiêu đề chữ gradient xanh-tím (easypost.com).

## IND-12 · Luật / tư vấn (`legal`)
- **Người dùng cần:** biết luật sư xử lý được vụ của mình không, phí ra sao, liên hệ kín đáo.
- **Khung trang:** lĩnh vực hành nghề → luật sư (kinh nghiệm thật) → cách làm việc và phí → vụ việc tiêu biểu (ẩn danh) → liên hệ bảo mật.
- **Màu:** xanh navy, xám, kem, nhấn đồng/đỏ đô tiết chế.
- **Chữ:** serif tiêu đề, sans nội dung.
- **Bắt buộc:** phí minh bạch, form mô tả vụ việc có cam kết bảo mật, chứng chỉ hành nghề.
- **Tránh:** ảnh búa/cán cân stock, cam kết thắng kiện.
- **Đo trên 6 site:** nền tối 1, gradient lớn (≥ 5% trang) 3.
- **Site tham khảo:** [clio.com](https://www.clio.com) · [legalzoom.com](https://www.legalzoom.com) · [rocketlawyer.com](https://www.rocketlawyer.com) · [luatvietnam.vn](https://luatvietnam.vn) (VN) · [thuvienphapluat.vn](https://thuvienphapluat.vn) (VN) · [macfarlanes.com](https://www.macfarlanes.com)
- **Học từ site thật:** Bảng văn bản có cột ngày ban hành/hiệu lực/cập nhật (luatvietnam.vn) · Tiêu đề weight mảnh cỡ rất lớn tạo sang trọng cho ngành pháp lý (clio.com) · Mỗi văn bản kèm ngày ban hành/hiệu lực/tình trạng/cập nhật dạng cột (thuvienphapluat.vn) · Nhiều nút CTA theo loại nhu cầu ngay hero (lập doanh nghiệp, di chúc...) (legalzoom.com).
- **Lỗi gặp trên site thật:** Header phone vỡ chữ chồng nhau (luatvietnam.vn) · Mật độ cực cao, nhiều quảng cáo xen (thuvienphapluat.vn).

## IND-13 · Phi lợi nhuận / từ thiện (`nonprofit`)
- **Người dùng cần:** tin tiền đi đúng chỗ, ủng hộ nhanh, thấy tác động thật.
- **Khung trang:** câu chuyện cụ thể + nút ủng hộ → số tiền gợi ý gắn với tác động → báo cáo tài chính → dự án → cách khác để giúp.
- **Màu:** 1 màu ấm thân thiện + trung tính; ảnh thật của người hưởng lợi (có đồng ý).
- **Chữ:** sans thân thiện hoặc serif nhân văn.
- **Bắt buộc:** ủng hộ một lần/hằng tháng, số tiền gợi ý, báo cáo minh bạch, biên lai.
- **Tránh:** ảnh gây sốc khai thác cảm xúc, số người được giúp không nguồn.
- **Đo trên 7 site:** nền tối 1, gradient lớn (≥ 5% trang) 3.
- **Site tham khảo:** [charitywater.org](https://www.charitywater.org) · [worldwildlife.org](https://www.worldwildlife.org) · [unicef.org](https://www.unicef.org) · [givedirectly.org](https://www.givedirectly.org) · [msf.org](https://www.msf.org) · [operationsmile.org](https://www.operationsmile.org) · [habitat.org](https://www.habitat.org)
- **Học từ site thật:** Form quyên góp chọn số tiền có sẵn đặt ngay hero (charitywater.org) · Lưới chọn số tiền có giá trị mặc định nổi bật (worldwildlife.org) · Chữ đặt trên dải nền đen (highlight) giúp đọc trên mọi ảnh (unicef.org) · Thẻ quyên góp nhúng ngay hero, số tiền mặc định được chọn (givedirectly.org).
- **Lỗi gặp trên site thật:** Khối chiến dịch đẩy header xuống dưới màn đầu (worldwildlife.org) · Thông báo 'ai đó vừa quyên góp' nổi góc (áp lực xã hội) (operationsmile.org).

## IND-14 · Thể hình / thể thao (`fitness`)
- **Người dùng cần:** lịch lớp, giá gói, địa điểm, buổi thử.
- **Khung trang:** giá trị + buổi thử → lịch lớp (lọc theo cơ sở, giờ) → gói giá → huấn luyện viên → cơ sở.
- **Màu:** tối hoặc sáng với 1 nhấn năng lượng (đỏ, cam, xanh lá) bão hoà vừa — không neon lime phát sáng.
- **Chữ:** grotesk đậm/condensed cho tiêu đề, sans cho lịch.
- **Bắt buộc:** lịch lớp đặt chỗ được, giá gói rõ, bản đồ cơ sở.
- **Tránh:** neon + glow, ảnh body stock.
- **Đo trên 6 site:** nền tối 2, gradient lớn (≥ 5% trang) 2.
- **Site tham khảo:** [equinox.com](https://www.equinox.com) · [onepeloton.com](https://www.onepeloton.com) · [strava.com](https://www.strava.com) · [classpass.com](https://classpass.com) · [barrys.com](https://www.barrys.com) · [f45training.com](https://f45training.com)
- **Học từ site thật:** Bảng màu đơn sắc + ảnh đen trắng tạo cao cấp (equinox.com) · Đăng ký 3 lựa chọn ngay hero, kẹp giữa 2 ảnh (strava.com) · Tường ảnh masonry nhiều hoạt động thể hiện độ rộng dịch vụ (classpass.com) · Tìm studio theo vị trí đặt ngay hero cạnh tiêu đề (barrys.com).
- **Lỗi gặp trên site thật:** Đoạn mô tả dài trắng đè ảnh (f45training.com).

## IND-15 · Dịch vụ công (`government`)
- **Người dùng cần:** làm xong thủ tục, biết cần chuẩn bị gì, mất bao lâu, theo dõi hồ sơ.
- **Khung trang:** tìm thủ tục → trang thủ tục: điều kiện, giấy tờ, thời gian, phí → nộp trực tuyến từng bước → tra cứu hồ sơ.
- **Màu:** trung tính, 1 màu xanh/đỏ quốc gia tiết chế, contrast rất cao.
- **Chữ:** sans rõ, body lớn (18–19px).
- **Bắt buộc:** một việc mỗi trang, tóm tắt lỗi, kiểm tra trước khi nộp, mã hồ sơ, hỗ trợ không cần JS.
- **Tránh:** banner tự chạy, PDF thay cho form, thuật ngữ khó.
- **Đo trên 8 site:** nền tối 0, gradient lớn (≥ 5% trang) 0.
- **Site tham khảo:** [gov.uk](https://www.gov.uk) · [usa.gov](https://www.usa.gov) · [login.gov](https://login.gov) · [digital.gov](https://digital.gov) · [dichvucong.gov.vn](https://dichvucong.gov.vn) (VN) · [canada.ca/en.html](https://www.canada.ca/en.html) · [gov.sg](https://www.gov.sg) · [australia.gov.au](https://www.australia.gov.au)
- **Học từ site thật:** Tách 2 đối tượng Công dân / Doanh nghiệp, mỗi bên theo sự kiện đời sống (dichvucong.gov.vn) · Ô search có nhãn hiển thị thật, nút search vuông liền khối (gov.uk) · Thẻ 'Tôi muốn...' liệt kê tác vụ phổ biến ngay hero (usa.gov) · Phân 3 nhóm người dùng với icon + mô tả + link mũi tên (login.gov).
- **Lỗi gặp trên site thật:** Hoa văn nền + ảnh trang trí giảm độ đọc (dichvucong.gov.vn) · Nhiều banner thông báo xếp chồng đẩy nội dung xuống (gov.sg).

## IND-16 · Báo / tạp chí / nội dung (`media`)
- **Người dùng cần:** đọc nhanh tin chính, đọc bài thoải mái, tìm chủ đề.
- **Khung trang:** tin chính lớn → các mục chuyên đề → mới nhất → bài: tiêu đề, sapo, tác giả + ngày, nội dung 65ch, liên quan.
- **Màu:** trắng/kem, chữ đen, 1 màu nhận diện cho chuyên mục/nhãn.
- **Chữ:** serif cho tiêu đề và/hoặc nội dung, thang chữ rộng, đọc lâu.
- **Bắt buộc:** độ dài dòng chuẩn, ngày đăng/cập nhật, tác giả, tìm kiếm, chế độ đọc tối.
- **Tránh:** quảng cáo chèn giữa đoạn làm nhảy layout, autoplay video.
- **Đo trên 8 site:** nền tối 0, gradient lớn (≥ 5% trang) 3.
- **Site tham khảo:** [theguardian.com](https://www.theguardian.com) · [theverge.com](https://www.theverge.com) · [vnexpress.net](https://vnexpress.net) (VN) · [tuoitre.vn](https://tuoitre.vn) (VN) · [thanhnien.vn](https://thanhnien.vn) (VN) · [znews.vn](https://znews.vn) (VN) · [kenh14.vn](https://kenh14.vn) (VN) · [substack.com](https://substack.com)
- **Học từ site thật:** Nền trắng gọn, phân cách bằng đường kẻ mảnh, ít trang trí (vnexpress.net) · Wordmark dọc khổng lồ làm điểm nhận diện (theverge.com) · Cột ý kiến có avatar tác giả (tuoitre.vn) · Thẻ bài viết thật xếp tầng minh hoạ sản phẩm (substack.com).
- **Lỗi gặp trên site thật:** Ảnh tải chậm để lại khung xám trống (vnexpress.net) · Khung quảng cáo trống đẩy nội dung xuống (theverge.com).

## IND-17 · Giải trí / phim / nhạc (`entertainment`)
- **Người dùng cần:** tìm nội dung để xem/nghe ngay, tiếp tục cái đang dở.
- **Khung trang:** tiếp tục xem → nổi bật → hàng ngang theo thể loại → chi tiết: trailer, tập, diễn viên.
- **Màu:** nền tối là quy ước; màu từ poster; nhấn 1 màu thương hiệu.
- **Chữ:** sans đậm, tiêu đề lớn trên ảnh có scrim.
- **Bắt buộc:** hàng cuộn ngang có điều khiển, tiếp tục xem, tìm kiếm, phụ đề.
- **Tránh:** autoplay có tiếng, chữ trên ảnh không scrim.
- **Đo trên 7 site:** nền tối 5, gradient lớn (≥ 5% trang) 2.
- **Site tham khảo:** [spotify.com](https://www.spotify.com) · [a24films.com](https://a24films.com) · [letterboxd.com](https://letterboxd.com) · [twitch.tv](https://www.twitch.tv) · [zingmp3.vn](https://zingmp3.vn) (VN) · [fptplay.vn](https://fptplay.vn) (VN) · [galaxycine.vn](https://www.galaxycine.vn) (VN)
- **Học từ site thật:** Thanh đặt vé nhanh dạng bước đánh số chồng lên đáy banner (galaxycine.vn) · Tiêu đề display cực lớn cắt ngang ảnh, tạo tính biên tập mạnh (a24films.com) · Ảnh backdrop fade vào màu nền, liền mạch (letterboxd.com) · Sidebar kênh với chấm đỏ + số người xem (twitch.tv).
- **Lỗi gặp trên site thật:** Banner chứa quá nhiều chữ và giải thưởng nhỏ (galaxycine.vn) · Banner quảng cáo nâng cấp chen dưới hero (letterboxd.com).

## IND-18 · Công cụ năng suất (`productivity`)
- **Người dùng cần:** vào việc ngay, thao tác nhanh, không mất dữ liệu.
- **Khung trang:** app: sidebar (không gian, mục) → khu làm việc → panel chi tiết; marketing: demo tương tác/ảnh thật → use case → tích hợp → giá.
- **Màu:** trung tính rất nhẹ, 1 nhấn; mật độ vừa–dày.
- **Chữ:** sans hệ thống/Inter, 14–15px cho app dày.
- **Bắt buộc:** phím tắt, ⌘K, hoàn tác, tự lưu có trạng thái, đồng bộ offline.
- **Tránh:** onboarding dài trước khi cho dùng.
- **Đo trên 11 site:** nền tối 2, gradient lớn (≥ 5% trang) 6.
- **Site tham khảo:** [github.com](https://github.com) · [about.gitlab.com](https://about.gitlab.com) · [todoist.com](https://www.todoist.com) · [superhuman.com](https://superhuman.com) · [arc.net](https://arc.net) · [obsidian.md](https://obsidian.md) · [craft.do](https://www.craft.do) · [miro.com](https://miro.com) · [airtable.com](https://www.airtable.com) · [clickup.com](https://clickup.com) · [asana.com](https://asana.com)
- **Học từ site thật:** Đổi màu nửa sau tiêu đề thay vì gradient (github.com) · Lưới đường kẻ mảnh trên nền tối gợi cảm giác kỹ thuật mà không cần hình (about.gitlab.com) · Trích dẫn báo chí serif nghiêng + logo bên dưới làm bằng chứng (todoist.com) · Panel UI tính năng đặt quanh ảnh người như đang dùng (superhuman.com).
- **Lỗi gặp trên site thật:** Nút CTA chính dùng gradient cam-tím trên nền tối, contrast chữ thấp (about.gitlab.com).

## IND-19 · Agency / studio (`agency`)
- **Người dùng cần:** xem dự án thật, cách làm, liên hệ.
- **Khung trang:** dự án nổi bật (ảnh lớn) → danh sách dự án → dịch vụ → đội ngũ → liên hệ.
- **Màu:** tối giản, đen/trắng, để tác phẩm là màu.
- **Chữ:** display có cá tính, có thể cỡ rất lớn; thang chữ rộng.
- **Bắt buộc:** case study có vấn đề → cách làm → kết quả thật.
- **Tránh:** con trỏ tuỳ chỉnh, scroll-jacking, loading intro dài.
- **Đo trên 7 site:** nền tối 3, gradient lớn (≥ 5% trang) 0.
- **Site tham khảo:** [pentagram.com](https://www.pentagram.com) · [instrument.com](https://www.instrument.com) · [basicagency.com](https://www.basicagency.com) · [wearecollins.com](https://www.wearecollins.com) · [dogstudio.co](https://dogstudio.co) · [metalab.com](https://www.metalab.com) · [ragged-edge.com](https://www.ragged-edge.com)
- **Học từ site thật:** Câu bộ lọc dạng câu văn có dropdown (thiết kế [loại] cho [ngành]) (pentagram.com) · Wordmark kéo full-width làm header (instrument.com) · Nút tròn trắng ở trung tâm làm điểm vào showreel duy nhất (basicagency.com) · Khoảng trắng cực lớn, một câu serif duy nhất làm tuyên bố (wearecollins.com).
- **Lỗi gặp trên site thật:** Màn đầu không nói agency làm gì (basicagency.com) · Không có điều hướng màn đầu (metalab.com).

## IND-20 · Làm đẹp / mỹ phẩm / spa (`beauty`)
- **Người dùng cần:** xem sản phẩm/dịch vụ phù hợp loại da, thành phần, đặt lịch/mua.
- **Khung trang:** sản phẩm/dịch vụ nổi bật → theo nhu cầu (loại da) → thành phần → đánh giá có ảnh → đặt lịch/mua.
- **Màu:** pastel hoặc trung tính ấm, ảnh sạch; nhấn mềm.
- **Chữ:** serif thanh lịch hoặc sans mềm.
- **Bắt buộc:** thành phần, hướng dẫn dùng, đặt lịch spa theo giờ trống.
- **Tránh:** trước–sau chỉnh ảnh, hứa hẹn y khoa.
- **Đo trên 7 site:** nền tối 2, gradient lớn (≥ 5% trang) 1.
- **Site tham khảo:** [aesop.com](https://www.aesop.com) · [glossier.com](https://www.glossier.com) · [fentybeauty.com](https://fentybeauty.com) · [theordinary.com](https://theordinary.com) · [cocoonvietnam.com](https://cocoonvietnam.com) (VN) · [rarebeauty.com](https://www.rarebeauty.com) · [innisfree.com](https://www.innisfree.com)
- **Học từ site thật:** Hero split ảnh | khối màu đồng tông sản phẩm (cocoonvietnam.com) · Bảng màu kem–nâu trầm tạo cảm giác cao cấp, không cần màu nhấn (aesop.com) · Chỉ 2 màu, typography khổng lồ làm hình ảnh (glossier.com) · Doodle nét tay đen quanh sản phẩm thêm cá tính (fentybeauty.com).

## IND-21 · Nội thất / gia dụng (`home-furniture`)
- **Người dùng cần:** thấy sản phẩm trong không gian thật, kích thước, chất liệu, giao lắp.
- **Khung trang:** bộ sưu tập theo phòng → lưới sản phẩm → chi tiết: ảnh trong không gian, kích thước, chất liệu, màu, giao lắp → showroom.
- **Màu:** trung tính ấm (be, gỗ, xanh rêu), ảnh là chủ đạo.
- **Chữ:** serif hoặc grotesk mềm.
- **Bắt buộc:** kích thước rõ, mẫu vải/màu, phí giao lắp, showroom.
- **Tránh:** ảnh render như ảnh thật.
- **Đo trên 5 site:** nền tối 0, gradient lớn (≥ 5% trang) 2.
- **Site tham khảo:** [hay.com](https://www.hay.com) · [article.com](https://www.article.com) · [burrow.com](https://burrow.com) · [nhaxinh.com](https://nhaxinh.com) (VN) · [vitra.com](https://www.vitra.com)
- **Học từ site thật:** Nét vẽ line art sản phẩm làm trang trí nền banner (nhaxinh.com) · Ảnh flat-lay sản phẩm trên nền màu/họa tiết đặc thay ảnh phòng (hay.com) · Search bar full-width trên phone đặt ngay dưới header (article.com).

## IND-22 · Viễn thông / tiện ích (`telecom-utility`)
- **Người dùng cần:** chọn gói, nạp tiền/thanh toán, tra cứu, hỗ trợ.
- **Khung trang:** tác vụ nhanh (nạp, thanh toán, tra cứu) → gói cước so sánh → ưu đãi → hỗ trợ.
- **Màu:** 1 màu thương hiệu + trung tính, bảng gói rõ.
- **Chữ:** sans dày, số to.
- **Bắt buộc:** so sánh gói dạng bảng, thanh toán nhanh, tra cứu hoá đơn.
- **Tránh:** quá nhiều banner, điều khoản ẩn.
- **Đo trên 3 site:** nền tối 1, gradient lớn (≥ 5% trang) 0.
- **Site tham khảo:** [viettel.vn](https://viettel.vn) (VN) · [fpt.vn](https://fpt.vn) (VN) · [octopus.energy](https://octopus.energy)
- **Học từ site thật:** Hàng thẻ tác vụ nhanh có icon ngay dưới banner (viettel.vn) · Báo giá chỉ cần 1 trường (mã bưu điện) ngay hero (octopus.energy) · Tách khách hàng cá nhân/doanh nghiệp từ thanh trên cùng (fpt.vn).
- **Lỗi gặp trên site thật:** Banner chữ trong ảnh (viettel.vn) · Chữ chạy marquee (fpt.vn).

## IND-23 · Phần cứng / thiết bị (`hardware`)
- **Người dùng cần:** xem sản phẩm chi tiết, thông số, so sánh, mua.
- **Khung trang:** sản phẩm (ảnh lớn) → tính năng có ảnh cận → thông số → so sánh dòng → mua/nơi bán.
- **Màu:** trung tính sáng/tối, màu từ sản phẩm.
- **Chữ:** grotesk sạch, thang lớn cho tiêu đề.
- **Bắt buộc:** bảng thông số, so sánh, hỗ trợ/bảo hành.
- **Tránh:** scroll animation nặng che thông tin.
- **Đo trên 5 site:** nền tối 2, gradient lớn (≥ 5% trang) 2.
- **Site tham khảo:** [apple.com](https://www.apple.com) · [nothing.tech](https://nothing.tech) · [teenage.engineering](https://teenage.engineering) · [dyson.com](https://www.dyson.com) · [bose.com](https://www.bose.com)
- **Học từ site thật:** Mỗi section là một 'tấm' full-width, nội dung căn giữa, 1–2 nút pill nhỏ (apple.com) · Nav dạng 'catalogue' có icon và mô tả con (teenage.engineering) · Tiêu đề nhỏ mảnh để ảnh sản phẩm chi tiết lên tiếng (dyson.com) · Sản phẩm chụp lặp nhiều góc trên nền màu đồng nhất (bose.com).
- **Lỗi gặp trên site thật:** Họa tiết confetti trang trí dày quanh hero theo mùa (apple.com) · Hai thanh thông báo xếp chồng đầu trang (dyson.com).

## IND-24 · Sản phẩm AI (`ai`)
- **Người dùng cần:** hiểu làm được gì cụ thể, thấy ví dụ thật, biết giới hạn và dữ liệu.
- **Khung trang:** giá trị cụ thể + demo thật → use case có ví dụ đầu vào/đầu ra → bảo mật dữ liệu → giá → tài liệu.
- **Màu:** trung tính, 1 nhấn; tránh tím–xanh gradient mặc định.
- **Chữ:** sans hoặc serif có chủ ý, mono cho ví dụ.
- **Bắt buộc:** ví dụ thật, giới hạn, chính sách dữ liệu.
- **Tránh:** 'magic', sparkle emoji, gradient tím, mesh, số liệu không nguồn.
- **Đo trên 5 site:** nền tối 1, gradient lớn (≥ 5% trang) 2.
- **Site tham khảo:** [openai.com](https://openai.com) · [anthropic.com](https://www.anthropic.com) · [perplexity.ai](https://www.perplexity.ai) · [elevenlabs.io](https://elevenlabs.io) · [runwayml.com](https://runwayml.com)
- **Học từ site thật:** Hero chính là ô nhập sản phẩm, dùng thử ngay không cần đăng ký (openai.com) · Một câu ghép hai họ chữ (sans đậm dẫn, serif tiếp) tạo nhấn mạnh tự nhiên (anthropic.com) · Trang chủ chính là ứng dụng, dùng ngay (perplexity.ai) · Hero tách tiêu đề trái và mô tả phải trên cùng hàng (elevenlabs.io).

## IND-25 · Bảo hiểm (`insurance`)
- **Người dùng cần:** hiểu quyền lợi, giá, quy trình bồi thường; mua/nhận báo giá nhanh.
- **Khung trang:** báo giá nhanh → sản phẩm theo nhu cầu → quyền lợi/loại trừ so sánh → quy trình bồi thường → đánh giá → hotline.
- **Màu:** xanh dương/xanh lá tin cậy, trung tính, contrast cao.
- **Chữ:** sans rõ.
- **Bắt buộc:** bảng quyền lợi + điều khoản loại trừ, bồi thường từng bước, tính phí.
- **Tránh:** chữ nhỏ ẩn loại trừ, ép để lại số điện thoại trước khi xem giá.
- **Đo trên 5 site:** nền tối 1, gradient lớn (≥ 5% trang) 3.
- **Site tham khảo:** [lemonade.com](https://www.lemonade.com) · [hippo.com](https://www.hippo.com) · [baoviet.com.vn](https://www.baoviet.com.vn) (VN) · [prudential.com.vn](https://www.prudential.com.vn) (VN) · [saladin.vn](https://saladin.vn) (VN)
- **Học từ site thật:** Ô tìm kiếm 'nhu cầu' lớn ngay sau hero (baoviet.com.vn) · Minh hoạ line art đơn sắc, thân thiện, không cạnh tranh với CTA (lemonade.com) · Bộ chọn nhu cầu 'Tôi muốn...' bằng icon ngay dưới hero (prudential.com.vn) · Số liệu tin cậy ngay dưới CTA (hippo.com).
- **Lỗi gặp trên site thật:** Hero ảnh ghép nhiều biểu tượng, chữ nằm trong ảnh (baoviet.com.vn) · Chữ nằm trong ảnh hero (prudential.com.vn).

## IND-26 · Tuyển dụng / nhân sự (`recruitment-hr`)
- **Người dùng cần:** tìm việc theo vị trí, lương, địa điểm; ứng tuyển nhanh.
- **Khung trang:** tìm (vị trí, địa điểm) → danh sách việc có lương, công ty, ngày đăng → chi tiết → ứng tuyển.
- **Màu:** 1 màu thương hiệu + trung tính; nhãn lương/hình thức rõ.
- **Chữ:** sans, mật độ vừa.
- **Bắt buộc:** bộ lọc lương/địa điểm/hình thức, lưu việc, ứng tuyển ít bước.
- **Tránh:** lương 'thoả thuận' cho mọi tin, ép tạo tài khoản trước khi xem.
- **Đo trên 5 site:** nền tối 0, gradient lớn (≥ 5% trang) 4.
- **Site tham khảo:** [wellfound.com](https://wellfound.com) · [rippling.com](https://www.rippling.com) · [topcv.vn](https://www.topcv.vn) (VN) · [vietnamworks.com](https://www.vietnamworks.com) (VN) · [itviec.com](https://itviec.com) (VN)
- **Học từ site thật:** Bộ lọc chip địa điểm có mũi tên cuộn (topcv.vn) · Tách 2 luồng người dùng thành 2 thẻ song song khác màu (wellfound.com) · Cảnh báo giả mạo thường trực trên cùng (vietnamworks.com) · Điểm sao + số review trên tiêu đề (rippling.com).
- **Lỗi gặp trên site thật:** Cột tiện ích nổi dọc phải nhiều icon (topcv.vn) · Modal tải app chắn phone (vietnamworks.com).

## IND-27 · Kiến trúc / nội thất thiết kế (`architecture-interior`)
- **Người dùng cần:** xem dự án, phong cách, liên hệ.
- **Khung trang:** dự án ảnh lớn → danh mục theo loại → chi tiết dự án (ảnh, bản vẽ, thông tin) → studio → liên hệ.
- **Màu:** đen/trắng/xám, ảnh là màu.
- **Chữ:** grotesk hoặc serif tối giản, khoảng trắng lớn.
- **Bắt buộc:** lưới dự án, thông tin dự án (năm, địa điểm, diện tích).
- **Tránh:** slider toàn màn tự chạy, chữ quá nhỏ xám nhạt.
- **Đo trên 5 site:** nền tối 0, gradient lớn (≥ 5% trang) 1.
- **Site tham khảo:** [big.dk](https://www.big.dk) · [snohetta.com](https://www.snohetta.com) · [vtnarchitects.net](https://www.vtnarchitects.net) (VN) · [studiomcgee.com](https://www.studiomcgee.com) · [houzz.com](https://www.houzz.com)
- **Học từ site thật:** Ảnh công trình đặc trưng chiếm toàn màn đầu (vtnarchitects.net) · Băng ảnh với ảnh trung tâm phóng to + chú thích như catalogue (snohetta.com) · Nền màu trầm thay trắng làm khung cho ảnh nội thất (studiomcgee.com) · Form đăng ký đầy đủ trong thẻ ngay hero (houzz.com).
- **Lỗi gặp trên site thật:** Logo ảnh lỗi hiển thị alt text (vtnarchitects.net) · Phone thu nhỏ nguyên bố cục desktop, chữ rất nhỏ (houzz.com).

## IND-28 · Sự kiện / vé / cưới (`events-ticketing`)
- **Người dùng cần:** biết thời gian, địa điểm, giá vé, mua nhanh.
- **Khung trang:** sự kiện nổi bật → lọc theo ngày/địa điểm → chi tiết: thời gian, địa điểm (bản đồ), giá các hạng, chính sách → mua.
- **Màu:** theo nhận diện sự kiện; trang mua vé trung tính rõ ràng.
- **Chữ:** display cho tên sự kiện, sans cho thông tin.
- **Bắt buộc:** giá theo hạng vé, sơ đồ chỗ, phí dịch vụ hiện từ đầu, thêm vào lịch.
- **Tránh:** đếm ngược giả, phí ẩn.
- **Đo trên 5 site:** nền tối 3, gradient lớn (≥ 5% trang) 2.
- **Site tham khảo:** [eventbrite.com](https://www.eventbrite.com) · [lu.ma](https://lu.ma) · [ticketmaster.com](https://www.ticketmaster.com) · [ticketbox.vn](https://ticketbox.vn) (VN) · [zola.com](https://www.zola.com)
- **Học từ site thật:** Chip thể loại sự kiện ngay dưới header (ticketbox.vn) · Thanh search gộp 'cái gì' + 'ở đâu' với nút tròn (eventbrite.com) · Poster sự kiện thật trôi quanh tiêu đề minh hoạ tính đa dạng (lu.ma) · Search 3 ô có nhãn nhỏ + icon (ticketmaster.com).
- **Lỗi gặp trên site thật:** Chữ gradient hồng-cam ở tiêu đề (lu.ma).

## IND-29 · Thú cưng (`pets`)
- **Người dùng cần:** mua đồ/dịch vụ hợp loài và tuổi, đặt lịch chăm sóc.
- **Khung trang:** theo loài (chó, mèo) → sản phẩm/dịch vụ → đặt lịch spa/thú y → cửa hàng.
- **Màu:** ấm, thân thiện, 1–2 màu bão hoà vừa.
- **Chữ:** sans tròn thân thiện.
- **Bắt buộc:** lọc theo loài/tuổi/cân nặng, đặt lịch.
- **Tránh:** minh hoạ quá trẻ con cho dịch vụ thú y.
- **Đo trên 3 site:** nền tối 1, gradient lớn (≥ 5% trang) 0.
- **Site tham khảo:** [thefarmersdog.com](https://www.thefarmersdog.com) · [petsmart.com](https://www.petsmart.com) · [pethouse.com.vn](https://www.pethouse.com.vn) (VN)
- **Học từ site thật:** Địa chỉ 2 cửa hàng trên thanh cùng (pethouse.com.vn) · Thẻ nhu cầu (sức khoẻ, kén ăn, cún con) dẫn vào kế hoạch (thefarmersdog.com) · Bộ đếm số lượt nhận nuôi làm bằng chứng ngay thanh trên (petsmart.com).
- **Lỗi gặp trên site thật:** Chữ trắng nghiêng mảnh trên ảnh nhiều chi tiết khó đọc (pethouse.com.vn) · Chữ chạy marquee trên cùng (thefarmersdog.com).

## IND-30 · Game (`gaming`)
- **Người dùng cần:** xem game (trailer, ảnh), nền tảng, giá, tải/chơi.
- **Khung trang:** trailer/ảnh lớn → nền tảng + giá + nút tải → tính năng → cấu hình yêu cầu → tin tức.
- **Màu:** tối là quy ước; màu theo game; nhấn rõ cho nút tải.
- **Chữ:** display theo game, sans cho thông tin.
- **Bắt buộc:** nền tảng, cấu hình, xếp hạng độ tuổi.
- **Tránh:** glow neon khắp nơi làm khó đọc, video tự phát có tiếng.
- **Đo trên 4 site:** nền tối 1, gradient lớn (≥ 5% trang) 2.
- **Site tham khảo:** [riotgames.com](https://www.riotgames.com) · [nintendo.com](https://www.nintendo.com) · [playstation.com](https://www.playstation.com) · [vnggames.com](https://vnggames.com) (VN)
- **Học từ site thật:** Header tối giản để key art chiếm toàn bộ màn (vnggames.com) · Phone dùng accordion thay tab (nintendo.com) · Thanh thương hiệu mẹ rất mảnh trên cùng (playstation.com).
- **Lỗi gặp trên site thật:** Cổng chọn vùng chắn trang chủ (nintendo.com).

## IND-31 · Thể thao / dã ngoại (`sports-outdoor`)
- **Người dùng cần:** sản phẩm theo hoạt động, thông số kỹ thuật, size.
- **Khung trang:** theo hoạt động → sản phẩm → chi tiết: thông số, size, chất liệu, bảo hành → câu chuyện thương hiệu.
- **Màu:** trung tính tự nhiên, ảnh ngoài trời là màu.
- **Chữ:** grotesk chắc.
- **Bắt buộc:** bảng size, thông số kỹ thuật, so sánh.
- **Tránh:** ảnh stock.
- **Đo trên 3 site:** nền tối 0, gradient lớn (≥ 5% trang) 0.
- **Site tham khảo:** [decathlon.com](https://www.decathlon.com) · [vnexpress.net/the-thao](https://www.vnexpress.net/the-thao) (VN) · [arcteryx.com](https://www.arcteryx.com)
- **Học từ site thật:** Tiêu đề chuyên mục + mục con + bộ lọc giải đấu thành 2 hàng (vnexpress.net/the-thao) · Header trắng nổi cách mép, bo nhẹ, đè lên ảnh hero (arcteryx.com).
- **Lỗi gặp trên site thật:** Khung quảng cáo trống chiếm màn đầu (vnexpress.net/the-thao) · Chữ trắng mảnh trên vùng tuyết sáng khó đọc (arcteryx.com).

## IND-32 · Công cụ cho lập trình viên (`developer-tools`)
- **Người dùng cần:** thấy code ngay, tài liệu tốt, giá theo mức dùng.
- **Khung trang:** giá trị + đoạn code/CLI → tính năng có code mẫu → tài liệu → giá → trạng thái hệ thống.
- **Màu:** tối hoặc sáng trung tính, 1 nhấn; code có syntax highlight chuẩn.
- **Chữ:** sans + mono.
- **Bắt buộc:** code copy được, tài liệu tìm kiếm được, changelog, status page.
- **Tránh:** glow, gradient chữ.
- **Đo trên 3 site:** nền tối 2, gradient lớn (≥ 5% trang) 3.
- **Site tham khảo:** [postman.com](https://www.postman.com) · [sentry.io](https://www.sentry.io) · [docs.stripe.com](https://docs.stripe.com)
- **Học từ site thật:** Lệnh cài đặt CLI có nút copy là CTA chính cho dev (postman.com) · Giọng văn tự trào trong mô tả tạo cá tính (sentry.io) · Khối 'thử ngay': chọn thao tác trái, kết quả lệnh/JSON phải (docs.stripe.com).
- **Lỗi gặp trên site thật:** Quầng gradient cầu vồng sau hero (postman.com) · Màu neon hồng/vàng chanh trên nền tím đậm, mỏi mắt (sentry.io).
