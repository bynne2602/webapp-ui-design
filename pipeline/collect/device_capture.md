# Chụp từ thiết bị / simulator (thủ công)

Dùng cho app native **của bạn** hoặc app mẫu có license cho phép. Không chụp app bên thứ ba để đưa media vào bản public.

## iOS Simulator (macOS)
```bash
xcrun simctl io booted screenshot ~/Desktop/home-ios.png
xcrun simctl io booted recordVideo --codec h264 ~/Desktop/sheet.mov   # Ctrl+C để dừng
xcrun simctl ui booted appearance dark                              # đổi theme
```
Bật Settings → Accessibility → Larger Text để chụp Dynamic Type.

## Android Emulator / máy thật
```bash
adb exec-out screencap -p > home-android.png
adb shell screenrecord /sdcard/sheet.mp4 && adb pull /sdcard/sheet.mp4
adb shell "cmd uimode night yes"
adb shell settings put system font_scale 1.3
```

## Windows / macOS desktop
Chụp cửa sổ (Win+Shift+S / ⌘⇧4 Space). Ghi rõ kích thước cửa sổ và scale.

## Đưa vào pipeline
Đặt ảnh vào `pipeline/inbox/<batch>/` kèm `<tên>.json`:
```json
{"name":"home-ios","file":"home-ios.png","kind":"screen","platform":"ios","form_factor":"phone","theme":"light",
 "viewport":{"w":393,"h":852},"source":{"url":"own:app-cua-toi","captured_at":"2026-11-28","capture_method":"simctl","license":"own"}}
```
Rồi chạy tiếp `normalize → annotate → dedupe → license → publish` (xem `pipeline/README.md`).
