# Workflow: reference-to-code — từ ảnh tham chiếu → code (không sao chép thương hiệu)

**Input:** ảnh tham chiếu · **Engine:** `analyze`, `refs-like` · **Output:** code tái cấu trúc bằng entity + token của dự án

## Nguyên tắc
Học **cấu trúc** (bố cục, phân cấp, nhịp spacing, kiểu tương tác), **không** lấy logo, tên thương hiệu, ảnh, icon độc quyền, câu chữ hay màu nhận diện đặc trưng của bên khác. Kết quả phải nhìn ra là sản phẩm của người dùng.

## Bước
1. Chạy `analyze-interface.md` → entity ID + đặc trưng.
2. (Tùy chọn) `uid refs-like shot.png` tìm reference gần giống trong thư viện để đối chiếu.
3. Viết **Brief** từ entity, không từ pixel: layout, component, style, motion.
4. **Token của dự án** (hoặc preset) thay cho màu/font trong ảnh. Nếu người dùng muốn “cảm giác giống”, chỉ giữ *vai trò* (nền tối + 1 accent), đổi sắc màu và font.
5. Nội dung: thay toàn bộ chữ bằng nội dung của người dùng hoặc placeholder trung tính; ảnh dùng placeholder có tỉ lệ đúng.
6. Code theo `generate-ui.md`, đủ states (ảnh chỉ cho thấy happy path — tự thiết kế phần còn lại).
7. Checklist có dòng: “Không chứa logo/tên/ảnh/câu chữ của bên thứ ba”.
