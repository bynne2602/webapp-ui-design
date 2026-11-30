---
id: ptn.authentication
kind: pattern
name: Authentication
name_vi: Đăng nhập / đăng ký
aliases:
- login
- sign in
- sign up
- đăng nhập
- đăng ký
- passkey
summary: 'Sign-in and sign-up flows that minimise typing: passkeys, SSO, magic link, OTP, with password as fallback.'
summary_vi: 'Luồng đăng nhập/đăng ký ít gõ nhất: passkey, SSO, magic link, OTP; mật khẩu là phương án dự phòng.'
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
- auth
- onboarding
- security
- core
use_when:
- mọi app có tài khoản
avoid_when:
- bắt đăng ký trước khi người dùng thấy giá trị (cho dùng thử/khách trước)
related:
- cmp.otp-input
- ptn.onboarding
- ptn.form-validation
- a11y.wcag-22-aa
anti_patterns:
- anti.placeholder-as-label
- anti.disabled-zoom
- anti.forced-account-creation
platform_overrides:
  ios:
    notes:
    - có app đăng nhập bên thứ ba → phải có Sign in with Apple (quy định App Store)
    - textContentType .username/.password/.oneTimeCode để bật AutoFill + passkey
  android:
    notes:
    - Credential Manager cho passkey + mật khẩu đã lưu
  web:
    notes:
    - autocomplete="username webauthn" để gợi ý passkey ngay trong ô
a11y:
- '3.3.8 Accessible Authentication: không bắt giải đố nhận thức; cho dán mật khẩu/mã'
- hiện/ẩn mật khẩu
sources:
- title: webapp-ui-design — nghiên cứu template Webflow (11/2026)
  url: own:webflow-research/README.md
  type: own
- title: web.dev — Sign-in form best practices
  url: https://web.dev/articles/sign-in-form-best-practices
  type: guideline
  accessed: '2026-11-28'
  note: Form, label, autocomplete đúng; cho hiện mật khẩu; bàn phím ảo không che nút.
maintainers:
- '@bynne2602'
problem: 'Đăng nhập là nơi rơi rụng người dùng nhiều nhất: quên mật khẩu, gõ sai, mã OTP chậm.'
solution: Đưa phương thức nhanh nhất lên đầu, giữ một màn hình, hỗ trợ AutoFill của hệ điều hành, báo lỗi cụ thể và cho đường khôi phục rõ ràng.
steps:
- Nhập định danh (email/SĐT) — một ô
- 'Hệ thống chọn phương thức: passkey / OTP / mật khẩu'
- Xác thực (cmp.otp-input nếu OTP)
- Thành công → về đúng nơi người dùng định tới
components:
- cmp.text-field
- cmp.otp-input
- cmp.button
- cmp.banner
variants:
- passkey-first
- SSO (Google/Apple/Microsoft)
- magic link
- OTP qua SMS/Zalo
- mật khẩu + 2FA
copy_guidelines:
- 'nút: “Tiếp tục”, “Đăng nhập”; tránh “Submit”'
- 'lỗi không tiết lộ tài khoản tồn tại hay không với form công khai: “Email hoặc mật khẩu chưa đúng”'
metrics:
- tỉ lệ đăng nhập thành công lần đầu
- thời gian tới khi vào app
- '% dùng “Quên mật khẩu”'
checklist:
- Dán được
- AutoFill hoạt động
- Có quên mật khẩu
- Lỗi cụ thể
---

# Authentication · Đăng nhập / đăng ký

## Tổng quan

Luồng đăng nhập/đăng ký ít gõ nhất: passkey, SSO, magic link, OTP; mật khẩu là phương án dự phòng.

## Khi nào dùng / không dùng

**Dùng khi**

- mọi app có tài khoản

**Không dùng khi**

- bắt đăng ký trước khi người dùng thấy giá trị (cho dùng thử/khách trước)

## Giải phẫu & biến thể

**Vấn đề:** Đăng nhập là nơi rơi rụng người dùng nhiều nhất: quên mật khẩu, gõ sai, mã OTP chậm.

**Giải pháp:** Đưa phương thức nhanh nhất lên đầu, giữ một màn hình, hỗ trợ AutoFill của hệ điều hành, báo lỗi cụ thể và cho đường khôi phục rõ ràng.

**Các bước:**
1. Nhập định danh (email/SĐT) — một ô
2. Hệ thống chọn phương thức: passkey / OTP / mật khẩu
3. Xác thực (cmp.otp-input nếu OTP)
4. Thành công → về đúng nơi người dùng định tới

**Component:** `cmp.text-field`, `cmp.otp-input`, `cmp.button`, `cmp.banner`

**Biến thể:**
- passkey-first
- SSO (Google/Apple/Microsoft)
- magic link
- OTP qua SMS/Zalo
- mật khẩu + 2FA

**Viết nội dung:**
- nút: “Tiếp tục”, “Đăng nhập”; tránh “Submit”
- lỗi không tiết lộ tài khoản tồn tại hay không với form công khai: “Email hoặc mật khẩu chưa đúng”

**Đo hiệu quả:** tỉ lệ đăng nhập thành công lần đầu; thời gian tới khi vào app; % dùng “Quên mật khẩu”

## Theo nền tảng

- **iOS / iPadOS**: có app đăng nhập bên thứ ba → phải có Sign in with Apple (quy định App Store); textContentType .username/.password/.oneTimeCode để bật AutoFill + passkey
- **Android**: Credential Manager cho passkey + mật khẩu đã lưu
- **Web**: autocomplete="username webauthn" để gợi ý passkey ngay trong ô

## Trạng thái

Thiết kế đủ: đang tải, rỗng, lỗi (có cách thử lại), thành công, không có quyền / offline nếu liên quan.

## Accessibility

- 3.3.8 Accessible Authentication: không bắt giải đố nhận thức; cho dán mật khẩu/mã
- hiện/ẩn mật khẩu

## Code mẫu

Chưa có code mẫu riêng. Xem entity liên quan hoặc đóng góp theo `templates/entity/`.

## Checklist

- [ ] Dán được
- [ ] AutoFill hoạt động
- [ ] Có quên mật khẩu
- [ ] Lỗi cụ thể

## Reference tiêu biểu

Chưa có reference đã duyệt. Thử `uid refs ptn.authentication --all`.
