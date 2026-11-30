# Hướng dẫn gán nhãn reference

1. **Chỉ gán entity thật sự nhìn thấy** trong ảnh. Không gán `cmp.tab-bar` nếu chỉ có top nav.
2. **Platform/form factor theo ảnh**, không theo sản phẩm (web app chạy trên phone = `web` + `phone`).
3. **Quality**: 5 = mẫu mực, nên học; 4 = tốt, có 1–2 điểm trừ; 3 = dùng được làm minh hoạ; ≤ 2 = không publish (trừ khi minh hoạ anti-pattern, khi đó gán `anti.*`).
4. **Ghi `issues`** nếu ảnh có lỗi (contrast, chữ cắt) — reference xấu vẫn có ích để minh hoạ anti-pattern.
5. **Không ghi dữ liệu cá nhân** (tên, email, số tài khoản) vào metadata; ảnh có dữ liệu thật → loại.
6. **License**: không chắc → `unknown` (gate sẽ chặn). Ảnh bên thứ ba → `link-only`.
7. Annotation chi tiết từng vùng: `references/annotations/<ref-id>.json` (schema `annotation.schema.json`), bbox theo tỉ lệ 0–1.
