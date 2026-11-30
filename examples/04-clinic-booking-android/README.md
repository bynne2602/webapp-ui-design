# 04 — Đặt lịch khám (Jetpack Compose)

Entity: `plt.android-material3`, `cmp.top-app-bar`, `cmp.segmented-control`, `cmp.date-picker`, `ptn.form-validation`, `ind.healthcare`, `a11y.target-size`.
Token: `tokens/UidTokens.kt` = `uid tokens export --to compose --preset minimal` (Material color scheme + `UidColor` đủ màu semantic).

## Checklist
- [x] Top app bar + back; Back hệ thống không bị chặn
- [x] Vùng chạm ≥ 48dp
- [x] Khung giờ hết chỗ có chữ “hết” + stateDescription cho TalkBack
- [x] Lỗi hiển thị cạnh field, live region, không dùng toast
- [x] Trust signal ngành y: bác sĩ, chuyên khoa, chính sách huỷ
- [x] **Đã biên dịch** `BookingScreen.kt` + `tokens/UidTokens.kt` bằng Compose Multiplatform 1.7.0 (desktop JVM, Kotlin 2.0.21) — `cd compile-check && gradle compileKotlin`. Lần đầu bắt được lỗi thật: thiếu `import androidx.compose.runtime.saveable.rememberSaveable` (đã sửa).
- [ ] **Chưa build/chạy trên Android** (máy tạo repo không tới được Google Maven). Cần Compose Material 3 BOM 2024+, `material-icons-extended`.
- [ ] Chưa có ảnh chụp màn hình
