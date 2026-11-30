# Bảo mật

Báo lỗ hổng **riêng tư** qua GitHub Security Advisories của repo (tab Security → Report a vulnerability), không mở issue công khai.

Phạm vi quan tâm:
- `uid analyze url` / `pipeline/collect/*` tải nội dung từ mạng: lỗi SSRF, ghi file ra ngoài thư mục, thực thi nội dung tải về.
- `uid media pull`: kiểm sha256 bị bỏ qua.
- Installer `npx webapp-ui-design init`: ghi đè file ngoài dự án.
- Rò rỉ secret trong CI (`NPM_TOKEN`, `FIGMA_TOKEN`, khoá S3).

Không commit token/khoá. Biến môi trường nhạy cảm chỉ đặt trong secret của CI.
