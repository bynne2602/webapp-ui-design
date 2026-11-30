# Output contract

Mọi workflow sinh UI trả về theo đúng thứ tự này.

## 1. Brief
```
Surface: web-app · Platform: web · Form factor: desktop (+ phone) · Industry: fintech · Style: corporate-trust
Giả định: không có brand → preset fintech-trust; người dùng 30–55 tuổi.
Entity: lay.saas-dashboard, cmp.stat-tile, cmp.chart, cmp.data-table, ptn.search-filter, ind.fintech
Anti-pattern cần tránh: anti.color-only-status, anti.chart-junk
```
(`uid brief --purpose "…" --platform … --json` sinh khung này.)

## 2. Tokens
Preset + lệnh export, hoặc khối CSS variables/Tailwind theme dùng thật. Không mã màu rời trong component.

## 3. Code
- Đúng framework dự án (`uid analyze repo .`). Không đoán khi repo đã rõ.
- Semantic HTML / native component; token; đủ states; responsive; reduced-motion.
- Nội dung mẫu tiếng Việt thật, không lorem.

## 4. Checklist
```
[x] Quy ước nền tảng (plt.web)      [x] Chỉ token
[x] States: default/hover/focus/disabled/loading/empty/error
[x] Contrast — uid check contrast: 0 lỗi
[ ] Responsive 390px — chưa kiểm bằng trình duyệt (ghi rõ)
```
Mục nào **không kiểm được thì ghi rõ**, không đánh dấu pass.

## Reference & license
- Chỉ nhúng ảnh reference có `license` cho phép phân phối (own, CC-BY, CC0, MIT); còn lại chỉ đưa link.
- Reference-to-code: học cấu trúc, **không** chép logo, tên thương hiệu, ảnh, câu chữ.
