# Workflow: discover-context — chốt 5 facet

**Input:** yêu cầu người dùng (+ repo nếu có) · **Engine:** `uid analyze repo` · **Output:** bảng 5 facet + giả định

## Bước

1. **Đọc repo** (nếu có): `uid analyze repo .` → frameworks, platforms, surfaces, styling (tailwind, shadcn…), token đang dùng.
   - Có token/CSS variables sẵn → **dùng lại**, không áp token mới (ghi vào Brief).
2. **Suy facet từ lời yêu cầu:**
   - “app”, “iPhone”, “Android” → `native-app`; “trang”, “website”, “landing” → `website`; “dashboard”, “quản trị”, “SaaS” → `web-app`.
   - Không nói thiết bị: web-app → desktop + phone; native-app → phone; desktop-app → desktop.
   - Ngành: map sang `ind.*` (`uid list industry`). Không rõ → `any`.
   - Style: người dùng nêu (“kính mờ” → `sty.glassmorphism`) hoặc lấy gợi ý từ `ind.*` → `related`.
3. **Input mode** suy từ form factor: phone/tablet → touch; desktop → pointer + keyboard. Laptop cảm ứng / iPad có bàn phím → cả hai (`int.hover-vs-touch`).
4. **Ghi giả định** cho mọi facet không được nói rõ. Chỉ hỏi lại người dùng khi giả định sai sẽ làm hỏng cả kết quả (ví dụ không biết iOS hay Android cho app native).
5. Lấy luật nền tảng: `uid show plt.<platform>` → `must_follow`.

## Output mẫu

| surface | platform | form_factor | industry | style |
|---|---|---|---|---|
| native-app | ios | phone (+ tablet) | fintech | corporate-trust (giả định) |

Giả định: chưa nói iPad → hỗ trợ iPad bằng `lay.tablet-split`; style lấy theo `ind.fintech`.

## Entity hay dùng
`plt.web`, `plt.ios-hig`, `plt.ipados`, `plt.android-material3`, `plt.windows-fluent`, `plt.macos`, `plt.electron`, `plt.tauri`, `plt.react-native`, `plt.flutter`, `plt.pwa`, `ind.saas`, `ind.productivity`, `ind.real-estate`.
