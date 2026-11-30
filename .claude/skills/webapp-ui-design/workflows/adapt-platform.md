# Workflow: adapt-platform — chuyển UI sang nền tảng khác

**Input:** UI nguồn + nền tảng đích · **Engine:** `uid show <id> --platform <p>`, `plt.*` · **Output:** bảng ánh xạ + code native + ghi chú hành vi

## Bước

1. `uid show plt.<đích>` → đọc `must_follow`, `navigation`, `typography`, `safe_areas`, `input`.
   - iOS: `plt.ios-hig` · iPad: `plt.ipados` · Android: `plt.android-material3` · Windows: `plt.windows-fluent` · macOS: `plt.macos` · Web/PWA: `plt.web`, `plt.pwa`
   - Cross-platform: `plt.flutter`, `plt.react-native` (theo quy ước của OS đang chạy, không ép một kiểu), `plt.electron`, `plt.tauri`.
2. **Bảng ánh xạ component** — mỗi component nguồn `uid show <id> --platform <đích>`:

| Web | iOS | Android | Desktop |
|---|---|---|---|
| top nav + hamburger | `cmp.tab-bar` (≤5) | navigation bar (`cmp.tab-bar`) / `cmp.navigation-rail` | `cmp.sidebar` + `cmp.menu-bar` |
| modal | `cmp.sheet` | bottom sheet / `cmp.dialog` | `cmp.dialog` / cửa sổ (`cmp.window`) |
| dropdown | menu / picker | exposed dropdown | `cmp.select` native |
| toast | banner nhẹ | snackbar (`cmp.toast`) | notification hệ thống |
| hover tooltip | long-press / bỏ | long-press (`int.long-press`) | `cmp.tooltip` |

3. **Hành vi:** back (Android hệ thống, iOS swipe-edge), pull-to-refresh (`ptn.pull-to-refresh`), swipe actions (`int.swipe-actions` — luôn có cách không cử chỉ, `anti.gesture-only-action`), phím tắt desktop (`int.keyboard-shortcuts`), hover vs touch (`int.hover-vs-touch`).
4. **Token:** `uid tokens export --to swiftui|compose|flutter`. Đổi `size.target.touch` (44) / `touch-android` (48).
5. **Type:** dùng font hệ thống (SF / Roboto / Segoe) trừ khi brand bắt buộc; hỗ trợ Dynamic Type / font scale (`a11y.text-scaling`).
6. **Code** theo `references/platform-cheatsheet.md`. SwiftUI/Compose: ghi rõ chưa chạy thử trên máy thật nếu không có môi trường.
7. **Checklist nền tảng** từ `plt.*` → `checklist`.

## Tránh
`anti.hamburger-hides-primary-nav` trên phone; `anti.web-chrome-in-desktop-app` (nút back kiểu web trong app desktop); `anti.permission-on-launch`.
