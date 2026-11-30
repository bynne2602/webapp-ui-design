---
id: ind.ecommerce
kind: industry
name: E-commerce
name_vi: Thương mại điện tử
aliases:
- online store
- shop
- retail
- bán hàng online
summary: 'Find → evaluate → buy fast: strong search/filter, rich product pages, transparent costs, flexible payment.'
summary_vi: 'Tìm → đánh giá → mua nhanh: tìm/lọc mạnh, trang sản phẩm đầy đủ, chi phí minh bạch, thanh toán linh hoạt.'
status: reviewed
version: 1
updated: '2026-11-28'
surfaces:
- website
- web-app
- pwa
- native-app
- desktop-app
platforms:
- any
form_factors:
- any
industries:
- ecommerce
tags:
- industry
- ecommerce
- conversion
use_when:
- bán lẻ online, marketplace
avoid_when:
- —
related:
- lay.product-detail
- ptn.checkout
- cmp.carousel
- cmp.image
anti_patterns:
- anti.hidden-costs
- anti.forced-account-creation
- anti.confirmshaming
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: Baymard — UX research library
  url: https://baymard.com/research
  type: research
  accessed: '2026-11-28'
  note: Thư viện nghiên cứu UX thương mại điện tử (phần chi tiết trả phí).
maintainers:
- '@bynne2602'
user_expectations:
- tìm kiếm có gợi ý, lọc theo giá/size/màu
- ảnh lớn zoom được, đánh giá có ảnh
- phí ship và ngày giao biết trước
- mua không cần tài khoản, COD/QR/ví
trust_signals:
- đánh giá thật + số lượng
- chính sách đổi trả rõ
- thông tin doanh nghiệp, đã đăng ký Bộ Công Thương (VN)
- thanh toán an toàn
regulations:
- 'Nghị định thương mại điện tử (VN): thông báo website với Bộ Công Thương'
- quy định quảng cáo giá phải gồm thuế/phí bắt buộc
data_density: comfortable
color_semantics:
  giá giảm: đỏ/cam + giá gốc gạch ngang
  hết hàng: xám + chữ “Hết hàng”
must_have_patterns:
- ptn.search-filter
- ptn.checkout
- ptn.empty-state
- ptn.loading-state
forbidden:
- phí ẩn xuất hiện ở bước cuối
- đồng hồ đếm ngược giả tạo khẩn cấp
- đánh dấu sẵn mua thêm bảo hiểm/quà
industry_constraints:
  layout:
    notes:
    - 'PDP: giá + phí ship + ngày giao ở buy box'
checklist:
- Phí biết trước
- Mua khách
- COD/QR
---

# E-commerce · Thương mại điện tử

## Tổng quan

Tìm → đánh giá → mua nhanh: tìm/lọc mạnh, trang sản phẩm đầy đủ, chi phí minh bạch, thanh toán linh hoạt.

## Khi nào dùng / không dùng

**Dùng khi**

- bán lẻ online, marketplace

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- tìm kiếm có gợi ý, lọc theo giá/size/màu
- ảnh lớn zoom được, đánh giá có ảnh
- phí ship và ngày giao biết trước
- mua không cần tài khoản, COD/QR/ví

**Tín hiệu tin cậy:**
- đánh giá thật + số lượng
- chính sách đổi trả rõ
- thông tin doanh nghiệp, đã đăng ký Bộ Công Thương (VN)
- thanh toán an toàn

**Quy định cần biết:**
- Nghị định thương mại điện tử (VN): thông báo website với Bộ Công Thương
- quy định quảng cáo giá phải gồm thuế/phí bắt buộc

**Mật độ dữ liệu:** comfortable

**Ngữ nghĩa màu:** giá giảm: đỏ/cam + giá gốc gạch ngang; hết hàng: xám + chữ “Hết hàng”

**Pattern bắt buộc:** `ptn.search-filter`, `ptn.checkout`, `ptn.empty-state`, `ptn.loading-state`

**Cấm:**
- phí ẩn xuất hiện ở bước cuối
- đồng hồ đếm ngược giả tạo khẩn cấp
- đánh dấu sẵn mua thêm bảo hiểm/quà

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Phí biết trước
- [ ] Mua khách
- [ ] COD/QR

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.ecommerce --all`.
