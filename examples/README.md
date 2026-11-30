# Examples

Mỗi ví dụ đi đúng **Output contract**: `brief.md` (sinh bằng `uid brief`) → token → code → checklist (README của từng thư mục).
Sản phẩm, tên người và số liệu đều **giả định**; không dùng logo/thương hiệu thật.

| # | Ví dụ | Nền tảng | Code | Đã kiểm |
|---|---|---|---|---|
| 01 | Landing SaaS “Ghi Nhanh” | web · desktop/phone | `index.html` (HTML/CSS + token) | `uid check ux` sạch · Playwright 1280/390: 0 lỗi JS, 0 tràn ngang · ảnh chụp |
| 02 | Dashboard đơn hàng shop | web · desktop/phone | `index.html` | như trên; bảng có lọc, sort, empty state |
| 03 | Tổng quan app ngân hàng | iOS · phone | `HomeView.swift` + `Tokens/UIDTokens.swift` (preset fintech-trust) | **chưa build** — không có Xcode trong môi trường tạo repo |
| 04 | Đặt lịch khám | Android · phone | `BookingScreen.kt` + `tokens/UidTokens.kt` | đã biên dịch bằng Compose Multiplatform desktop (`compile-check/`); **chưa build Android** |
| 05 | App ghi chú desktop | macOS/Windows (Tauri/Electron) | `index.html` (command palette, phím tắt, hoàn tác) | `uid check ux` sạch · Playwright 1280/390 · chưa đóng gói thành app thật |
| 06 | Kit gallery | web · desktop/phone | `index.html` (mọi component của `skill/kit/`, đổi preset/theme) | critique 99 · 7 test hành vi Playwright |

Mở ví dụ web: mở thẳng `index.html` trong trình duyệt (dùng `../../tokens/exports/default/tokens.css`).
Đổi theme: thêm `data-theme="dark"` hoặc `"high-contrast"` vào `<html>`.

**Golden screens** (`golden/`): 8 trang theo ngành × hướng thiết kế, critique 98–100, ảnh trong `golden/shots/`. Xem [golden/README.md](golden/README.md).
