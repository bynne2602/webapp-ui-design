# 01 — Landing SaaS

Entity: `lay.landing-page`, `cmp.top-app-bar`, `cmp.button`, `cmp.card`, `ptn.pricing`, `cmp.accordion` (FAQ bằng `<details>`), `mot.scroll-reveal`, `sty.minimal`.

## Checklist
- [x] 1 CTA chính mỗi vùng (header, hero, pricing, cuối trang)
- [x] Chỉ token (`var(--…)`), không mã màu rời
- [x] Skip link, focus-visible, `lang="vi"`, mockup có `role="img"` + mô tả
- [x] Reveal tắt khi `prefers-reduced-motion`; nội dung hiện sẵn nếu không có IntersectionObserver
- [x] Giá có ₫ và dấu chấm phân cách nghìn
- [x] `uid check ux` 0 lỗi; 390px không tràn ngang
- [ ] Ảnh sản phẩm thật — đang dùng mockup vẽ bằng CSS
