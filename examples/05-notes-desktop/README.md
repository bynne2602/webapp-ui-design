# 05 — App ghi chú desktop

Entity: `plt.macos`, `plt.tauri`/`plt.electron`, `lay.desktop-editor`, `cmp.sidebar`, `ptn.command-palette`, `int.keyboard-shortcuts`, `ptn.undo`, `ptn.empty-state`.

## Checklist
- [x] Title bar kiểu app (vùng kéo), không có thanh điều hướng kiểu web (`anti.web-chrome-in-desktop-app`)
- [x] ⌘K / Ctrl+K bảng lệnh: combobox + listbox, mũi tên + Enter, Esc đóng
- [x] ⌘N tạo mới; xoá có toast “Hoàn tác” (`ptn.undo`) thay cho hộp xác nhận
- [x] Danh sách điều khiển được bằng bàn phím (`aria-activedescendant`)
- [x] Empty state khi xoá hết
- [ ] Chưa đóng gói Tauri/Electron; menu ứng dụng gốc (File/Edit) phải khai báo ở phía native
