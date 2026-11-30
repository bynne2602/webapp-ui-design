# 03 — Tổng quan ngân hàng (SwiftUI)

Entity: `plt.ios-hig`, `cmp.tab-bar`, `cmp.stat-tile`, `cmp.list`, `ptn.pull-to-refresh`, `ptn.empty-state`, `ptn.error-state`, `ind.fintech`.
Token: `Tokens/UIDTokens.swift` = `uid tokens export --to swiftui --preset fintech-trust`.

## Checklist
- [x] Tab bar 4 mục, không hamburger; navigation title lớn
- [x] Nút ẩn/hiện số dư 44pt, có accessibilityLabel
- [x] Thu/chi có dấu +/− và icon, không chỉ màu; không làm tròn số tiền giao dịch
- [x] States: loading (redacted), lỗi có “Thử lại”, rỗng
- [x] Dynamic Type: dùng text style hệ thống
- [ ] **Chưa compile/chạy** trên Xcode (SwiftUI chỉ có trên nền tảng Apple; máy tạo repo là Linux và không tải được toolchain Swift) — có thể cần sửa nhỏ (API iOS 17: `@Observable`, `ContentUnavailableView`)
- [ ] Chưa có ảnh chụp màn hình
