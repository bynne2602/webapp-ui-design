# Workflow: generate-landing-page — hero → proof → CTA

**Input:** sản phẩm, đối tượng, mục tiêu chuyển đổi · **Engine:** `show lay.landing-page`, `sty.*`, `ptn.pricing` · **Output:** dàn section + copy + code

## Bước

1. `uid show lay.landing-page --form-factor desktop --industry <ind>` → thứ tự section, ưu tiên nội dung.
2. **Chọn hướng thiết kế có lý do** (`references/design-directions.md`): ngành + cảm giác → preset (`editorial`, `warm-commerce`, `luxe`, `dark-tech`, `playful`, `clinical`…). Style chi tiết: `uid show sty.<style>`. Ngành: `uid show ind.<ind>` → `must_have` (giờ mở cửa, giá có thuế, phí công khai…) quan trọng hơn mọi hiệu ứng.
3. **Viết copy trước khi code** (đúng một mục tiêu chuyển đổi):
   - H1 ≤ 10 từ nói kết quả cho người dùng, không nói tính năng.
   - Mô tả 1–2 câu: cho ai, khác gì.
   - CTA chính là động từ + giá trị (“Dùng thử miễn phí 14 ngày”), CTA phụ nhẹ hơn (“Xem demo”).
   - Bằng chứng: số liệu thật, logo được phép dùng, testimonial có tên + chức danh. **Không bịa số liệu/khách hàng** — để placeholder rõ ràng `[Số khách hàng]`.
4. **Dàn section theo ngành, không theo khuôn SaaS** — `uid search "section <nhu cầu>" --kind pattern` trả `ptn.section-*` (hero, logo-cloud, bento, feature-tabs, zigzag, how-it-works, stats, testimonials, comparison, faq, cta-band, menu, booking-widget, tracking, configurator, donation, locations, pricing-calculator…). Ví dụ: nhà hàng = hero có giờ/địa chỉ → menu HTML → đặt bàn → chi nhánh; logistics = ô tra vận đơn là hero. Xem `examples/golden/`. Tránh `anti.ai-generic-look` (hero gradient + 3 card giống nhau + số liệu bịa).
4b. **Header / footer / popup**: `cmp.navbar` (+ `ptn.sticky-header`, `cmp.mega-menu` khi > 7 mục), `cmp.footer`. Popup chỉ khi có lý do và theo `ptn.popup-strategy` (không bật khi vừa vào trang — `anti.popup-on-load`; tần suất; đóng được bằng Esc). Cookie: `cmp.cookie-consent` với nút từ chối ngang hàng.
5. **SEO & hiệu năng:** một `h1`, title ≤ 60 ký tự, meta description ≤ 155, OG image, ảnh hero `fetchpriority=high` không lazy, ảnh dưới màn đầu `loading=lazy`, LCP < 2.5s (`plt.web`).
6. **Motion:** `mot.scroll-reveal` tối đa một kiểu reveal, không áp cho màn đầu, có fallback (`mot.reduced-motion`). Không carousel tự chạy (`anti.auto-advancing-carousel`), không scroll-jacking.
7. **Responsive:** 390px — CTA chính nằm trong màn đầu, ảnh hero xuống dưới chữ.
8. **Code bằng bộ kit** (`kit/README.md`): `kit.css` + `kit.js` + `kit/icons.svg`, chỉ thêm CSS bố cục riêng của trang bằng token. Nội dung mẫu tiếng Việt: `references/vietnamese-content.md`.
9. **Vòng critique**: `uid critique page.html` → sửa → mở ảnh, trả lời 8 câu `references/visual-rubric.md` → chạy lại (≤ 3 vòng). Rồi checklist (`references/output-contract.md`).

## Bằng chứng tham khảo
`uid refs lay.landing-page`, collection theo ngành trong `references/collections/` (restaurants, hotels, legal, nonprofit, fitness, logistics, automotive, government, navigation, footers, heroes, popups). Reference là link tới site thật — học cấu trúc, không lấy logo/ảnh/chữ.
