# Platform cheatsheet

Tóm tắt bằng lời của dự án (không chép nguyên văn guideline). Chi tiết + link nguồn chính thức: `uid show plt.<id>` → `sources`.

| | Web (`plt.web`) | iOS (`plt.ios-hig`) | iPadOS (`plt.ipados`) | Android (`plt.android-material3`) | Windows (`plt.windows-fluent`) | macOS (`plt.macos`) |
|---|---|---|---|---|---|---|
| Điều hướng chính | top nav / sidebar app | tab bar đáy 3–5 mục | sidebar + split view | navigation bar 3–5 / rail trên tablet | NavigationView trái / top | sidebar + toolbar + menu bar |
| Quay lại | nút back trình duyệt, URL | nút back trái + vuốt mép | như iOS | Back hệ thống (cử chỉ/nút) | nút back trong title bar khi cần | không có back toàn cục |
| Modal | dialog | sheet (có grabber, kéo đóng) | sheet / popover | bottom sheet, dialog | ContentDialog | sheet gắn cửa sổ |
| Vùng chạm | ≥ 24px (AA), nên 44 | ≥ 44pt | ≥ 44pt | ≥ 48dp | ≥ 40 epx (chuột), 44 touch | control nhỏ ok (pointer) |
| Font hệ thống | stack hệ thống / brand | SF Pro, Dynamic Type | SF Pro | Roboto / brand, font scale | Segoe UI Variable | SF Pro |
| Đặc thù | URL chia sẻ, phím Tab, hover | safe area, Dynamic Island, haptics | pointer + bàn phím, multitasking | edge-to-edge, Material You màu động | Mica/Acrylic, snap layouts | phím tắt ⌘, kéo thả, nhiều cửa sổ |

## Cross-platform
- **Flutter (`plt.flutter`)**: Material mặc định; dùng `Cupertino*` hoặc adaptive widget trên iOS. Token qua `uid tokens export --to flutter`.
- **React Native (`plt.react-native`)**: thành phần native thật; tôn trọng quy ước từng OS (tab bar iOS, back Android). Dùng `Platform.select`.
- **Electron (`plt.electron`) / Tauri (`plt.tauri`)**: là app desktop — menu ứng dụng, phím tắt, nhớ kích thước cửa sổ, không có chrome kiểu web (`anti.web-chrome-in-desktop-app`).
- **PWA (`plt.pwa`)**: manifest, offline state, install prompt đúng lúc, không xin quyền khi mở (`anti.permission-on-launch`).

## Code nhanh
```swift
// SwiftUI — tab bar
TabView { HomeView().tabItem { Label("Trang chủ", systemImage: "house") } }
```
```kotlin
// Compose — navigation bar
NavigationBar { NavigationBarItem(selected = true, onClick = {}, icon = { Icon(Icons.Default.Home, null) }, label = { Text("Trang chủ") }) }
```
