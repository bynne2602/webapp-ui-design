# 05 · Luật UX (UX)

---

## UX-01 · 10 heuristic của Nielsen — PHẢI (dùng làm khung review)
Mỗi heuristic kèm một ví dụ UI cụ thể. Khi audit, chấm từng mục: đạt / lỗi nhỏ / lỗi lớn.

| # | Heuristic (tóm tắt) | Đúng | Sai |
|---|---|---|---|
| 1 | **Hiển thị trạng thái hệ thống**: luôn cho biết đang xảy ra gì, kịp thời | Nút "Đang lưu…" có spinner, sau đó toast "Đã lưu lúc 14:32" | Bấm "Lưu" không có phản hồi gì, người dùng bấm lại 3 lần |
| 2 | **Khớp với thế giới thật**: dùng ngôn ngữ, khái niệm của người dùng | "Tiền đã về tài khoản" | "Giao dịch status=SETTLED" |
| 3 | **Người dùng làm chủ, có lối thoát**: hoàn tác, huỷ, quay lại | Xoá email → toast "Đã xoá · Hoàn tác" trong 5–10s | Xoá vĩnh viễn không hỏi, không hoàn tác |
| 4 | **Nhất quán và theo chuẩn** (nội bộ + nền tảng) | Nút Huỷ luôn bên trái, Xác nhận bên phải trên toàn sản phẩm (web/Windows/iOS có quy ước riêng — theo nền tảng) | Mỗi dialog đặt nút một kiểu |
| 5 | **Ngăn lỗi** trước khi phải báo lỗi | Date picker không cho chọn ngày quá khứ khi đặt lịch; xác nhận trước thao tác phá huỷ | Cho nhập tự do rồi báo "Ngày không hợp lệ" |
| 6 | **Nhận ra hơn là nhớ lại** | Gợi ý tìm kiếm gần đây; hiển thị lại thông tin bước trước ở bước tóm tắt | Bắt người dùng nhớ mã sản phẩm từ trang trước |
| 7 | **Linh hoạt, hiệu quả** cho người dùng thạo | Phím tắt (⌘K, /), thao tác hàng loạt, lưu bộ lọc | Chỉ có một đường chậm cho mọi người |
| 8 | **Thẩm mỹ và tối giản**: mỗi thông tin thêm vào cạnh tranh với thông tin cần thiết | Màn thanh toán chỉ còn những gì cần để trả tiền | Banner khuyến mãi, popup, chat bubble đè lên form thanh toán |
| 9 | **Giúp nhận ra, chẩn đoán, khắc phục lỗi** | "Số thẻ thiếu 4 chữ số. Kiểm tra lại mặt trước thẻ." đặt ngay dưới ô | "Lỗi 400" ở đầu trang |
| 10 | **Trợ giúp và tài liệu** đúng lúc, đúng chỗ | Tooltip "?" cạnh trường khó, link hướng dẫn trong empty state | Chỉ có trang FAQ dài ở footer |
**Nguồn.** [NN/g — 10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/) · [NN/g — User Control and Freedom](https://www.nngroup.com/articles/user-control-and-freedom/) · [NN/g — Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/)

## UX-02 · Định luật Fitts — PHẢI
**Luật.** Thời gian chạm tới đích tăng khi đích **xa** hơn và **nhỏ** hơn. Hành động hay dùng phải to và gần vị trí tay/con trỏ; hành động nguy hiểm thì xa hành động thường.
**Áp dụng.** CTA chính rộng (full-width trên phone, trong vùng ngón cái phía dưới); nút "Xoá" không đặt sát "Lưu"; menu ngữ cảnh mở ngay tại con trỏ; mép/góc màn hình desktop là đích "vô hạn".
**Nguồn.** [NN/g — Fitts's Law and Its Applications in UX](https://www.nngroup.com/articles/fitts-law/)

## UX-03 · Định luật Hick — NÊN
**Luật.** Thời gian ra quyết định tăng theo số lựa chọn (và độ phức tạp của chúng). Giảm hoặc nhóm lựa chọn; đánh dấu lựa chọn khuyến nghị; tách quyết định phức tạp thành bước.
**Áp dụng.** Bảng giá 3 gói (có gói gợi ý), không 6 gói; onboarding hỏi từng câu; menu dài nhóm theo mục có tiêu đề.
**Lưu ý.** Không áp cho danh sách người dùng đã biết mình tìm gì (danh sách tỉnh thành — sắp xếp + tìm kiếm tốt hơn chia nhỏ).
**Nguồn.** [Laws of UX — Hick's Law](https://lawsofux.com/hicks-law/)

## UX-04 · Định luật Jakob — PHẢI
**Luật.** Người dùng dành phần lớn thời gian ở sản phẩm *khác*, nên họ mong sản phẩm của bạn hoạt động giống những gì đã quen. Đổi mới ở **giá trị**, không ở **cách điều hướng cơ bản**.
**Áp dụng.** Logo góc trên trái về trang chủ; giỏ hàng góc trên phải; tab bar dưới trên iOS; Back hệ thống trên Android; tìm kiếm có icon kính lúp; gạch chân là link.
**Nguồn.** [Laws of UX — Jakob's Law](https://lawsofux.com/jakobs-law/) · [Laws of UX — Familiar vs Novel](https://lawsofux.com/articles/2024/familiar-vs-novel/)

## UX-05 · Miller và chia khối (chunking) — NÊN
**Luật.** Trí nhớ làm việc ngắn hạn giới hạn (con số "7 ± 2" thường được trích, nghiên cứu sau cho thấy còn thấp hơn, khoảng 4 khối). Ý đúng để áp dụng: **chia thông tin thành khối có nghĩa**, không phải "menu tối đa 7 mục".
**Áp dụng.** Số điện thoại hiển thị `0912 345 678`; số tài khoản/mã OTP nhóm 3–4 ký tự; form dài chia thành nhóm có tiêu đề; không bắt người dùng nhớ thông tin giữa các bước.
**Nguồn.** [Laws of UX — Miller's Law](https://lawsofux.com/millers-law/) · [NN/g — Minimize Cognitive Load to Maximize Usability](https://www.nngroup.com/articles/minimize-cognitive-load/)

## UX-06 · Định luật Tesler (bảo toàn độ phức tạp) — NÊN
**Luật.** Mỗi quy trình có một lượng phức tạp không thể bỏ; câu hỏi là **ai gánh** — hệ thống hay người dùng. Hệ thống nên gánh: tự điền, mặc định thông minh, suy ra từ dữ liệu sẵn có.
**Áp dụng.** Tự nhận diện loại thẻ từ số thẻ; tự điền tỉnh/thành từ mã bưu chính hoặc vị trí; mặc định ngày giao gần nhất; nhớ địa chỉ lần trước.
**Sai.** Bắt chọn "Loại thẻ: Visa/Master/JCB" trong khi số thẻ đã cho biết.
**Nguồn.** [Laws of UX — Tesler's Law](https://lawsofux.com/teslers-law/)

## UX-07 · Ngưỡng Doherty và giới hạn thời gian phản hồi — PHẢI
**Luật.**
- Hệ thống phản hồi **< 400ms** giữ được nhịp làm việc liên tục (ngưỡng Doherty).
- Mốc thời gian phản hồi kinh điển: **0,1s** cảm giác tức thì (không cần chỉ báo) · **1s** vẫn liền mạch nhưng nhận ra trễ (cần phản hồi trạng thái nhỏ) · **10s** giới hạn giữ chú ý (cần thanh tiến trình có %/thời gian, cho phép huỷ, làm việc khác).
- Thao tác chắc chắn thành công: cập nhật **lạc quan** (optimistic UI) rồi đồng bộ sau, có hoàn tác khi lỗi.
- 1–3s: skeleton cho nội dung có bố cục biết trước; spinner chỉ cho vùng nhỏ.
**Nguồn.** [Laws of UX — Doherty Threshold](https://lawsofux.com/doherty-threshold/) · [NN/g — Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/) · [NN/g — Progress Indicators](https://www.nngroup.com/articles/progress-indicators/) · [NN/g — Skeleton Screens](https://www.nngroup.com/articles/skeleton-screens/)

## UX-08 · Tải nhận thức và tiết lộ dần — PHẢI
**Luật.** Giảm tải không cần thiết: bỏ thứ trang trí không mang tin, dùng mẫu quen thuộc, chuyển việc nhớ/tính sang hệ thống. **Tiết lộ dần** (progressive disclosure): hiển thị lựa chọn chính trước, tuỳ chọn nâng cao giấu sau "Thêm tuỳ chọn"/accordion — nhưng không giấu thứ ≥ 50% người dùng cần.
**Áp dụng.** Bộ lọc chính hiện sẵn, bộ lọc phụ trong "Bộ lọc khác"; cài đặt nâng cao ở trang riêng; form chỉ hỏi trường bắt buộc, trường tuỳ chọn ghi rõ "(không bắt buộc)".
**Nguồn.** [NN/g — Minimize Cognitive Load](https://www.nngroup.com/articles/minimize-cognitive-load/) · [NN/g — Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/)

## UX-09 · Affordance và signifier — PHẢI
**Luật.** *Affordance* là việc có thể làm với vật; *signifier* là dấu hiệu cho người dùng thấy điều đó. UI phẳng dễ mất signifier — mọi thứ bấm được phải **trông** bấm được.
**Signifier tối thiểu.** Nút: nền hoặc viền + chữ động từ. Link: màu + gạch chân (trong đoạn văn). Ô nhập: viền ≥ 3:1, có label. Phần tử kéo được: tay nắm (⋮⋮). Cuộn ngang: lộ nửa thẻ cuối. Có hover/pressed/focus khác default.
**Sai.** Chữ xanh không gạch chân vừa là tiêu đề vừa là link; card bấm được nhưng không có trạng thái hover hay mũi tên; icon trơn không nhãn làm hành động chính.
**Nguồn.** [NN/g — Signifiers (chủ đề)](https://www.nngroup.com/topic/signifiers/) · [NN/g — Button States: Communicate Interaction](https://www.nngroup.com/articles/button-states-communicate-interaction/) · [NN/g — Icon Usability](https://www.nngroup.com/articles/icon-usability/)

## UX-10 · Các hiệu ứng tâm lý khác (dùng có đạo đức) — CÂN NHẮC
| Hiệu ứng | Ý chính | Áp dụng đúng | Lạm dụng (cấm) |
|---|---|---|---|
| Von Restorff (cô lập) | thứ khác biệt được nhớ | 1 gói giá "Phổ biến" nổi bật | làm nổi gói đắt nhất khiến người dùng hiểu nhầm |
| Vị trí trong chuỗi | nhớ mục đầu và cuối tốt nhất | mục quan trọng ở đầu/cuối tab bar, danh sách | — |
| Peak–end | ấn tượng dựa trên đỉnh và kết | màn "Đặt thành công" rõ ràng, kèm bước tiếp theo | — |
| Goal-gradient | càng gần đích càng cố | thanh tiến trình onboarding/checkout "Bước 2/3" | tiến trình giả, nhảy % không thật |
| Zeigarnik | nhớ việc dở dang | "Hoàn thiện hồ sơ: còn 2 mục" | nhắc dồn dập, badge đỏ giả |
| Thẩm mỹ–khả dụng | đẹp được cảm nhận là dễ dùng hơn | đầu tư chỉn chu | dùng đẹp che lỗi khả dụng thật |
**Cấm mẫu lừa (dark pattern)**: đếm ngược giả, "chỉ còn 1 phòng" không có thật, chi phí ẩn tới bước cuối, ép tạo tài khoản, câu từ chối làm người dùng xấu hổ.
**Nguồn.** [Laws of UX](https://lawsofux.com/) · [Deceptive Design — Fake urgency](https://www.deceptive.design/types/fake-urgency) · [Deceptive Design — Hidden costs](https://www.deceptive.design/types/hidden-costs) · [Deceptive Design — Confirmshaming](https://www.deceptive.design/types/confirmshaming) · [Deceptive Design — Forced action](https://www.deceptive.design/types/forced-action)
