# 18 · Thư viện component từ site thật (LIB)

Mỗi loại component dưới đây được **tách từ site thật** bằng `pipeline/collect/component_capture.py`: 825 site có dữ liệu component. 92.465 mẫu (đã bỏ link “bỏ qua tới nội dung” và phần tử ẩn), ở 3 khung (desktop 1440, tablet 820, phone 390) và các trang trang chủ, bảng giá, đăng ký/đăng nhập, liên hệ/sản phẩm khi site có.

**Biến thể** là nhóm theo đặc trưng đo được (kiểu nền, bo góc, số cột, vị trí ảnh…), không phải nhãn tự đặt. Tỷ lệ cho biết site thật hay dùng gì; nó **không** tự động là cách đúng: luôn đối chiếu với luật ở `06-components-patterns.md`, `16-responsive.md`, `08-accessibility.md`.

**Mẫu** đếm mỗi lần chụp (cùng một navbar ở 3 khung = 3 mẫu, vì bố cục mỗi khung khác nhau). **Khác nhau** đếm mỗi trang một lần (lấy khung có nhiều mẫu nhất), là số thiết kế riêng biệt. Ảnh cắt chỉ lưu nội bộ để nghiên cứu, không phát hành; dữ liệu số đo ở `docs/dataset/components/<loại>.csv`.

Loại dưới 500 mẫu khác nhau: Accordion / FAQ (204), Banner cookie (401), Modal / popup (361), Bảng (457), Sidebar ứng dụng (65), Thanh dưới cố định (phone) (361), Ô tìm kiếm (140). Lý do là ít site có loại đó (ví dụ sidebar chủ yếu ở trang tài liệu và app, bảng giá chỉ ở site bán gói). Không độn bằng mẫu tự tạo.

| Loại | Mẫu | Khác nhau | Site | Site VN | Desktop / Tablet / Phone |
|---|---|---|---|---|---|
| [Nút](#button) | 21612 | 10194 | 763 | 229 | 9594 / 3303 / 8715 |
| [Thanh điều hướng (navbar)](#navbar) | 4692 | 2131 | 721 | 217 | 2048 / 647 / 1997 |
| [Hero / màn đầu](#hero) | 4850 | 2150 | 788 | 216 | 2128 / 653 / 2069 |
| [Form](#form) | 3878 | 1919 | 589 | 179 | 1817 / 473 / 1588 |
| [Ô nhập](#input) | 5002 | 2455 | 590 | 180 | 2350 / 559 / 2093 |
| [Bảng giá](#pricing) | 902 | 500 | 226 | 33 | 464 / 95 / 343 |
| [Lưới card có ảnh](#card) | 6075 | 2615 | 593 | 189 | 2344 / 1396 / 2335 |
| [Lưới tính năng / lợi ích](#feature_grid) | 3231 | 1779 | 490 | 108 | 1566 / 492 / 1173 |
| [Footer](#footer) | 4608 | 2004 | 677 | 186 | 1991 / 640 / 1977 |
| [Thanh thông báo trên cùng](#announcement) | 1056 | 609 | 256 | 72 | 429 / 161 / 466 |
| [Tabs](#tabs) | 1461 | 663 | 255 | 64 | 586 / 314 / 561 |
| [Accordion / FAQ](#accordion) | 370 | 204 | 103 | 12 | 160 / 41 / 169 |
| [Badge / chip](#badge) | 7973 | 3669 | 378 | 129 | 3293 / 1517 / 3163 |
| [Đánh giá / trích dẫn](#testimonial) | 4612 | 1917 | 243 | 39 | 1822 / 991 / 1799 |
| [Khối số liệu](#stats) | 2813 | 1308 | 323 | 70 | 1231 / 570 / 1012 |
| [Banner cookie](#cookie) | 931 | 401 | 132 | 39 | 401 / 132 / 398 |
| [Modal / popup](#modal) | 748 | 361 | 98 | 27 | 316 / 107 / 325 |
| [Dải kêu gọi hành động](#cta_band) | 1164 | 609 | 233 | 24 | 440 / 210 / 514 |
| [Bảng](#table) | 828 | 457 | 167 | 37 | 428 / 36 / 364 |
| [Carousel](#carousel) | 8053 | 3633 | 447 | 161 | 2674 / 1908 / 3471 |
| [Sidebar ứng dụng](#sidebar) | 89 | 65 | 32 | 6 | 51 / 11 / 27 |
| [Thanh dưới cố định (phone)](#bottom_bar) | 455 | 361 | 155 | 51 | 141 / 57 / 257 |
| [Ô tìm kiếm](#search) | 238 | 140 | 62 | 18 | 131 / 35 / 72 |
| [Breadcrumb](#breadcrumb) | 2344 | 1302 | 221 | 99 | 1284 / 40 / 1020 |
| [Phân trang](#pagination) | 3235 | 1486 | 186 | 84 | 1149 / 743 / 1343 |
| [Dải logo khách hàng](#logo_strip) | 1245 | 666 | 240 | 85 | 516 / 277 / 452 |

## LIB-01 · Nút <a id="button"></a>

21612 mẫu (10194 khác nhau) từ 763 site (229 site Việt Nam).
Trung vị: cao 42, rộng 145, bo góc 8.0, cỡ chữ 15, độ đậm 500.

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| solid · bo vừa 4–11 · màu · M 33–44 | 1468 | 7% | 1office.vn, 5sfashion.vn, adyen.com, aftership.com |
| outline · pill · viền · M 33–44 | 1422 | 7% | 24h.com.vn, about.gitlab.com, aftership.com, agoda.com |
| outline · bo vừa 4–11 · viền · M 33–44 | 1339 | 6% | 1password.com, 24h.com.vn, adyen.com, aftership.com |
| solid · pill · màu · M 33–44 | 1235 | 6% | 24h.com.vn, acorns.com, agoda.com, amis.misa.vn |
| solid · pill · màu · L 45–56 | 976 | 5% | 15five.com, 1office.vn, acb.com.vn, acorns.com |
| solid · bo vừa 4–11 · màu · L 45–56 | 946 | 4% | 1office.vn, adyen.com, aftership.com, agribank.com.vn |
| outline · vuông 0–3 · viền · M 33–44 | 906 | 4% | 1office.vn, a24films.com, adyen.com, aesop.com |
| solid · vuông 0–3 · màu · M 33–44 | 730 | 3% | 1office.vn, 24h.com.vn, adyen.com, ahrefs.com |
| solid · pill · trắng · M 33–44 | 684 | 3% | 5sfashion.vn, affirm.com, agoda.com, airbnb.com |
| outline · pill · viền · L 45–56 | 672 | 3% | 15five.com, 1password.com, acb.com.vn, affirm.com |
| outline · bo vừa 4–11 · viền · L 45–56 | 649 | 3% | 1office.vn, 1password.com, about.gitlab.com, aftership.com |
| solid · pill · đen · M 33–44 | 496 | 2% | aftership.com, airtable.com, allbirds.com, amplitude.com |
| (các biến thể ít gặp khác) | 10089 | 47% | |

- Nút nền gradient: 589 mẫu (3%). Chữ IN HOA: 2163 (10%).
- Nhãn hay gặp (site VN): “Đăng nhập” (146), “Xem thêm” (119), “Đăng ký” (101), “Từ chối” (93), “Xem tất cả” (73), “Tìm kiếm” (73), “Chấp nhận tất cả” (67), “Đồng ý” (52), “Chấp nhận” (50), “Xem chi tiết” (40), “Tìm hiểu thêm” (39), “Gửi” (38), “ĐĂNG KÝ” (35), “XEM THÊM” (34), “TÌM HIỂU THÊM” (32).
- Nhãn hay gặp (site quốc tế): “Get started” (407), “Sign up” (269), “Learn more” (203), “Subscribe” (188), “Sign in” (178), “Book a demo” (175), “Get Started” (174), “Reject All” (151), “Sign Up” (131), “Start for free” (129), “Submit” (126), “Accept All” (124), “English” (115), “Log in” (115), “Cookies Settings” (112).
- Luật áp dụng: một nút đặc mỗi vùng (VIS-05), cao ≥ 44px trên phone (RSP-06), không nút gradient (COL-06), nhãn là động từ cụ thể (CNT-02).

## LIB-02 · Thanh điều hướng (navbar) <a id="navbar"></a>

4692 mẫu (2131 khác nhau) từ 721 site (217 site Việt Nam).
Trung vị: cao 68, số link+nút 5.0.

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| phone · hamburger · logo left · không nút · không dính | 202 | 4% | 1password.com, accor.com, aesop.com, agoda.com |
| phone · hamburger · logo left · có nút CTA · dính | 187 | 4% | 15five.com, acehotel.com, aftership.com, airtable.com |
| phone · hamburger · logo left · không nút · dính | 184 | 4% | amis.misa.vn, any.do, apollographql.com, base.vn |
| desktop · 8+ link · logo left · có nút CTA · dính | 182 | 4% | acehotel.com, aftership.com, aman.com, apollo.io |
| desktop · 8+ link · logo left · có nút CTA · không dính | 140 | 3% | 1password.com, booking.com, brex.com, citigym.com.vn |
| phone · hamburger · logo left · có nút CTA · không dính | 131 | 3% | agoda.com, amazon.com, appwrite.io, booking.com |
| desktop · 4–7 link · logo left · có nút CTA · dính | 124 | 3% | 1office.vn, acb.com.vn, akiflow.com, any.do |
| desktop · hamburger · logo left · có nút CTA · dính | 118 | 3% | 15five.com, about.gitlab.com, aig.com, amis.misa.vn |
| desktop · 4–7 link · logo left · có nút CTA · không dính | 111 | 2% | adyen.com, allianz.com, amplitude.com, axios.com |
| phone · 0 link · logo left · không nút · không dính | 106 | 2% | a21studio.com.vn, acorns.com, airbnb.com, ananas.vn |
| desktop · hamburger · logo left · có nút CTA · không dính | 106 | 2% | about.gitlab.com, agoda.com, airbnb.com, amazon.com |
| desktop · 4–7 link · logo left · không nút · không dính | 99 | 2% | australia.gov.au, baomoi.com, cafebiz.vn, chipotle.com |
| (các biến thể ít gặp khác) | 3002 | 64% | |

- Luật áp dụng: phone dùng menu thu gọn có nhãn hoặc tab dưới, desktop 4–7 link + 1 nút chính (RSP-05, CMP-02).

## LIB-03 · Hero / màn đầu <a id="hero"></a>

4850 mẫu (2150 khác nhau) từ 788 site (216 site Việt Nam).
Trung vị: cỡ H1 36, số từ H1 5.0, cao (× màn) 0.78.

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| phone · căn center · media none · 0 nút | 462 | 10% | 15five.com, 1password.com, 24h.com.vn, acb.com.vn |
| desktop · căn center · media none · 0 nút | 285 | 6% | 15five.com, 24h.com.vn, acehotel.com, acorns.com |
| phone · căn center · media none · 1 nút | 245 | 5% | a24films.com, about.gitlab.com, accor.com, acorns.com |
| desktop · căn left · media none · 0 nút | 170 | 4% | 1password.com, adyen.com, aig.com, allianz.com |
| phone · căn center · media background · 0 nút | 140 | 3% | accor.com, airbnb.com, aman.com, apnews.com |
| phone · căn center · media none · 2 nút | 117 | 2% | 15five.com, acehotel.com, airbnb.com, airtable.com |
| phone · căn left · media none · 0 nút | 116 | 2% | 15five.com, 1password.com, allianz.com, apple.com |
| phone · căn center · media none · 3+ nút | 113 | 2% | 1password.com, a24films.com, about.gitlab.com, agoda.com |
| tablet · căn center · media none · 0 nút | 102 | 2% | 24h.com.vn, acehotel.com, activetheory.net, ahamove.com |
| desktop · căn center · media none · 1 nút | 98 | 2% | a24films.com, about.gitlab.com, adyen.com, aesop.com |
| phone · căn center · media none · 1 nút · có ô nhập | 88 | 2% | acehotel.com, aftership.com, aig.com, asana.com |
| phone · căn center · media background · 1 nút | 86 | 2% | affirm.com, aftership.com, akiflow.com, bidv.com.vn |
| (các biến thể ít gặp khác) | 2828 | 58% | |

## LIB-04 · Form <a id="form"></a>

3878 mẫu (1919 khác nhau) từ 589 site (179 site Việt Nam).
Trung vị: số trường 1.0, cao ô 40, bo ô 3.0.

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| search · inline · chỉ placeholder · 1 trường | 611 | 16% | acnestudios.com, airbnb.com, allsaints.com, amazon.com |
| search · stacked · chỉ placeholder · 1 trường | 297 | 8% | 24h.com.vn, agribank.com.vn, airbnb.com, ananas.vn |
| other · stacked · chỉ placeholder · 1 trường | 284 | 7% | 15five.com, about.gitlab.com, aesop.com, affirm.com |
| newsletter · inline · chỉ placeholder · 1 trường | 225 | 6% | 5sfashion.vn, a24films.com, allsaints.com, apollo.io |
| checkout · inline · chỉ placeholder · 1 trường | 209 | 5% | allbirds.com, aristino.com, attio.com, bandcamp.com |
| other · inline · chỉ placeholder · 1 trường | 195 | 5% | acehotel.com, adyen.com, aftership.com, allbirds.com |
| newsletter · stacked · nhãn hiện · 1 trường | 147 | 4% | adyen.com, ahrefs.com, arcteryx.com, asana.com |
| other · stacked · nhãn hiện · 2–3 | 141 | 4% | acehotel.com, aesop.com, airbnb.com, akiflow.com |
| newsletter · stacked · chỉ placeholder · 1 trường | 141 | 4% | apnews.com, apollo.io, arcteryx.com, article.com |
| other · stacked · chỉ placeholder · 2–3 | 132 | 3% | 24h.com.vn, bibomart.com.vn, cafef.vn, canifa.com |
| other · stacked · nhãn hiện · 1 trường | 115 | 3% | aesop.com, astro.build, bachhoaxanh.com, booking.com |
| other · inline · nhãn hiện · 1 trường | 111 | 3% | article.com, bitwarden.com, buffer.com, buildkite.com |
| (các biến thể ít gặp khác) | 1270 | 33% | |

- Form chỉ có placeholder, không nhãn hiển thị: 2592 (67%). Đây là lỗi phổ biến; luật vẫn là nhãn hiển thị (CMP-01, WCAG 3.3.2).

## LIB-05 · Ô nhập <a id="input"></a>

5002 mẫu (2455 khác nhau) từ 590 site (180 site Việt Nam).
Trung vị: cao 40, bo góc 3.0, cỡ chữ 16.

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| S ≤32 · vuông 0–3 · không viền (nền) | 733 | 15% | 24h.com.vn, agoda.com, airbnb.com, airtable.com |
| M 33–44 · bo vừa 4–11 · có viền | 619 | 12% | 24h.com.vn, aftership.com, ahrefs.com, allbirds.com |
| M 33–44 · vuông 0–3 · không viền (nền) | 560 | 11% | acorns.com, allsaints.com, astro.build, bandcamp.com |
| L 45–56 · bo vừa 4–11 · có viền | 473 | 9% | 15five.com, 1office.vn, about.gitlab.com, affirm.com |
| M 33–44 · vuông 0–3 · có viền | 428 | 9% | 24h.com.vn, a24films.com, aesop.com, ahamove.com |
| L 45–56 · vuông 0–3 · không viền (nền) | 298 | 6% | acehotel.com, acorns.com, airbnb.com, barrys.com |
| L 45–56 · vuông 0–3 · có viền | 258 | 5% | acehotel.com, acnestudios.com, aftership.com, aig.com |
| S ≤32 · vuông 0–3 · có viền | 142 | 3% | acehotel.com, alonhadat.com.vn, cafef.vn, code.visualstudio.com |
| M 33–44 · pill · có viền | 136 | 3% | allbirds.com, baya.vn, degrey.vn, f45training.com |
| L 45–56 · bo vừa 4–11 · không viền (nền) | 127 | 3% | adyen.com, careerviet.vn, charitywater.org, cinestar.com.vn |
| M 33–44 · bo vừa 4–11 · không viền (nền) | 127 | 3% | agribank.com.vn, amazon.com, bibomart.com.vn, buffer.com |
| L 45–56 · bo lớn ≥12 · có viền | 122 | 2% | 5sfashion.vn, amis.misa.vn, apollo.edu.vn, attio.com |
| (các biến thể ít gặp khác) | 979 | 20% | |

## LIB-06 · Bảng giá <a id="pricing"></a>

902 mẫu (500 khác nhau) từ 226 site (33 site Việt Nam).
Trung vị: số gói 2.0, dòng tính năng/gói 0.0.

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| 2 gói · có gói nổi bật · có công tắc tháng/năm · xếp chồng | 171 | 19% | 1password.com, acorns.com, aftership.com, ahrefs.com |
| 2 gói · có gói nổi bật · không công tắc · xếp chồng | 120 | 13% | about.gitlab.com, apollo.io, arcteryx.com, bear.app |
| 2 gói · đều nhau · không công tắc · cạnh nhau | 70 | 8% | adyen.com, ahrefs.com, amplitude.com, betterment.com |
| 3 gói · có gói nổi bật · có công tắc tháng/năm · xếp chồng | 67 | 7% | 15five.com, airtable.com, amplitude.com, apollographql.com |
| 2 gói · đều nhau · có công tắc tháng/năm · cạnh nhau | 42 | 5% | 15five.com, 1password.com, acorns.com, ahrefs.com |
| 3 gói · có gói nổi bật · không công tắc · xếp chồng | 36 | 4% | appwrite.io, bitbucket.org, buildkite.com, codeium.com |
| 3 gói · đều nhau · không công tắc · cạnh nhau | 33 | 4% | a24films.com, ahrefs.com, canifa.com, cellphones.com.vn |
| 2 gói · đều nhau · không công tắc · xếp chồng | 31 | 3% | ahrefs.com, apollo.io, citigym.com.vn, craft.do |
| 3 gói · có gói nổi bật · có công tắc tháng/năm · cạnh nhau | 30 | 3% | 15five.com, about.gitlab.com, auth0.com, bigcommerce.com |
| 3 gói · đều nhau · có công tắc tháng/năm · cạnh nhau | 30 | 3% | airtable.com, asana.com, bamboohr.com, cloudflare.com |
| 4 gói · đều nhau · không công tắc · cạnh nhau | 26 | 3% | box.com, craft.do, elsaspeak.com, fairphone.com |
| 3 gói · đều nhau · không công tắc · xếp chồng | 26 | 3% | charitywater.org, grafana.com, heap.io, lattice.com |
| (các biến thể ít gặp khác) | 220 | 24% | |

- Luật áp dụng: 2–4 gói, một gói gợi ý có lý do, giá và phí rõ trước khi nhập thông tin (BHV-05, BHV-07).

## LIB-07 · Lưới card có ảnh <a id="card"></a>

6075 mẫu (2615 khác nhau) từ 593 site (189 site Việt Nam).
Trung vị: cột 3, bo góc 0, số từ/card 19.

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| phone · 1 cột · phẳng · vuông 0–3 | 822 | 14% | 1office.vn, 1password.com, 24h.com.vn, about.gitlab.com |
| desktop · 3 cột · phẳng · vuông 0–3 | 540 | 9% | 1office.vn, 1password.com, 24h.com.vn, 5sfashion.vn |
| desktop · 1 cột · phẳng · vuông 0–3 | 319 | 5% | 15five.com, 1password.com, 24h.com.vn, accor.com |
| desktop · 4 cột · phẳng · vuông 0–3 | 294 | 5% | 1password.com, 24h.com.vn, 5sfashion.vn, a24films.com |
| tablet · 1 cột · phẳng · vuông 0–3 | 219 | 4% | 1office.vn, 24h.com.vn, aesop.com, afamily.vn |
| phone · 2 cột · phẳng · vuông 0–3 | 187 | 3% | 24h.com.vn, 5sfashion.vn, article.com, asus.com |
| tablet · 3 cột · phẳng · vuông 0–3 | 186 | 3% | 24h.com.vn, a24films.com, accor.com, aesop.com |
| phone · 3 cột · phẳng · vuông 0–3 | 155 | 3% | 24h.com.vn, a24films.com, accor.com, aesop.com |
| tablet · 2 cột · phẳng · vuông 0–3 | 147 | 2% | 1password.com, 24h.com.vn, allianz.com, amplitude.com |
| tablet · 4 cột · phẳng · vuông 0–3 | 130 | 2% | 24h.com.vn, 5sfashion.vn, anthropic.com, baya.vn |
| desktop · 2 cột · phẳng · vuông 0–3 | 120 | 2% | 24h.com.vn, about.gitlab.com, apple.com, asus.com |
| desktop · 5 cột · phẳng · vuông 0–3 | 108 | 2% | 24h.com.vn, a24films.com, audi.com, baya.vn |
| (các biến thể ít gặp khác) | 2848 | 47% | |

## LIB-08 · Lưới tính năng / lợi ích <a id="feature_grid"></a>

3231 mẫu (1779 khác nhau) từ 490 site (108 site Việt Nam).
Trung vị: cột 2, số từ/mục 17.

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| phone · 1 cột · không icon · không khung | 443 | 14% | 15five.com, 1password.com, 24h.com.vn, about.gitlab.com |
| desktop · 4 cột · không icon · không khung | 296 | 9% | acb.com.vn, afamily.vn, aig.com, allianz.com |
| desktop · 3 cột · không icon · không khung | 295 | 9% | 1password.com, about.gitlab.com, aesop.com, afamily.vn |
| phone · 1 cột · có icon · không khung | 226 | 7% | 1password.com, about.gitlab.com, adyen.com, afamily.vn |
| desktop · 3 cột · có icon · không khung | 139 | 4% | about.gitlab.com, accor.com, adyen.com, agribank.com.vn |
| phone · 1 cột · không icon · có khung | 138 | 4% | 24h.com.vn, acb.com.vn, afamily.vn, akiflow.com |
| desktop · 1 cột · không icon · không khung | 137 | 4% | 15five.com, 24h.com.vn, about.gitlab.com, afamily.vn |
| phone · 1 cột · có icon · có khung | 109 | 3% | about.gitlab.com, anthropic.com, asana.com, auth0.com |
| phone · 2 cột · không icon · không khung | 95 | 3% | ahamove.com, ahrefs.com, amis.misa.vn, astro.build |
| desktop · 5 cột · không icon · không khung | 92 | 3% | 1password.com, about.gitlab.com, accor.com, agoda.com |
| tablet · 3 cột · không icon · không khung | 73 | 2% | about.gitlab.com, afamily.vn, ahrefs.com, airbnb.com |
| desktop · 4 cột · có icon · không khung | 72 | 2% | adyen.com, apnews.com, apollographql.com, appwrite.io |
| (các biến thể ít gặp khác) | 1116 | 35% | |

## LIB-09 · Footer <a id="footer"></a>

4608 mẫu (2004 khác nhau) từ 677 site (186 site Việt Nam).
Trung vị: số link 28, cao 832.

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| phone · 1 cột · nền sáng · có MXH | 490 | 11% | 15five.com, 1office.vn, 24h.com.vn, acb.com.vn |
| phone · 2–3 cột · nền sáng · có MXH | 347 | 8% | ahamove.com, airbnb.com, airtable.com, akiflow.com |
| desktop · 4–5 cột · nền sáng · có MXH | 331 | 7% | 15five.com, 1office.vn, acb.com.vn, acorns.com |
| phone · 1 cột · nền tối · có MXH | 304 | 7% | 1password.com, about.gitlab.com, adyen.com, aftership.com |
| desktop · 2–3 cột · nền sáng · có MXH | 246 | 5% | airbnb.com, asus.com, axa.com, babbel.com |
| phone · 2–3 cột · nền tối · có MXH | 235 | 5% | acehotel.com, aig.com, apnews.com, auth0.com |
| desktop · 4–5 cột · nền tối · có MXH | 232 | 5% | aig.com, auth0.com, bamboohr.com, bic.vn |
| phone · 1 cột · nền sáng | 204 | 4% | 1office.vn, a21studio.com.vn, afamily.vn, agoda.com |
| desktop · 6+ cột · nền sáng · có MXH | 183 | 4% | accor.com, airtable.com, amplitude.com, asana.com |
| desktop · 6+ cột · nền tối · có MXH | 155 | 3% | about.gitlab.com, amplitude.com, apollographql.com, appwrite.io |
| desktop · 1 cột · nền sáng | 137 | 3% | 1office.vn, a21studio.com.vn, afamily.vn, alonhadat.com.vn |
| desktop · 1 cột · nền sáng · có MXH | 130 | 3% | 24h.com.vn, ahrefs.com, asana.com, big.dk |
| (các biến thể ít gặp khác) | 1614 | 35% | |

## LIB-10 · Thanh thông báo trên cùng <a id="announcement"></a>

1056 mẫu (609 khác nhau) từ 256 site (72 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| có link · không đóng · ? | 315 | 30% | agoda.com, airbnb.com, allbirds.com, ananas.vn |
| có link · không đóng · trắng | 195 | 18% | asana.com, ashbyhq.com, bakermckenzie.com, betterhelp.com |
| có link · không đóng · màu | 124 | 12% | auth0.com, bizfly.vn, cellphones.com.vn, chudu24.com |
| không link · không đóng · ? | 64 | 6% | acnestudios.com, adyen.com, aesop.com, amplitude.com |
| có link · đóng được · ? | 61 | 6% | aftership.com, batdongsan.com.vn, bear.app, betteruptime.com |
| có link · không đóng · đen | 59 | 6% | allsaints.com, bloomberg.com, copy.ai, docker.com |
| có link · đóng được · trắng | 54 | 5% | aftership.com, bear.app, compass.com, gymshark.com |
| không link · không đóng · đen | 43 | 4% | allsaints.com, bestbuy.com, clay.global, fptshop.com.vn |
| có link · đóng được · màu | 29 | 3% | doodle.com, fireflies.ai, krisp.ai, lattice.com |
| không link · không đóng · màu | 28 | 3% | bachhoaxanh.com, degrey.vn, dominos.com, edmunds.com |
| không link · không đóng · trắng | 22 | 2% | bhdstar.vn, big.dk, hdbank.com.vn, hoc247.net |
| có link · đóng được · xám | 18 | 2% | bose.com, intercom.com, ssense.com |
| (các biến thể ít gặp khác) | 44 | 4% | |

## LIB-11 · Tabs <a id="tabs"></a>

1461 mẫu (663 khác nhau) từ 255 site (64 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| underline · ≤3 tab | 698 | 48% | accor.com, acorns.com, aftership.com, agoda.com |
| underline · 4–5 tab | 377 | 26% | agoda.com, airbnb.com, airtable.com, akiflow.com |
| underline · 6+ tab | 233 | 16% | aftership.com, agoda.com, airbnb.com, allianz.com |
| segmented · ≤3 tab | 92 | 6% | axios.com, cellphones.com.vn, chargebee.com, chotot.com |
| segmented · 4–5 tab | 44 | 3% | aftership.com, airbnb.com, amplitude.com, auth0.com |
| segmented · 6+ tab | 17 | 1% | asus.com, cloudflare.com, diag.vn, edx.org |

## LIB-12 · Accordion / FAQ <a id="accordion"></a>

370 mẫu (204 khác nhau) từ 103 site (12 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| nút aria-expanded · ≤4 mục | 107 | 29% | affirm.com, apnews.com, cake.vn, character.ai |
| <details> gốc · 5–8 | 88 | 24% | akiflow.com, any.do, apollo.edu.vn, auth0.com |
| <details> gốc · ≤4 mục | 71 | 19% | buffer.com, clio.com, code.visualstudio.com, dice.fm |
| <details> gốc · 9+ | 65 | 18% | auth0.com, bark.co, barkbox.com, buffer.com |
| nút aria-expanded · 5–8 | 25 | 7% | acnestudios.com, arcteryx.com, ashbyhq.com, cal.com |
| nút aria-expanded · 9+ | 14 | 4% | cake.vn, didongviet.vn, doodle.com, intelligentsia.com |

## LIB-13 · Badge / chip <a id="badge"></a>

7973 mẫu (3669 khác nhau) từ 378 site (129 site Việt Nam).
Trung vị: cao 24, cỡ chữ 12, bo góc 15.

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| rounded · thường · màu | 1920 | 24% | 5sfashion.vn, agoda.com, akiflow.com, allianz.com |
| pill · thường · màu | 1843 | 23% | 24h.com.vn, 5sfashion.vn, acorns.com, alonhadat.com.vn |
| pill · thường · trắng | 1216 | 15% | about.gitlab.com, afamily.vn, akiflow.com, amis.misa.vn |
| rounded · thường · trắng | 857 | 11% | allianz.com, amazon.com, any.do, apollo.io |
| rounded · thường · đen | 361 | 5% | appwrite.io, audi.com, bolt.new, clerk.com |
| pill · IN HOA · màu | 320 | 4% | bark.co, barkbox.com, bibomart.com.vn, brilliant.org |
| rounded · thường · xám | 286 | 4% | aftership.com, batdongsan.com.vn, bhdstar.vn, bongda.com.vn |
| pill · thường · xám | 260 | 3% | 24h.com.vn, airtable.com, buffer.com, careerlink.vn |
| pill · IN HOA · trắng | 240 | 3% | allbirds.com, base.vn, batdongsan.com.vn, bolt.new |
| pill · thường · đen | 221 | 3% | appwrite.io, aristino.com, bandcamp.com, bose.com |
| rounded · IN HOA · màu | 174 | 2% | 1office.vn, bandcamp.com, bhdstar.vn, bitwarden.com |
| rounded · IN HOA · trắng | 84 | 1% | asana.com, cal.com, clickup.com, lumalabs.ai |
| (các biến thể ít gặp khác) | 191 | 2% | |

## LIB-14 · Đánh giá / trích dẫn <a id="testimonial"></a>

4612 mẫu (1917 khác nhau) từ 243 site (39 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| không ảnh · không sao · vừa | 1002 | 22% | 1password.com, acorns.com, akiflow.com, apollographql.com |
| không ảnh · không sao · ngắn ≤25 từ | 935 | 20% | 1password.com, acorns.com, akiflow.com, appwrite.io |
| có ảnh · không sao · vừa | 702 | 15% | about.gitlab.com, accor.com, acorns.com, asana.com |
| có ảnh · không sao · ngắn ≤25 từ | 416 | 9% | acorns.com, brilliant.org, buffer.com, cafef.vn |
| có ảnh · không sao · dài >60 | 334 | 7% | accor.com, acorns.com, apollographql.com, bark.co |
| có ảnh · có sao · vừa | 234 | 5% | 15five.com, acorns.com, alonhadat.com.vn, any.do |
| không ảnh · có sao · vừa | 216 | 5% | barrys.com, bluebottlecoffee.com, cal.com, clockify.me |
| có ảnh · có sao · dài >60 | 198 | 4% | 15five.com, any.do, bark.co, barkbox.com |
| không ảnh · không sao · dài >60 | 182 | 4% | akiflow.com, apollographql.com, basecamp.com, big.dk |
| không ảnh · có sao · ngắn ≤25 từ | 174 | 4% | bark.co, barkbox.com, barrys.com, bluebottlecoffee.com |
| không ảnh · có sao · dài >60 | 115 | 2% | barrys.com, clinique.com, clockify.me, copper.com |
| có ảnh · có sao · ngắn ≤25 từ | 104 | 2% | ahrefs.com, bark.co, barkbox.com, brilliant.org |

## LIB-15 · Khối số liệu <a id="stats"></a>

2813 mẫu (1308 khác nhau) từ 323 site (70 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| 1–2 số | 2243 | 80% | 15five.com, 1password.com, about.gitlab.com, accor.com |
| 3–4 số | 386 | 14% | about.gitlab.com, adyen.com, allianz.com, amis.misa.vn |
| 5+ số | 184 | 7% | 1office.vn, about.gitlab.com, article.com, bakermckenzie.com |

## LIB-16 · Banner cookie <a id="cookie"></a>

931 mẫu (401 khác nhau) từ 132 site (39 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| bottom · KHÔNG có từ chối · che ≤15% | 173 | 19% | 15five.com, amplitude.com, any.do, buck.co |
| bottom · có nút từ chối · che ≤15% | 169 | 18% | ahrefs.com, asus.com, buildkite.com, clockify.me |
| bottom · KHÔNG có từ chối · che 15–40% | 163 | 18% | 15five.com, aig.com, amplitude.com, axa.com |
| bottom · có nút từ chối · che 15–40% | 163 | 18% | ahrefs.com, asus.com, buildkite.com, cypress.io |
| center · KHÔNG có từ chối · che >40% | 44 | 5% | aig.com, audi.com, axa.com, barrys.com |
| center · có nút từ chối · che >40% | 38 | 4% | clockify.me, didongviet.vn, hoanghamobile.com, metlife.com |
| bottom · có nút từ chối · che >40% | 36 | 4% | asus.com, clockify.me, fullstory.com, hasura.io |
| top · KHÔNG có từ chối · che >40% | 33 | 4% | apollo.io, barrys.com, e-estonia.com, glossier.com |
| top · có nút từ chối · che >40% | 26 | 3% | bandcamp.com, code.visualstudio.com, n8n.io, revolut.com |
| center · có nút từ chối · che 15–40% | 16 | 2% | didongviet.vn, hoanghamobile.com, n8n.io, reclaim.ai |
| center · có nút từ chối · che ≤15% | 14 | 2% | n8n.io, razer.com, reclaim.ai, todoist.com |
| center · KHÔNG có từ chối · che 15–40% | 13 | 1% | copper.com, e-estonia.com, jetbrains.com, linklaters.com |
| (các biến thể ít gặp khác) | 43 | 5% | |

- Banner cookie không có nút từ chối ngang hàng: 449 (48%). Nên có “Từ chối” cùng cấp với “Chấp nhận” (UX-10).

## LIB-17 · Modal / popup <a id="modal"></a>

748 mẫu (361 khác nhau) từ 98 site (27 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| bottom · nhỏ | 275 | 37% | a24films.com, acehotel.com, bamboohr.com, barrys.com |
| top · gần toàn màn | 225 | 30% | aesop.com, agribank.com.vn, allbirds.com, allsaints.com |
| top · nhỏ | 86 | 11% | barrys.com, copper.com, crunchyroll.com, deel.com |
| center · nhỏ | 80 | 11% | barrys.com, cake.vn, codecademy.com, convex.dev |
| center · vừa | 41 | 5% | cake.vn, convex.dev, doodle.com, habitat.org |
| bottom · vừa | 14 | 2% | jobsgo.vn, lastpass.com, outreach.io, savethechildren.org |
| bottom · gần toàn màn | 12 | 2% | gearvn.com, healthline.com, jcrew.com, kraken.com |
| top · vừa | 8 | 1% | careerlink.vn, crunchyroll.com, gearvn.com, intelligentsia.com |
| center · gần toàn màn | 7 | 1% | openai.com, pharmacity.vn, rarebeauty.com |

## LIB-18 · Dải kêu gọi hành động <a id="cta_band"></a>

1164 mẫu (609 khác nhau) từ 233 site (24 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| 1 nút · nền trang | 540 | 46% | 15five.com, 1password.com, about.gitlab.com, adyen.com |
| 2 nút · nền trang | 221 | 19% | 15five.com, a24films.com, aftership.com, appwrite.io |
| 1 nút · nền màu | 205 | 18% | adyen.com, apollo.io, babbel.com, betterhelp.com |
| 2 nút · nền màu | 84 | 7% | aftership.com, apollo.io, appwrite.io, box.com |
| 1 nút · nền trang · có ô nhập | 62 | 5% | bandcamp.com, betteruptime.com, buv.edu.vn, crossfit.com |
| 2 nút · nền trang · có ô nhập | 15 | 1% | attio.com, bolt.new, expensify.com, operationsmile.org |
| 3 nút · nền trang | 13 | 1% | apollo.edu.vn, appwrite.io, asana.com, codeium.com |
| 3 nút · nền màu | 8 | 1% | airtable.com, ikea.com, neon.tech, studiomcgee.com |
| 2 nút · nền màu · có ô nhập | 7 | 1% | close.com |
| 1 nút · nền màu · có ô nhập | 6 | 1% | trello.com, wrike.com |
| 3 nút · nền trang · có ô nhập | 3 | 0% | notion.com, notion.so |

## LIB-19 · Bảng <a id="table"></a>

828 mẫu (457 khác nhau) từ 167 site (37 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| 4–6 cột · không sọc | 409 | 49% | 15five.com, aftership.com, amplitude.com, apollographql.com |
| ≤3 cột · không sọc | 289 | 35% | akiflow.com, aliexpress.com, apollographql.com, appwrite.io |
| ≤3 cột · sọc | 60 | 7% | allianz.com, bamboohr.com, careerlink.vn, cellphones.com.vn |
| 7+ cột · không sọc | 42 | 5% | appwrite.io, cursor.com, espn.com, fptshop.com.vn |
| 4–6 cột · sọc | 28 | 3% | allianz.com, base.vn, bitbucket.org, clockify.me |

## LIB-20 · Carousel <a id="carousel"></a>

8053 mẫu (3633 khác nhau) từ 447 site (161 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| không mũi tên · không chấm · không nút dừng | 3915 | 49% | 1password.com, 5sfashion.vn, a21studio.com.vn, about.gitlab.com |
| có mũi tên · không chấm · không nút dừng | 3037 | 38% | 1password.com, 24h.com.vn, 5sfashion.vn, about.gitlab.com |
| có mũi tên · có chấm · không nút dừng | 805 | 10% | 1password.com, 5sfashion.vn, a24films.com, acb.com.vn |
| không mũi tên · có chấm · không nút dừng | 129 | 2% | a24films.com, acb.com.vn, agribank.com.vn, arcteryx.com |
| có mũi tên · không chấm · có nút dừng | 119 | 1% | aesop.com, apnews.com, bose.com, cloudflare.com |
| có mũi tên · có chấm · có nút dừng | 48 | 1% | aesop.com, asus.com, betterment.com, code.visualstudio.com |

- Carousel không có nút dừng: 7886 (98%). Carousel tự chạy phải có nút dừng (CMP-10, WCAG 2.2.2).

## LIB-21 · Sidebar ứng dụng <a id="sidebar"></a>

89 mẫu (65 khác nhau) từ 32 site (6 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| rộng >200 · có icon | 40 | 45% | appwrite.io, century21.com, clerk.com, jestjs.io |
| rộng >200 · chỉ chữ | 36 | 40% | appwrite.io, clinique.com, dell.com, digitalocean.com |
| hẹp 97–200 · chỉ chữ | 10 | 11% | lawnet.vn, muuto.com, vietnamairlines.com, vtv.vn |
| rail ≤96 · có icon | 3 | 3% | partiful.com, zingmp3.vn |

## LIB-22 · Thanh dưới cố định (phone) <a id="bottom_bar"></a>

455 mẫu (361 khác nhau) từ 155 site (51 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| 0 mục · chỉ icon | 108 | 24% | 15five.com, aesop.com, airbnb.com, amplitude.com |
| 1 mục · có nhãn | 80 | 18% | acorns.com, aman.com, australia.gov.au, basecamp.com |
| 3 mục · có nhãn | 61 | 13% | ahamove.com, arcteryx.com, careerlink.vn, cellphones.com.vn |
| 4 mục · có nhãn | 55 | 12% | affirm.com, airtable.com, apollo.io, bluebottlecoffee.com |
| 2 mục · có nhãn | 50 | 11% | coinbase.com, figma.com, ghn.vn, gymshark.com |
| 5 mục · có nhãn | 42 | 9% | attio.com, cinestar.com.vn, diag.vn, headspace.com |
| 6 mục · có nhãn | 26 | 6% | about.gitlab.com, careerlink.vn, cellphones.com.vn, gitlab.com |
| 1 mục · chỉ icon | 22 | 5% | bitwarden.com, letterboxd.com, masterclass.com, stripe.com |
| 3 mục · chỉ icon | 4 | 1% | pethouse.com.vn |
| 5 mục · chỉ icon | 4 | 1% | suno.com, svelte.dev |
| 4 mục · chỉ icon | 2 | 0% | partiful.com, substack.com |
| (các biến thể ít gặp khác) | 1 | 0% | |

## LIB-23 · Ô tìm kiếm <a id="search"></a>

238 mẫu (140 khác nhau) từ 62 site (18 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| M 33–44 · có icon · có gợi ý | 32 | 13% | allsaints.com, irs.gov, openai.com, pipedrive.com |
| M 33–44 · không icon | 26 | 11% | bibomart.com.vn, hermanmiller.com, honda.com.vn, houzz.com |
| S ≤32 · không icon · có gợi ý | 26 | 11% | drunkelephant.com, ivie.vn, kiehls.com, notion.com |
| S ≤32 · không icon | 24 | 10% | digital.gov, drunkelephant.com, hoc247.net, jetbrains.com |
| M 33–44 · có icon | 18 | 8% | 5sfashion.vn, ashbyhq.com, cellphones.com.vn, docker.com |
| L 45–56 · không icon · có gợi ý | 17 | 7% | aesop.com, batdongsan.com.vn, coolmate.me |
| S ≤32 · có icon | 17 | 7% | codeium.com, didongviet.vn, drunkelephant.com, gap.com |
| L 45–56 · có icon · có gợi ý | 16 | 7% | healthline.com, nike.com, udemy.com |
| L 45–56 · không icon | 14 | 6% | bibomart.com.vn, canifa.com, cdc.gov, honda.com.vn |
| L 45–56 · có icon | 13 | 5% | accor.com, close.com, hellobacsi.com, krea.ai |
| S ≤32 · có icon · có gợi ý | 11 | 5% | anthropic.com, drunkelephant.com, gap.com, ivie.vn |
| M 33–44 · không icon · có gợi ý | 9 | 4% | gouvernement.fr, robinhood.com, skillshare.com, verizon.com |
| (các biến thể ít gặp khác) | 15 | 6% | |

## LIB-24 · Breadcrumb <a id="breadcrumb"></a>

2344 mẫu (1302 khác nhau) từ 221 site (99 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| ≤3 cấp | 1819 | 78% | 1office.vn, 5sfashion.vn, about.gitlab.com, acb.com.vn |
| 4–5 | 353 | 15% | 1office.vn, 1password.com, accor.com, airtable.com |
| 6+ | 172 | 7% | accor.com, aig.com, airbnb.com, asus.com |

## LIB-25 · Phân trang <a id="pagination"></a>

3235 mẫu (1486 khác nhau) từ 186 site (84 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| ≤5 nút | 3077 | 95% | 15five.com, 1office.vn, 24h.com.vn, aesop.com |
| 6–9 | 87 | 3% | batdongsan.com.vn, cellphones.com.vn, dantri.com.vn, deel.com |
| 10+ | 71 | 2% | aftership.com, cellphones.com.vn, elizabethsrestaurantnola.com, fahasa.com |

## LIB-26 · Dải logo khách hàng <a id="logo_strip"></a>

1245 mẫu (666 khác nhau) từ 240 site (85 site Việt Nam).

| Biến thể | Mẫu | Tỷ lệ | Ví dụ |
|---|---|---|---|
| 3 logo · 1 hàng · màu | 256 | 21% | about.gitlab.com, airtable.com, apollo.io, appwrite.io |
| 4 logo · 1 hàng · màu | 172 | 14% | 5sfashion.vn, ahrefs.com, attio.com, baohiemxahoi.gov.vn |
| 12 logo · 1 hàng · màu | 164 | 13% | aftership.com, amplitude.com, aristino.com, busuu.com |
| 5 logo · 1 hàng · màu | 120 | 10% | agoda.com, amplitude.com, asana.com, astro.build |
| 8 logo · 1 hàng · màu | 96 | 8% | bachhoaxanh.com, box.com, clickup.com, copy.ai |
| 6 logo · 1 hàng · màu | 80 | 6% | 15five.com, 1office.vn, ahamove.com, amplitude.com |
| 9 logo · 1 hàng · màu | 57 | 5% | 15five.com, booking.com, digitalocean.com, hdbank.com.vn |
| 7 logo · 1 hàng · màu | 54 | 4% | bibomart.com.vn, bigcommerce.com, costco.com, dienmaycholon.vn |
| 6 logo · 2 hàng · màu | 39 | 3% | 1office.vn, appwrite.io, box.com, careerviet.vn |
| 4 logo · 2 hàng · màu | 37 | 3% | 5sfashion.vn, amazon.com, appwrite.io, baohiemxahoi.gov.vn |
| 8 logo · 2 hàng · màu | 24 | 2% | asana.com, copy.ai, diag.vn, hubspot.com |
| 12 logo · 2 hàng · màu | 22 | 2% | apollographql.com, appwrite.io, clockify.me, databricks.com |
| (các biến thể ít gặp khác) | 124 | 10% | |

