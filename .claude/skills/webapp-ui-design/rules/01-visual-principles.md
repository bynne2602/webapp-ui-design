# 01 · Nguyên tắc đồ họa (VIS)

Nền tảng chung của thiết kế đồ họa áp vào giao diện. Mắt người đọc bố cục trước khi đọc chữ: nhóm nào đi với nhóm nào, cái gì quan trọng nhất, đọc theo thứ tự nào. Các luật dưới đây trả lời ba câu đó.

---

## VIS-01 · Gestalt: gần nhau thì là một nhóm (proximity) — PHẢI
**Luật.** Khoảng cách *bên trong* một nhóm phải nhỏ hơn rõ rệt khoảng cách *giữa* các nhóm. Quy tắc thực hành: khoảng cách giữa nhóm ≥ 2 lần khoảng cách trong nhóm.
**Vì sao.** Người dùng hiểu quan hệ qua khoảng cách trước cả viền hay màu. Label cách đều input trên và input dưới thì không biết label thuộc ô nào.
**Đúng.** Label cách input của nó `space.1`–`space.2` (4–8px); giữa hai cặp label+input `space.5`–`space.6` (20–24px).
**Sai.** Mọi phần tử cách đều 16px; label nằm giữa hai ô.
**Kiểm.** Che chữ đi, chỉ nhìn khối: có thấy đúng số nhóm không?
**Nguồn.** [NN/g — Proximity Principle in Visual Design](https://www.nngroup.com/articles/gestalt-proximity/) · [NN/g — Group Form Elements Effectively Using White Space](https://www.nngroup.com/articles/form-design-white-space/)

## VIS-02 · Gestalt: giống nhau thì cùng loại (similarity) — PHẢI
**Luật.** Cùng chức năng → cùng hình thức (màu, cỡ, hình, kiểu chữ). Khác chức năng → khác ít nhất một thuộc tính dễ thấy.
**Đúng.** Mọi link trong đoạn văn cùng màu `color.text.link` + gạch chân; mọi nút phụ cùng kiểu outline.
**Sai.** Chữ xanh vừa là link vừa là nhãn trang trí; hai nút cùng cấp mà một nút đặc, một nút viền.
**Kiểm.** Liệt kê các "loại" phần tử trên màn; mỗi loại chỉ có một diện mạo.
**Nguồn.** [NN/g — Similarity Principle in Visual Design](https://www.nngroup.com/articles/gestalt-similarity/) · [NN/g — Principles of Visual Design](https://www.nngroup.com/articles/principles-visual-design/)

## VIS-03 · Gestalt: vùng chung, liên tục, khép kín, hình–nền, chung số phận — NÊN
**Luật.**
- *Vùng chung (common region)*: đặt nhóm vào cùng một nền/khung khi khoảng cách thôi chưa đủ (card, panel, hàng bảng có nền xen kẽ).
- *Liên tục (continuity)*: phần tử xếp trên một đường thẳng/đường cong được đọc là một chuỗi (stepper, timeline, carousel lộ nửa thẻ cuối báo còn nội dung).
- *Khép kín (closure)*: mắt tự lấp hình thiếu; dùng cho icon nét mảnh, không cần vẽ kín mọi đường.
- *Hình và nền (figure–ground)*: lớp nổi phải tách khỏi nền rõ (scrim sau modal, bóng/viền cho menu).
- *Chung số phận (common fate)*: phần tử chuyển động cùng hướng, cùng lúc được hiểu là một nhóm; đừng animate lẻ tẻ từng ô trong cùng nhóm.
**Sai.** Card lồng card lồng card (dùng vùng chung quá mức); modal không có scrim nên nội dung sau "lẫn" vào hộp thoại.
**Nguồn.** [NN/g — Common Region](https://www.nngroup.com/articles/common-region/) · [NN/g — Visual Design Glossary](https://www.nngroup.com/articles/visual-design-cheat-sheet/)

## VIS-04 · Phân cấp thị giác — PHẢI
**Luật.** Mỗi màn có thứ tự đọc rõ 1 → 2 → 3, tạo bằng **kích thước, độ đậm, màu, vị trí, khoảng trắng** (theo thứ tự hiệu lực thường gặp). Tối đa 3–4 cấp có thể phân biệt trên một màn.
**Đúng.** Tiêu đề trang `font.size.3xl` semibold → tiêu đề mục `xl` semibold → nội dung `base` regular → phụ chú `sm` màu `text.muted`.
**Sai.** Năm cỡ chữ chênh nhau 1–2px; tiêu đề, nhãn và nút cùng đậm như nhau nên không có gì nổi.
**Kiểm.** Nheo mắt (hoặc làm mờ ảnh chụp ~8px): thấy ngay cái quan trọng nhất? Thứ hai là gì?
**Nguồn.** [NN/g — Visual Hierarchy in UX: Definition](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)

## VIS-05 · Tương phản có chủ đích, một điểm nhấn chính — PHẢI
**Luật.** Mỗi vùng nhìn (một màn mobile, một khối hero desktop) chỉ có **một** hành động chính dùng `color.action.primary` đặc. Các hành động khác hạ cấp (tonal, outline, text). Tương phản phải đủ mạnh để thấy là cố ý: nếu hai thứ khác nhau thì khác hẳn, nếu giống thì giống hẳn.
**Đúng.** Hero: 1 nút đặc "Đặt lịch khám" + 1 link "Xem bảng giá".
**Sai.** Ba nút đặc cùng màu cạnh nhau; chữ xám 60% trên nền xám 80% "cho tinh tế".
**Kiểm.** Đếm nút đặc trong khung nhìn đầu tiên: phải = 1.
**Nguồn.** [NN/g — Principles of Visual Design (Contrast, Dominance)](https://www.nngroup.com/articles/principles-visual-design/) · [Material 3 — Buttons: Overview (chọn cấp nút)](https://m3.material.io/components/buttons/overview)

## VIS-06 · Căn lề và đường căn ẩn — PHẢI
**Luật.** Mọi phần tử phải bám vào một số ít đường căn chung (mép trái nội dung, mép cột, đường giữa). Ưu tiên căn trái cho nội dung đọc; căn giữa chỉ cho khối ngắn (hero 1–2 dòng, empty state). Không trộn căn giữa và căn trái trong cùng một cột.
**Đúng.** Tiêu đề, đoạn văn, nút trong hero cùng mép trái; ảnh bám mép cột 7–12.
**Sai.** Tiêu đề căn giữa, đoạn văn dài 5 dòng căn giữa, danh sách căn trái bên dưới; icon lệch 2–3px so với chữ.
**Kiểm.** Kẻ đường dọc qua mép trái các khối: số đường khác nhau càng ít càng tốt (≤ 3–4 trên desktop).
**Nguồn.** [NN/g — Principles of Visual Design](https://www.nngroup.com/articles/principles-visual-design/) · [CRAP principles — UW–Madison Design Lab](https://designlab.wisc.edu/resources/design-tips-and-tricks/crap-principles/)

## VIS-07 · Lặp lại và nhất quán — PHẢI
**Luật.** Lặp lại cùng giá trị token (khoảng cách, bo góc, cỡ chữ, màu) để tạo nhịp và giúp người dùng học một lần dùng nhiều lần. Nhất quán nội bộ (trong sản phẩm) trước, nhất quán ngoài (với quy ước nền tảng) sau — xem `UX-04 Jakob`.
**Đúng.** Mọi card bo `radius.lg`, padding `space.5`; mọi tiêu đề mục cùng kiểu.
**Sai.** Card trang chủ bo 12, trang chi tiết bo 20, modal bo 6; khoảng cách mục 48, 56, 64 lẫn lộn không theo thang.
**Nguồn.** [NN/g — 10 Usability Heuristics: #4 Consistency and Standards](https://www.nngroup.com/articles/ten-usability-heuristics/) · [CRAP principles](https://designlab.wisc.edu/resources/design-tips-and-tricks/crap-principles/)

## VIS-08 · Khoảng trắng là chủ động — PHẢI
**Luật.** Khoảng trắng là công cụ nhóm và nhấn, không phải chỗ thừa. Khoảng trắng xung quanh một phần tử làm nó quan trọng hơn. Mật độ chọn theo ngữ cảnh: marketing thoáng, công cụ chuyên nghiệp/bảng số liệu dày hơn (`fnd.density`), nhưng vẫn giữ thang.
**Đúng.** Section landing cách nhau `space.16`–`space.24` (64–96px) desktop, `space.12` (48px) mobile; trong card `space.4`–`space.6`.
**Sai.** Nhồi 6 khối thông tin vào màn đầu mobile; hoặc ngược lại, hero cao 100vh mà chỉ có một dòng chữ nhỏ.
**Nguồn.** [NN/g — Group Form Elements Effectively Using White Space](https://www.nngroup.com/articles/form-design-white-space/) · [NN/g — Visual Design Glossary (White space)](https://www.nngroup.com/articles/visual-design-cheat-sheet/)

## VIS-09 · Nhịp đọc F và Z — NÊN
**Luật.** Trang nhiều chữ được quét theo hình **F** (dòng đầu, rồi lề trái): đặt từ khóa ở đầu tiêu đề, đầu đoạn, đầu mục danh sách. Trang ít chữ, nhiều khối (landing, hero) đi theo **Z**: logo → điều hướng/CTA phụ → nội dung → CTA chính ở cuối đường chéo.
**Đúng.** Mục danh sách bắt đầu bằng danh từ chính: "Phí chuyển khoản: miễn phí".
**Sai.** Mỗi mục bắt đầu bằng "Bạn sẽ được..." khiến cột trái giống hệt nhau, không quét được.
**Nguồn.** [NN/g — F-Shaped Pattern of Reading on the Web](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/) · [NN/g — Text Scanning Patterns: Eyetracking Evidence](https://www.nngroup.com/articles/text-scanning-patterns-eyetracking/)

## VIS-10 · Cân bằng đối xứng và bất đối xứng — NÊN
**Luật.** *Đối xứng* tạo cảm giác ổn định, trang trọng (ngân hàng, chính phủ, trang đăng nhập). *Bất đối xứng* tạo động, hiện đại (landing sản phẩm, editorial) nhưng phải cân bằng bằng "trọng lượng thị giác": khối nhỏ đậm/màu cân với khối lớn nhạt; ảnh lớn bên phải cân với tiêu đề lớn + CTA bên trái.
**Đúng.** Hero 7/5 cột: chữ trái, ảnh phải; khoảng trắng phía chữ lớn hơn.
**Sai.** Tất cả nội dung dồn sang trái, nửa phải trống mà không có chủ ý; hoặc chia đôi 6/6 cho mọi section suốt trang (đơn điệu).
**Nguồn.** [NN/g — Principles of Visual Design (Balance)](https://www.nngroup.com/articles/principles-visual-design/)

## VIS-11 · Tỷ lệ: thang modular, tỷ lệ ảnh, tỷ lệ vàng — NÊN
**Luật.**
- Kích thước (chữ, khoảng cách) lấy từ **thang có tỷ lệ cố định** thay vì số tuỳ ý. Thang chữ hay dùng: 1.2 (minor third) cho app dày, 1.25 (major third) mặc định, 1.333 (perfect fourth) cho marketing.
- Ảnh dùng số ít tỷ lệ chuẩn và giữ nhất quán trong một danh sách: 1:1 (avatar, sản phẩm), 4:3 / 3:2 (ảnh nội dung), 16:9 (video, hero), 4:5 (ảnh dọc mobile). Đặt `aspect-ratio` để tránh nhảy layout.
- Tỷ lệ vàng (≈1.618) chỉ là một lựa chọn thang, **không** phải luật thẩm mỹ bắt buộc; dùng được cho chia cột 62/38 hoặc thang chữ marketing.
**Sai.** Lưới sản phẩm trộn ảnh vuông và ảnh 16:9; ảnh tự co giãn theo nội dung khiến hàng card lệch.
**Nguồn.** [A List Apart — More Meaningful Typography (Tim Brown, modular scale)](https://www.alistapart.com/article/more-meaningful-typography) · [web.dev — Cumulative Layout Shift](https://web.dev/articles/cls)

## VIS-12 · Điểm nhìn đầu tiên trả lời "đây là gì, cho ai, làm gì tiếp" — PHẢI
**Luật.** Khung nhìn đầu (above the fold) của trang công khai phải có: tên/giá trị cụ thể (không chung chung), một CTA chính, một tín hiệu tin cậy thật (nếu có). App: màn đầu là nhiệm vụ chính, không phải lời chào.
**Sai.** "Nâng tầm trải nghiệm của bạn" + ảnh trừu tượng; người dùng không biết sản phẩm bán gì.
**Nguồn.** [NN/g — Trustworthiness in Web Design: 4 Credibility Factors](https://www.nngroup.com/articles/trustworthy-design/)

---
Ảnh minh họa: `examples/vis-proximity.webp`, `examples/vis-hierarchy.webp`, `examples/vis-alignment.webp`, `examples/vis-one-accent.webp`.
