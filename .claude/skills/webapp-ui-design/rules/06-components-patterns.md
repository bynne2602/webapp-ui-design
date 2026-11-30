# 06 · Component và pattern (CMP)

---

## CMP-01 · Form: label, thứ tự, validate, lỗi — PHẢI
**Label.**
- Mọi ô có **label hiển thị** ở trên ô (tốt nhất cho phone và chuỗi tiếng Việt dài). Placeholder **không** thay label — nó biến mất khi gõ và thường contrast thấp.
- Gợi ý định dạng (hint) đặt giữa label và ô: "Ví dụ: 0912 345 678".
- Đánh dấu trường **tuỳ chọn** "(không bắt buộc)" thay vì rải dấu * khắp nơi khi đa số là bắt buộc.
**Thứ tự và bố cục.**
- Một cột. Thứ tự theo cách người dùng nghĩ (họ tên → liên hệ → địa chỉ → thanh toán).
- Nhóm trường liên quan bằng `fieldset` + `legend` và khoảng trắng (VIS-01).
- Độ rộng ô gợi ý độ dài dữ liệu: ô mã bưu chính ngắn, ô địa chỉ dài.
- Dùng đúng kiểu nhập: `type=email|tel|number`, `inputmode`, `autocomplete` (`name`, `tel`, `address-line1`, `one-time-code`…) để bàn phím và trình tự điền hoạt động.
- Chỉ hỏi cái cần. Không bắt nhập lại thông tin đã có (WCAG 3.3.7).
**Validate.**
- Validate khi rời ô (blur) hoặc khi gửi, **không** báo lỗi khi người dùng đang gõ dở. Khi đã báo lỗi, kiểm lại ngay khi người dùng sửa đúng (xoá lỗi sớm).
- Nút gửi **không disabled** để "chặn" — để người dùng bấm và nhận danh sách lỗi cụ thể.
**Thông báo lỗi.**
- Đặt **ngay dưới ô**, có icon + chữ + viền đỏ (không chỉ màu), liên kết bằng `aria-describedby`.
- Nội dung: nói cái gì sai và cách sửa, giọng trung tính: "Nhập số điện thoại gồm 10 chữ số" (không "Dữ liệu không hợp lệ").
- Form dài: thêm **tóm tắt lỗi** ở đầu, mỗi lỗi là link tới ô, focus chuyển tới tóm tắt sau khi gửi.
- Giữ nguyên dữ liệu đã nhập khi lỗi.
**Nguồn.** [GOV.UK Design System — Validation](https://design-system.service.gov.uk/patterns/validation/) · [GOV.UK — Error message](https://design-system.service.gov.uk/components/error-message/) · [GOV.UK — Text input](https://design-system.service.gov.uk/components/text-input/) · [NN/g — Placeholders in Form Fields Are Harmful](https://www.nngroup.com/articles/form-design-placeholders/) · [web.dev — Sign-in form best practices](https://web.dev/articles/sign-in-form-best-practices) · [Smashing — Disabled buttons](https://www.smashingmagazine.com/2021/08/frustrating-design-patterns-disabled-buttons/) · [WCAG 2.2 — 3.3.7 Redundant Entry](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html)

## CMP-02 · Điều hướng và cấu trúc thông tin — PHẢI
**Cấu trúc.** Nhóm nội dung theo **mô hình của người dùng** (họ tìm gì), không theo sơ đồ tổ chức công ty. Nhãn menu là danh từ quen thuộc, ngắn, không trùng nghĩa ("Sản phẩm", "Bảng giá", không "Giải pháp" + "Dịch vụ" + "Sản phẩm").
**Chọn kiểu điều hướng.**
| Ngữ cảnh | Điều hướng chính | Ghi chú |
|---|---|---|
| Web desktop, ≤ 7 mục | thanh ngang trên cùng | mục hiện tại có chỉ báo rõ |
| Web/app nhiều mục, công cụ | sidebar trái (thu gọn được) | nhóm có tiêu đề |
| Phone iOS | tab bar dưới 3–5 mục | không hamburger cho mục chính |
| Phone Android | navigation bar dưới 3–5 mục | Back hệ thống luôn hoạt động |
| Tablet/foldable | navigation rail | |
| Mục phụ (cài đặt, trợ giúp) | menu tài khoản, footer | hamburger chấp nhận cho mục phụ |
**Breadcrumb.** Cho phân cấp ≥ 3 tầng (thương mại điện tử, tài liệu, admin). Là đường dẫn theo cấu trúc, không theo lịch sử; mục cuối là trang hiện tại, không phải link; đặt trên tiêu đề trang. Phone: rút gọn thành "‹ Mục cha".
**Tab.** Chuyển giữa các *khung nhìn cùng cấp* của một nội dung, không dùng tab như các bước. Tab đang chọn khác rõ (gạch dưới + đậm), nhãn ngắn, ≤ 5–6 tab hiển thị; nhiều hơn cho cuộn ngang có chỉ báo.
**Menu.** Mục menu là động từ (hành động) hoặc danh từ (nơi đến), không trộn. Mục nguy hiểm tách nhóm cuối, màu danger.
**Luôn có:** chỉ báo "bạn đang ở đâu", cách về trang chủ, tìm kiếm khi nội dung > ~50 trang.
**Nguồn.** [NN/g — Breadcrumbs: 11 Design Guidelines](https://www.nngroup.com/articles/breadcrumbs/) · [NN/g — Tabs, Used Right](https://www.nngroup.com/articles/tabs-used-right/) · [NN/g — Hamburger Menus](https://www.nngroup.com/articles/hamburger-menus/) · [NN/g — Local Navigation](https://www.nngroup.com/articles/local-navigation/) · [Apple HIG — Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars) · [Material 3 — Navigation rail](https://m3.material.io/components/navigation-rail/overview) · [WAI-ARIA APG — Breadcrumb](https://www.w3.org/WAI/ARIA/apg/patterns/breadcrumb/) · [WAI-ARIA APG — Tabs](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/)

## CMP-03 · Bảng và dữ liệu — PHẢI
**Luật.**
- Bảng phục vụ 4 việc: **tìm** một bản ghi, **so sánh** dữ liệu, **xem/sửa** một hàng, **hành động** trên bản ghi. Thiết kế theo việc chính.
- Căn: chữ trái, số phải, số dùng tabular-nums; tiêu đề cột căn theo nội dung cột; đơn vị ở tiêu đề cột ("Doanh thu (triệu ₫)") thay vì lặp mỗi ô.
- Tiêu đề cột **dính** (sticky) khi cuộn; cột định danh dính khi cuộn ngang.
- **Sắp xếp**: bấm tiêu đề, có icon chiều hiện tại, `aria-sort`. **Lọc**: bộ lọc phía trên bảng, hiển thị bộ lọc đang áp dạng chip có nút xoá, đếm kết quả.
- **Mật độ**: 3 mức — thoáng (hàng 56px), vừa (48), dày (36–40) — cho người dùng chọn nếu là công cụ hằng ngày.
- Đường kẻ ngang mảnh hoặc nền xen kẽ nhạt, không kẻ ô vuông đầy đủ.
- Hành động hàng: hiện khi hover trên desktop **và** luôn truy cập được bằng bàn phím/menu "⋯"; chọn nhiều có thanh hành động hàng loạt.
- Phone: bảng nhiều cột → danh sách thẻ (mỗi hàng là thẻ, cột chính làm tiêu đề) hoặc cuộn ngang có cột đầu dính.
- Trạng thái: đang tải (skeleton hàng), rỗng (giải thích + hành động), lỗi (thử lại), không kết quả lọc (nút xoá bộ lọc).
**Nguồn.** [NN/g — Data Tables: Four Major User Tasks](https://www.nngroup.com/articles/data-tables/) · [NN/g — Filters vs. Facets](https://www.nngroup.com/articles/filters-vs-facets/) · [W3C WAI — Tables tutorial](https://www.w3.org/WAI/tutorials/tables/)

## CMP-04 · Dashboard: thứ tự KPI và chọn biểu đồ — PHẢI
**Thứ tự.** Trên cùng: 3–5 KPI quan trọng nhất (số lớn + so sánh kỳ trước + xu hướng nhỏ). Giữa: biểu đồ giải thích KPI. Dưới: bảng chi tiết. Đọc từ trái–trên theo F (VIS-09). Mỗi KPI có **nhãn kỳ** ("30 ngày qua") và **chiều tốt/xấu** rõ (▲ 12% xanh khi tăng là tốt; với chi phí, tăng là xấu).
**Chọn biểu đồ.**
| Câu hỏi | Biểu đồ | Tránh |
|---|---|---|
| Thay đổi theo thời gian | đường (nhiều điểm), cột (ít kỳ) | tròn |
| So sánh hạng mục | cột ngang, sắp xếp giảm dần | radar, 3D |
| Tỷ trọng trong tổng (≤ 5 phần) | thanh chồng 100%, donut kèm số | tròn > 5 lát |
| Phân bố | histogram, box plot | |
| Tương quan | scatter | |
| Tiến độ so với mục tiêu | bullet chart, thanh tiến trình | đồng hồ (gauge) trang trí |
| Một số | chữ số lớn + sparkline | biểu đồ cho một số |
**Luật vẽ.** Trục cột bắt đầu từ 0. Không 3D, không bóng, không gradient trong cột. Ghi nhãn trực tiếp. Gridline mảnh, nhạt. Tối đa 1 biểu đồ "nặng" mỗi hàng trên phone.
**Nguồn.** [NN/g — Dashboards: Making Charts and Graphs Easier to Understand](https://www.nngroup.com/articles/dashboards-preattentive/) · [data.europa.eu — Data visualisation guide](https://data.europa.eu/apps/data-visualisation-guide/accessible-colour-palettes) · [W3C WAI — Complex images](https://www.w3.org/WAI/tutorials/images/complex/)

## CMP-05 · Đủ trạng thái màn hình — PHẢI
Mỗi màn/khối có dữ liệu phải thiết kế đủ:

| Trạng thái | Nội dung tối thiểu |
|---|---|
| **Lần đầu (rỗng ban đầu)** | giải thích khu vực này để làm gì + 1 hành động bắt đầu + (tuỳ) minh hoạ nhỏ |
| **Rỗng do lọc/tìm** | "Không có kết quả cho “…”" + gợi ý + nút xoá bộ lọc |
| **Đang tải** | skeleton đúng bố cục (> 300ms); < 300ms không hiện gì để tránh nháy |
| **Tải một phần / chậm** | hiện phần đã có, chỉ báo phần đang tải; > 10s cho huỷ |
| **Lỗi** | nói chuyện gì xảy ra bằng lời thường + nút "Thử lại" + giữ dữ liệu cũ nếu có |
| **Offline** | banner trạng thái, cho xem dữ liệu đã lưu, xếp hàng thao tác |
| **Không có quyền** | nói rõ thiếu quyền gì + cách xin quyền/liên hệ ai |
| **Thành công** | xác nhận cụ thể ("Đã gửi 3 hoá đơn tới kế toán") + bước tiếp theo |
| **Một phần thành công** | "Đã nhập 48/50 dòng" + tải danh sách lỗi |
| **Quá nhiều dữ liệu** | phân trang/ảo hoá, tổng số bản ghi |
**Thành phần tương tác:** default · hover (nếu có con trỏ) · focus-visible · pressed · selected · disabled · loading · error.
**Nguồn.** [NN/g — Designing Empty States in Complex Applications](https://www.nngroup.com/articles/empty-state-interface-design/) · [NN/g — Skeleton Screens](https://www.nngroup.com/articles/skeleton-screens/) · [NN/g — Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/) · [web.dev — Permissions best practices](https://web.dev/articles/permissions-best-practices)

## CMP-06 · Popup và overlay: chọn đúng loại — PHẢI
| Loại | Dùng khi | Chặn thao tác? | Đóng |
|---|---|---|---|
| **Tooltip** | giải thích ngắn cho icon/thuật ngữ, không chứa link/nút | không | rời hover/focus, Esc |
| **Popover** | nội dung nhỏ có tương tác (chọn màu, xem nhanh) | không | bấm ngoài, Esc |
| **Toast / snackbar** | xác nhận nhẹ sau thao tác, có thể kèm "Hoàn tác" | không | tự tắt 4–10s (không tự tắt nếu có hành động quan trọng) |
| **Banner** | trạng thái kéo dài toàn trang (offline, sắp hết hạn) | không | nút đóng hoặc khi hết điều kiện |
| **Dialog (modal)** | cần quyết định ngay, thao tác phá huỷ, form rất ngắn liên quan | có | nút rõ ràng, Esc, (tuỳ) bấm scrim |
| **Sheet / drawer** | tác vụ phụ dài hơn trên phone; bộ lọc; chi tiết bên cạnh trên desktop | có / không | kéo xuống, nút đóng, Esc |
| **Trang riêng** | form dài, nội dung cần URL, tác vụ chính | — | — |
**Luật.** Không mở modal ngay khi vào trang (đăng ký nhận tin, khảo sát). Không modal chồng modal. Dialog có tiêu đề nói rõ hành động, nút xác nhận dùng động từ cụ thể ("Xoá 3 tệp", không "OK"). Focus vào dialog khi mở, bẫy focus bên trong, trả focus về chỗ cũ khi đóng.
**Nguồn.** [NN/g — Modal & Nonmodal Dialogs](https://www.nngroup.com/articles/modal-nonmodal-dialog/) · [WAI-ARIA APG — Dialog (Modal)](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) · [WAI-ARIA APG — Tooltip](https://www.w3.org/WAI/ARIA/apg/patterns/tooltip/) · [Apple HIG — Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets) · [GOV.UK — Notification banner](https://design-system.service.gov.uk/components/notification-banner/) · [WCAG 2.2 — 1.4.13 Content on Hover or Focus](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html)

## CMP-07 · Nút: cấp bậc, kích thước, trạng thái — PHẢI
**Cấp bậc.** 1 nút **chính** (đặc, `action.primary`) mỗi vùng; nút **phụ** (tonal/outline); nút **thứ ba** (text/ghost); nút **nguy hiểm** (đỏ, chỉ cho hành động phá huỷ, thường trong dialog xác nhận).
**Nhãn.** Động từ + đối tượng: "Lưu thay đổi", "Đặt lịch", "Tải hoá đơn". Không "Click vào đây", "Gửi" chung chung khi có thể cụ thể hơn. Viết hoa chữ đầu câu, không viết hoa toàn bộ.
**Kích thước.** sm 32 (bảng dày, desktop) · md 40 (mặc định) · lg 48 (touch, CTA). Padding ngang ≥ 16. Icon trong nút 16–20, cách chữ 8.
**Trạng thái.** default · hover (sẫm/sáng 1 bậc) · focus-visible (vòng 2px, cách 2px, ≥ 3:1) · pressed (sẫm 2 bậc) · disabled (giảm contrast, `aria-disabled`, có lý do gần đó) · loading (giữ nguyên bề rộng, spinner + "Đang lưu…", chặn bấm lặp).
**Vị trí.** Trong dialog/form: theo nền tảng (Windows/web thường xác nhận bên phải, macOS/iOS nút mặc định phải/dưới). Nút chính mobile: full-width, gần đáy màn trong vùng ngón cái.
**Nút chỉ có icon**: phải có `aria-label` + tooltip; vùng chạm đủ (GRD-06).
**Nguồn.** [Material 3 — Buttons](https://m3.material.io/components/buttons/overview) · [NN/g — Button States](https://www.nngroup.com/articles/button-states-communicate-interaction/) · [WAI-ARIA APG — Button](https://www.w3.org/WAI/ARIA/apg/patterns/button/) · [Apple HIG — Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons) · [GOV.UK — Button](https://design-system.service.gov.uk/components/button/)

## CMP-08 · Tìm kiếm — NÊN
Ô tìm kiếm hiển thị sẵn (không chỉ là icon) khi tìm kiếm là cách điều hướng chính; rộng đủ ~27+ ký tự; giữ từ khóa sau khi tìm; gợi ý khi gõ; xử lý sai chính tả và **không dấu** cho tiếng Việt ("ha noi" ra "Hà Nội").
**Nguồn.** [NN/g — Search: Visible and Simple](https://www.nngroup.com/articles/search-visible-and-simple/)

## CMP-09 · Danh sách dài: phân trang, tải thêm, cuộn vô hạn — NÊN
Cuộn vô hạn cho dòng nội dung khám phá (feed); **phân trang** cho kết quả tìm kiếm/sản phẩm cần quay lại vị trí; "Tải thêm" là thỏa hiệp tốt. Không cuộn vô hạn khi trang có footer cần truy cập.
**Nguồn.** [NN/g — Infinite Scrolling Is Not for Every Website](https://www.nngroup.com/articles/infinite-scrolling/) · [GOV.UK — Pagination](https://design-system.service.gov.uk/components/pagination/)

## CMP-10 · Carousel và nội dung tự chạy — NÊN
Tránh carousel tự chạy cho thông tin quan trọng (người dùng bỏ qua, khó điều khiển). Nếu dùng: có nút dừng, điều khiển bàn phím, chỉ báo vị trí, không tự chuyển nhanh hơn ~5s, dừng khi hover/focus.
**Nguồn.** [NN/g — Auto-Forwarding Carousels](https://www.nngroup.com/articles/auto-forwarding/) · [WAI-ARIA APG — Carousel](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/)

Ảnh minh họa: `examples/cmp-form-errors.webp` (CMP-01), `examples/cmp-table-align.webp` (CMP-03), `examples/cmp-empty-state.webp` (CMP-05).
