---
id: cmp.chart
kind: component
name: Chart
name_vi: Biểu đồ
aliases:
- graph
- data viz
- visualization
- line chart
- bar chart
summary: Visual encoding of quantitative data; choose the form by the question, label directly, keep color semantic.
summary_vi: Mã hóa dữ liệu định lượng bằng hình; chọn loại biểu đồ theo câu hỏi, ghi nhãn trực tiếp, màu có ngữ nghĩa.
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
input_modes:
- touch
- pointer
- keyboard
themes:
- light
- dark
- high-contrast
tags:
- data
- dashboard
- dataviz
use_when:
- xu hướng theo thời gian (line)
- so sánh hạng mục (bar)
- tỷ trọng ≤ 5 phần (stacked bar/donut)
avoid_when:
- 1 con số → cmp.stat-tile
- bảng chính xác từng giá trị → cmp.data-table
- pie > 5 lát, 3D
related:
- fnd.data-viz-color
- cmp.stat-tile
- lay.saas-dashboard
- ind.fintech
anti_patterns:
- anti.color-only-status
- anti.chart-junk
tokens:
- color.data.1
- color.data.2
- color.data.3
- color.data.4
a11y:
- màu series ≥ 3:1 với nền; thêm nét đứt/marker để không phụ thuộc màu
- có bảng dữ liệu hoặc mô tả thay thế
references:
- ref-000005
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: W3C WAI — Complex Images
  url: https://www.w3.org/WAI/tutorials/images/complex/
  type: spec
  accessed: '2026-11-28'
  note: Biểu đồ cần alt ngắn + mô tả dài đầy đủ dữ liệu.
maintainers:
- '@bynne2602'
anatomy:
- title + câu kết luận
- axes + gridlines mảnh
- series
- direct labels / legend
- tooltip
- empty/loading/error
variants:
- line/area
- bar/column
- stacked
- sparkline
- donut
- heatmap
- scatter
states:
- default
- hover
- focus-visible
- loading
- empty
- error
behavior:
  role: img + aria-label tóm tắt, hoặc figure + bảng dữ liệu thay thế
  keyboard:
  - focus điểm dữ liệu bằng mũi tên (biểu đồ tương tác)
content_rules:
- 'tiêu đề nói kết luận: “Doanh thu tăng 18% so với tháng trước”'
- 'đơn vị trên trục; số VN rút gọn: 1,2 tr / 3,4 tỷ'
native_equivalent:
  ios: Swift Charts
  android: (Vico / MPAndroidChart)
  web: '(SVG/Canvas: Recharts, ECharts, Observable Plot)'
checklist:
- Tiêu đề là kết luận
- Ghi nhãn trực tiếp
- Có trạng thái rỗng
- Không 3D
---

# Chart · Biểu đồ

## Tổng quan

Mã hóa dữ liệu định lượng bằng hình; chọn loại biểu đồ theo câu hỏi, ghi nhãn trực tiếp, màu có ngữ nghĩa.

## Khi nào dùng / không dùng

**Dùng khi**

- xu hướng theo thời gian (line)
- so sánh hạng mục (bar)
- tỷ trọng ≤ 5 phần (stacked bar/donut)

**Không dùng khi**

- 1 con số → cmp.stat-tile
- bảng chính xác từng giá trị → cmp.data-table
- pie > 5 lát, 3D

## Giải phẫu & biến thể

**Giải phẫu:** title + câu kết luận · axes + gridlines mảnh · series · direct labels / legend · tooltip · empty/loading/error

**Biến thể:**
- line/area
- bar/column
- stacked
- sparkline
- donut
- heatmap
- scatter

**Nội dung:**
- tiêu đề nói kết luận: “Doanh thu tăng 18% so với tháng trước”
- đơn vị trên trục; số VN rút gọn: 1,2 tr / 3,4 tỷ

**Hành vi:** role `img + aria-label tóm tắt, hoặc figure + bảng dữ liệu thay thế`. Bàn phím: focus điểm dữ liệu bằng mũi tên (biểu đồ tương tác)

## Theo nền tảng


**Tương đương native:** ios: `Swift Charts`; android: `(Vico / MPAndroidChart)`; web: `(SVG/Canvas: Recharts, ECharts, Observable Plot)`

## Trạng thái

- `default`
- `hover`
- `focus-visible`
- `loading`
- `empty`
- `error`

## Accessibility

- màu series ≥ 3:1 với nền; thêm nét đứt/marker để không phụ thuộc màu
- có bảng dữ liệu hoặc mô tả thay thế

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Tiêu đề là kết luận
- [ ] Ghi nhãn trực tiếp
- [ ] Có trạng thái rỗng
- [ ] Không 3D

## Reference tiêu biểu

- `ref-000005` — Nhịp — dashboard: sidebar, KPI, sparkline
