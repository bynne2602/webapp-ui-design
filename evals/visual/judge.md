# Visual judge — chấm thẩm mỹ bằng người hoặc LLM

Điểm máy (`python evals/run.py --suite visual`) chỉ bắt lỗi **đo được**: thang chữ, lưới 4px, contrast thật, tràn ngang, vùng chạm, lỗi JS, luật UX tĩnh. Nó **không** biết trang có đẹp, có "chất AI" hay không. Phần đó chấm theo file này.

## Cách chấm

1. Chạy `python evals/run.py --suite visual -v`. Lệnh in ra thư mục ảnh (`phone-light.png`, `desktop-light.png`…).
2. Với mỗi trang, người chấm (hoặc LLM có thị giác) mở ảnh desktop + phone, trả lời 8 câu trong `skill/references/visual-rubric.md`. Mỗi câu: **0** (không), **1** (tạm), **2** (đạt).
3. Thêm 4 câu "chất AI" (mỗi câu 0/2):
   - Màu nhấn có đúng 1 (+ màu trạng thái), không gradient tím/xanh mặc định?
   - Nội dung đặc thù ngành (giờ mở cửa, giá có thuế, phí luật, mã vận đơn…) hay chỉ là 3 card tính năng chung chung?
   - Ảnh/minh hoạ có cùng một ngôn ngữ (nét, bảng màu), không emoji thay icon?
   - Số liệu có nguồn hoặc ghi rõ là giả định?
4. Tổng tối đa 24. **Đạt ≥ 18 và không câu nào = 0.**

## Prompt mẫu cho LLM judge

> Bạn là art director khó tính. Nhìn 2 ảnh (desktop, phone) của cùng một trang. Trả lời 12 câu dưới đây, mỗi câu cho điểm 0/1/2 kèm **một** lý do cụ thể chỉ vào vùng trên ảnh (ví dụ "nút thứ hai ở hero cũng màu primary"). Không khen chung chung. Cuối cùng liệt kê tối đa 3 sửa đổi có tác động lớn nhất.

Trả về JSON: `{"scores": {"q1": 2, …, "q12": 2}, "total": 22, "fixes": ["…"]}`.

## A/B: skill có giúp không?

Cùng một đề bài (ví dụ "landing page cho phòng khám nha khoa ở Đà Nẵng"):

- **A**: agent không có skill.
- **B**: agent có skill (đọc `SKILL.md`, dùng `uid search/show`, kit, preset, critique).

Render cả hai bằng `uid critique`, xáo thứ tự, đưa cho judge chấm mù. Ghi điểm máy + điểm judge vào `evals/visual/ab-results.md`. Kết quả lần chạy đầu: `ab-results.md`.

## Giới hạn

- Điểm máy 100 không có nghĩa là đẹp; nó chỉ nghĩa là không có lỗi đo được.
- LLM judge dao động giữa các lần chạy; chấm ≥ 3 lần lấy trung vị.
