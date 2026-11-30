# 17 · Hành vi người dùng: đọc, chú ý, quyết định, tin tưởng (BHV)

Luật thiết kế tốt dựa trên cách người ta **thật sự** dùng màn hình, không dựa trên cách ta mong họ dùng. Mỗi mục dưới đây tóm tắt một phát hiện có nghiên cứu (eyetracking, thử nghiệm người dùng, thí nghiệm hành vi), rồi nói rõ **áp dụng vào UI** thế nào. Số liệu được ghi kèm nguồn; nghiên cứu nào bị tranh cãi thì ghi rõ.

Các luật UX (Fitts, Hick, Jakob, Miller…) ở `05-ux-laws.md`; file này là lớp "vì sao" bên dưới các luật đó.

---

## BHV-01 · Người dùng quét, không đọc — PHẢI
**Phát hiện.** Trên web, người dùng đọc trung bình chỉ khoảng 20–28% số chữ trên một trang. Eyetracking của NN/g thấy nhiều kiểu quét: **chữ F** (đọc dòng đầu, một dòng ngắn hơn, rồi lướt dọc mép trái), **bánh nhiều lớp** (chỉ đọc các tiêu đề), **điểm rời** (tìm từ khoá, số, link), và **đọc kỹ** khi đã quyết định quan tâm. Kiểu chữ F xuất hiện khi trang không có cấu trúc giúp người dùng quét.
**Áp dụng vào UI.**
- Tiêu đề và tiêu đề phụ tự đủ nghĩa; người chỉ đọc chúng vẫn hiểu trang (kiểu "bánh nhiều lớp").
- 2 từ đầu của tiêu đề, mục danh sách, nhãn link mang thông tin chính ("Phí giao hàng: miễn phí từ 300.000₫", không phải "Thông tin về phí giao hàng").
- Đoạn ngắn 2–4 dòng, danh sách gạch đầu dòng, số viết bằng chữ số, in đậm có chọn lọc.
- Không đặt thông tin quan trọng ở giữa đoạn văn dài.
**Sai.** Khối giới thiệu 9 dòng không tiêu đề phụ; nút "Tìm hiểu thêm" lặp 6 lần.
**Nguồn.** [NN/g — How Little Do Users Read?](https://www.nngroup.com/articles/how-little-do-users-read/) · [NN/g — F-Shaped Pattern of Reading on the Web: Misunderstood, But Still Relevant](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/) · [NN/g — Text Scanning Patterns: Eyetracking Evidence](https://www.nngroup.com/articles/text-scanning-patterns-eyetracking/)

## BHV-02 · Chú ý tập trung ở màn đầu và nửa trái, nhưng người dùng vẫn cuộn — PHẢI
**Phát hiện.** Eyetracking của NN/g (2018): khoảng 57% thời gian xem nằm ở màn đầu, khoảng 74% ở hai màn đầu tiên; người dùng **có cuộn** nếu màn đầu cho họ lý do. Theo chiều ngang, phần lớn thời gian nhìn rơi vào nửa trái màn hình (với ngôn ngữ đọc trái sang phải).
**Áp dụng vào UI.**
- Màn đầu trả lời: đây là gì, cho ai, làm gì tiếp (một nút chính). Không để màn đầu chỉ là ảnh và khẩu hiệu.
- Có tín hiệu còn nội dung phía dưới (nội dung tiếp ló lên ở đáy màn); tránh hero cao đúng 100% màn với đáy phẳng ("ảo giác hết trang").
- Thông tin và điều hướng quan trọng căn trái; cột phải dành cho thông tin phụ.
- Thứ tự section theo mức quan tâm giảm dần.
**Nguồn.** [NN/g — Scrolling and Attention](https://www.nngroup.com/articles/scrolling-and-attention/) · [NN/g — Horizontal Attention Leans Left](https://www.nngroup.com/articles/horizontal-attention-leans-left/) · [NN/g — The Illusion of Completeness](https://www.nngroup.com/articles/illusion-of-completeness/)

## BHV-03 · Người dùng bỏ qua thứ trông giống quảng cáo — PHẢI
**Phát hiện.** "Banner blindness": người dùng tránh nhìn vùng trông như quảng cáo (khung ở mép phải, banner ngang có nhiều màu, vùng có hoạt ảnh), kể cả khi vùng đó chứa thông tin thật.
**Áp dụng vào UI.**
- Thông tin quan trọng (giá, khuyến mãi thật, cảnh báo) viết bằng chữ HTML trong luồng nội dung, cùng phong cách với trang, không nhét trong ảnh banner.
- Không làm thông báo hệ thống giống quảng cáo (màu chói, nhấp nháy).
- Bộ dữ liệu của dự án ghi nhận lỗi này nhiều ở site Việt Nam: giá, lịch, ưu đãi nằm trong ảnh banner (`docs/dataset/visual-notes.jsonl`).
**Nguồn.** [NN/g — Banner Blindness Revisited](https://www.nngroup.com/articles/banner-blindness-old-and-new-findings/)

## BHV-04 · Người dùng đi theo "mùi thông tin" — PHẢI
**Phát hiện.** Theo thuyết tìm kiếm thông tin (information foraging), người dùng chọn link nào hứa hẹn gần đích nhất và bỏ đi khi "mùi" yếu. Nhãn mơ hồ, nhãn kiểu nội bộ công ty làm họ đoán sai hoặc rời trang.
**Áp dụng vào UI.**
- Nhãn menu, nút, link dùng từ của người dùng, cụ thể ("Bảng giá", "Theo dõi đơn hàng"), không dùng từ thương hiệu ("Hệ sinh thái", "Khám phá").
- Trang đích lặp lại đúng chữ của link đã bấm trong tiêu đề, để người dùng biết mình đến đúng chỗ.
- Danh mục có ví dụ con ("Đồ uống: cà phê, trà, nước ép").
**Nguồn.** [NN/g — Information Scent](https://www.nngroup.com/articles/information-scent/)

## BHV-05 · Quyết định: ít lựa chọn rõ ràng hơn nhiều lựa chọn ngang nhau — NÊN
**Phát hiện.**
- Thí nghiệm mứt nổi tiếng (Iyengar & Lepper, 2000): quầy 24 vị thu hút nhiều người hơn nhưng tỷ lệ mua thấp hơn quầy 6 vị. **Lưu ý:** phân tích tổng hợp sau đó (Scheibehenne và cộng sự, 2010) thấy hiệu ứng "quá tải lựa chọn" trung bình gần bằng 0 và phụ thuộc mạnh vào bối cảnh: nó xuất hiện khi các lựa chọn khó so sánh và người chọn không có sẵn sở thích.
- **Mặc định** có sức nặng rất lớn: tỷ lệ đồng ý hiến tạng chênh hàng chục điểm phần trăm giữa các nước chỉ vì mặc định là "đồng ý" hay "không" (Johnson & Goldstein, 2003).
- **Neo** (anchoring): con số thấy trước ảnh hưởng tới đánh giá con số sau (Tversky & Kahneman, 1974).
**Áp dụng vào UI.**
- Bảng giá 2–4 gói, đánh dấu một gói gợi ý có lý do ("Phù hợp nhóm 5–20 người"), cột tính năng so sánh được.
- Lựa chọn nhiều (sản phẩm, mẫu) thì cho bộ lọc, sắp xếp, so sánh, thay vì cắt bớt.
- Mặc định là lựa chọn **có lợi cho người dùng** (gói hợp nhu cầu, không tự tick nhận quảng cáo, không tự thêm bảo hiểm vào giỏ).
- Không dùng neo giá giả (giá gốc gạch ngang chưa từng bán) hay gói mồi vô lý để ép chọn: đó là dark pattern (BHV-12).
**Nguồn.** [Iyengar & Lepper (2000), When choice is demotivating, JPSP](https://doi.org/10.1037/0022-3514.79.6.995) · [Scheibehenne, Greifeneder & Todd (2010), Can there ever be too many options? A meta-analytic review of choice overload, JCR](https://doi.org/10.1086/651235) · [Johnson & Goldstein (2003), Do defaults save lives?, Science](https://doi.org/10.1126/science.1091721) · [Tversky & Kahneman (1974), Judgment under uncertainty: Heuristics and biases, Science](https://doi.org/10.1126/science.185.4157.1124) · `05-ux-laws.md` UX-03.

## BHV-06 · Cách cầm điện thoại quyết định chỗ đặt nút — NÊN
**Phát hiện.** Quan sát 1.333 người dùng phone ngoài đời (Hoober, 2013): khoảng 49% cầm một tay, 36% đỡ bằng một tay và chạm bằng tay kia, 15% cầm hai tay; người dùng đổi cách cầm liên tục. Nghiên cứu sau của cùng tác giả cho thấy người dùng chạm chính xác hơn ở vùng giữa màn và kém hơn ở các góc, và thường thích nhìn và chạm vào giữa màn.
**Áp dụng vào UI.**
- Hành động chính đặt ở vùng giữa đến dưới màn, rộng đủ để chạm (nút rộng hết bề ngang trong form).
- Thanh tab dưới cho điều hướng chính của app; nút trên góc trái trên cùng chỉ cho hành động ít dùng (quay lại, đóng).
- Vùng chạm ở góc và mép cần lớn hơn và cách xa nhau hơn.
- Hành động phá huỷ không đặt sát hành động chính.
**Nguồn.** [Steven Hoober — How Do Users Really Hold Mobile Devices? (UXmatters, 2013)](https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php) · [Steven Hoober — Design for Fingers, Touch, and People, Part 1 (UXmatters, 2017)](https://www.uxmatters.com/mt/archives/2017/03/design-for-fingers-touch-and-people-part-1.php) · `16-responsive.md` RSP-07.

## BHV-07 · Tin tưởng được xây bằng chi tiết thật — PHẢI
**Phát hiện.** NN/g xác định 4 yếu tố tạo tin tưởng: thiết kế chỉn chu, công khai thông tin (giá, phí, chính sách), nội dung đầy đủ và cập nhật, kết nối với phần còn lại của web (đánh giá, báo chí, có thật). Người dùng mất tin rất nhanh khi gặp lỗi chính tả, link hỏng, ảnh stock, giá ẩn.
**Áp dụng vào UI.**
- Hiện giá, phí ship, thời gian giao, chính sách đổi trả **trước** khi người dùng phải nhập thông tin.
- Thông tin liên hệ thật: địa chỉ, hotline, giờ làm việc; với site Việt Nam thêm thông tin pháp lý (tên công ty, MST/ĐKKD) ở footer.
- Đánh giá có tên, ngày, ảnh thật; số liệu có nguồn; logo khách hàng là khách hàng thật (`10-anti-ai.md` AI-08).
- Ở form thanh toán: dấu hiệu bảo mật đặt sát ô nhập thẻ, đơn vị thanh toán quen thuộc.
**Nguồn.** [NN/g — Trustworthiness in Web Design: 4 Credibility Factors](https://www.nngroup.com/articles/trustworthy-design/) · [Baymard — Cart & Checkout abandonment reasons](https://baymard.com/blog/cart-abandonment-rate)

## BHV-08 · Form: mỗi trường là một lý do để bỏ đi — PHẢI
**Phát hiện.**
- Baymard tổng hợp nhiều nghiên cứu: tỷ lệ bỏ giỏ hàng trung bình khoảng 70%; nhóm lý do lớn là chi phí phát sinh, bắt tạo tài khoản, quy trình dài/phức tạp, không thấy tổng tiền trước.
- Thử nghiệm của Luke Wroblewski (2009): kiểm lỗi tại chỗ (sau khi rời ô) giúp tăng tỷ lệ hoàn thành và giảm thời gian điền so với chỉ báo lỗi khi bấm gửi.
**Áp dụng vào UI.**
- Bỏ mọi trường không thật cần; gộp họ tên một ô nếu không cần tách; cho mua không cần tài khoản.
- Báo lỗi khi rời ô (không khi đang gõ), nói cách sửa, giữ dữ liệu đã nhập (`06-components-patterns.md` CMP-01).
- Hiện tổng tiền và phí từ sớm; nhớ địa chỉ; dùng `autocomplete` đúng để trình duyệt điền sẵn.
**Nguồn.** [Baymard — Cart Abandonment Rate statistics](https://baymard.com/blog/cart-abandonment-rate) · [Luke Wroblewski — Inline Validation in Web Forms (A List Apart, 2009)](https://alistapart.com/article/inline-validation-in-web-forms/) · [NN/g — Website Forms Usability: Top 10 Recommendations](https://www.nngroup.com/articles/web-form-design/)

## BHV-09 · Chờ đợi: cảm giác về tốc độ quan trọng như tốc độ thật — PHẢI
**Phát hiện.** Ba mốc kinh điển: 0,1 giây thấy như tức thì; 1 giây còn giữ mạch suy nghĩ; 10 giây là giới hạn giữ chú ý. Với chờ > 1s cần chỉ báo; > 10s cần tiến độ có phần trăm/thời gian và cho làm việc khác. Skeleton screen hợp với nội dung có cấu trúc biết trước, tải dưới ~10 giây.
**Áp dụng vào UI.** Phản hồi ngay khi bấm (trạng thái pressed, nút chuyển sang loading); skeleton giữ đúng bố cục để không nhảy; cập nhật lạc quan cho thao tác nhỏ (thích, lưu) kèm hoàn tác nếu lỗi.
**Nguồn.** [NN/g — Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/) · [NN/g — Progress Indicators Make a Slow System Less Insufferable](https://www.nngroup.com/articles/progress-indicators/) · [NN/g — Skeleton Screens 101](https://www.nngroup.com/articles/skeleton-screens/)

## BHV-10 · Người dùng mang kỳ vọng từ site khác — PHẢI
**Phát hiện.** Mô hình tư duy (mental model) của người dùng được hình thành từ những site họ dùng nhiều nhất. Khi giao diện khác kỳ vọng (logo không về trang chủ, giỏ hàng không ở góc phải trên, link không trông như link), họ mất thời gian và đổ lỗi cho mình.
**Áp dụng vào UI.** Giữ quy ước: logo trái về trang chủ, tìm kiếm và giỏ ở phần trên bên phải, link có gạch chân hoặc màu rõ, nút trông bấm được. Sáng tạo ở nội dung và hình ảnh, không ở vị trí điều khiển cơ bản. Trên mobile: quy ước của iOS/Android (`12-design-systems.md`).
**Nguồn.** [NN/g — Mental Models](https://www.nngroup.com/articles/mental-models/) · [NN/g — Jakob's Law of Internet User Experience](https://www.nngroup.com/videos/jakobs-law-internet-ux/) · `05-ux-laws.md` UX-04.

## BHV-11 · Người dùng sẽ mắc lỗi: thiết kế để phòng và để sửa — PHẢI
**Phát hiện.** Lỗi có hai loại: **trượt** (slip: định làm đúng nhưng thao tác sai, do vội, do nút sát nhau) và **nhầm** (mistake: hiểu sai cách hệ thống hoạt động). Trượt cần ràng buộc và hoàn tác; nhầm cần giao diện nói rõ hơn.
**Áp dụng vào UI.** Hoàn tác thay cho hộp xác nhận với thao tác đảo ngược được; xác nhận có gõ tên với thao tác không đảo ngược; tách xa nút phá huỷ; giá trị mặc định an toàn; chặn định dạng sai ngay ở ô nhập (`inputmode`, mặt nạ ngày).
**Nguồn.** [NN/g — Preventing User Errors: Avoiding Unconscious Slips](https://www.nngroup.com/articles/slips/) · [NN/g — Preventing User Errors: Avoiding Conscious Mistakes](https://www.nngroup.com/articles/user-mistakes/)

## BHV-12 · Không lợi dụng điểm yếu nhận thức (dark pattern) — PHẢI
**Phát hiện.** Khảo sát tự động khoảng 11.000 site thương mại (Mathur và cộng sự, 2019) tìm thấy hơn 1.800 trường hợp dark pattern như đếm ngược giả, khan hiếm giả, thông báo "ai đó vừa mua" bịa. Cơ quan Thương mại Liên bang Mỹ (FTC, 2022) xếp nhiều kiểu trong số đó là hành vi lừa dối.
**Áp dụng vào UI.** Không: đếm ngược tự reset, "chỉ còn 2 sản phẩm" không có thật, tự tick đồng ý, nút huỷ đăng ký bị giấu, xác nhận gây xấu hổ ("Không, tôi không thích tiết kiệm"), phí lộ ra ở bước cuối. Huỷ phải dễ như đăng ký. Chi tiết: `05-ux-laws.md` UX-10.
**Nguồn.** [Mathur et al. (2019), Dark Patterns at Scale: Findings from a Crawl of 11K Shopping Websites](https://arxiv.org/abs/1907.07032) · [FTC (2022) — Bringing Dark Patterns to Light](https://www.ftc.gov/reports/bringing-dark-patterns-light) · [Deceptive Design — Types](https://www.deceptive.design/types)

## BHV-13 · Người dùng Việt Nam: đặc điểm cần tính — NÊN
Các điểm dưới đây là **quan sát** từ bộ dữ liệu site Việt Nam của dự án và thực tế thị trường; con số thị trường thay đổi hằng năm, kiểm bản mới ở DataReportal trước khi trích.
- **Dùng phone là chính**: thiết kế phone trước; nhiều site Việt chỉ thu nhỏ bản desktop trên phone (ghi nhận ở báo điện tử, sàn, trang pháp luật) và đó là lỗi cần tránh.
- **Kênh liên hệ quen thuộc**: hotline hiển thị ở header, nút Zalo/Messenger. Gom thành **một** nút liên hệ nổi, không xếp 3–4 nút nổi chồng nhau che nội dung (lỗi hay gặp trong dữ liệu).
- **Thanh toán**: hỗ trợ COD, chuyển khoản/QR, ví điện tử; hiển thị rõ ngay ở trang sản phẩm.
- **Giá và số**: `1.250.000₫`, ngày `29/11/2026`, giờ 24h (`02-typography.md` TYP-06).
- **Tin tưởng**: thông tin doanh nghiệp, giấy phép, chính sách đổi trả ở footer; cảnh báo giả mạo thường trực với ngân hàng, tuyển dụng (ghi nhận ở site ngân hàng và tuyển dụng trong dữ liệu).
- **Chữ trong ảnh banner** rất phổ biến ở site Việt: không đọc được bằng trình đọc màn hình, không dịch được, mờ trên phone. Viết bằng HTML.
**Nguồn.** [DataReportal — Digital 2024: Vietnam](https://datareportal.com/reports/digital-2024-vietnam) · bộ dữ liệu `docs/dataset/visual-notes.jsonl` · `references/vietnamese-ui.md`.

## BHV-14 · Kiểm chứng bằng người dùng thật, không đoán — NÊN
- Thử nghiệm định tính 5 người mỗi vòng tìm được phần lớn vấn đề khả dụng lớn; làm nhiều vòng nhỏ tốt hơn một vòng lớn.
- A/B test cần đủ mẫu và chạy đủ chu kỳ; đừng dừng khi vừa thấy "thắng".
- Số liệu phân tích (analytics) cho biết **cái gì** xảy ra; quan sát người dùng cho biết **vì sao**.
**Nguồn.** [NN/g — Why You Only Need to Test with 5 Users](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/) · [NN/g — A/B Testing 101](https://www.nngroup.com/articles/ab-testing/) · [NN/g — When to Use Which User-Experience Research Methods](https://www.nngroup.com/articles/which-ux-research-methods/)

---

## Đối chiếu nhanh: hành vi → luật thiết kế
| Hành vi | Hệ quả thiết kế | Luật liên quan |
|---|---|---|
| Quét, không đọc | tiêu đề tự đủ nghĩa, chữ đầu mang thông tin | BHV-01, TYP-03, CNT-04 |
| Chú ý ở màn đầu, nửa trái | 1 điểm nhấn trong màn đầu, căn trái | BHV-02, VIS-05, VIS-12 |
| Né thứ giống quảng cáo | thông tin quan trọng viết bằng chữ, trong luồng | BHV-03, AI-* |
| Đi theo mùi thông tin | nhãn bằng từ người dùng | BHV-04, CNT-02 |
| Mặc định có sức nặng | mặc định có lợi cho người dùng | BHV-05, UX-10 |
| Cầm phone một tay | nút chính ở vùng dưới, tab dưới | BHV-06, RSP-07 |
| Tin vào chi tiết thật | giá, phí, liên hệ, pháp lý hiển thị sớm | BHV-07, AI-08 |
| Bỏ đi khi form dài | ít trường, lỗi tại chỗ | BHV-08, CMP-01 |
| Ghét chờ | phản hồi < 0,1s, skeleton | BHV-09, UX-07 |
| Mang kỳ vọng từ site khác | giữ quy ước vị trí | BHV-10, UX-04 |
| Mắc lỗi | hoàn tác, ràng buộc | BHV-11, UX-01 |
