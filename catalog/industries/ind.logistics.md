---
id: ind.logistics
kind: industry
name: Logistics & Transportation
name_vi: Logistics / vận tải
aliases:
- shipping
- freight
- courier
- 3pl
- giao hàng
- vận chuyển
- chuyển phát
summary: 'Tools first: tracking and quotes on the homepage, audience split (shipper/carrier/driver), real product UI over stock trucks.'
summary_vi: 'Công cụ trước: tra vận đơn và báo giá ngay trang chủ, tách lối theo đối tượng (chủ hàng/nhà xe/tài xế), UI sản phẩm thật thay ảnh
  xe stock.'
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
- logistics
tags:
- industry
- logistics
- b2b
use_when:
- chuyển phát, vận tải, kho bãi, nền tảng freight
avoid_when:
- —
related:
- cmp.timeline
- ptn.section-tracking
- sty.corporate-trust
anti_patterns:
- anti.ai-generic-look
sources:
- title: Blend — Best logistics website examples
  url: https://www.blendb2b.com/blog/best-logistics-and-transportation-website-examples
  type: article
  accessed: '2026-11-28'
- title: webapp-ui-design — nghiên cứu ngành 11/2026
  url: own:docs/research/industries.md
  type: own
  accessed: '2026-11-28'
maintainers:
- '@bynne2602'
user_expectations:
- tra mã vận đơn trong 1 bước
- báo giá nhanh
- biết đối tượng nào vào đâu
- trạng thái thời gian thực
trust_signals:
- mạng lưới/số tuyến có nguồn
- khách hàng doanh nghiệp
- chứng nhận an toàn/bảo mật
- hỗ trợ nhiều kênh
data_density: comfortable
color_semantics:
  trạng thái lô hàng: 'đúng/chậm/sự cố: chữ + icon + màu status'
must_have_patterns:
- ptn.section-tracking
- ptn.section-pricing-calculator
- ptn.section-how-it-works
forbidden:
- giấu tra cứu trong menu
- ảnh container stock thay sản phẩm
industry_constraints:
  cmp.navbar:
    notes:
    - 'variant audience split: Chủ hàng / Nhà xe / Tài xế (Schneider, C.H. Robinson)'
checklist:
- Tra cứu ở hero
- Tách lối đối tượng
- UI thật
---

# Logistics & Transportation · Logistics / vận tải

## Tổng quan

Công cụ trước: tra vận đơn và báo giá ngay trang chủ, tách lối theo đối tượng (chủ hàng/nhà xe/tài xế), UI sản phẩm thật thay ảnh xe stock.

## Khi nào dùng / không dùng

**Dùng khi**

- chuyển phát, vận tải, kho bãi, nền tảng freight

**Không dùng khi**

- —

## Giải phẫu & biến thể

**Người dùng kỳ vọng:**
- tra mã vận đơn trong 1 bước
- báo giá nhanh
- biết đối tượng nào vào đâu
- trạng thái thời gian thực

**Tín hiệu tin cậy:**
- mạng lưới/số tuyến có nguồn
- khách hàng doanh nghiệp
- chứng nhận an toàn/bảo mật
- hỗ trợ nhiều kênh

**Mật độ dữ liệu:** comfortable

**Ngữ nghĩa màu:** trạng thái lô hàng: đúng/chậm/sự cố: chữ + icon + màu status

**Pattern bắt buộc:** `ptn.section-tracking`, `ptn.section-pricing-calculator`, `ptn.section-how-it-works`

**Cấm:**
- giấu tra cứu trong menu
- ảnh container stock thay sản phẩm

## Theo nền tảng

Không có khác biệt đáng kể giữa nền tảng. Áp quy ước của nền tảng đích (`plt.*`) khi port.

## Trạng thái

Không áp dụng trực tiếp; xem trạng thái ở các component liên quan.

## Accessibility

- Theo `a11y.wcag-22-aa`.

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Tra cứu ở hero
- [ ] Tách lối đối tượng
- [ ] UI thật

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ind.logistics --all`.
