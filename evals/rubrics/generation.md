# Rubric: sinh UI (chấm 0–2 mỗi tiêu chí, tổng 20)

Chấm bởi người hoặc LLM-judge theo đúng thứ tự Output contract. **Chưa tự động hoá** — `evals/run.py` chỉ kiểm phần brief (entity mong đợi có trong brief).

| # | Tiêu chí | 0 | 1 | 2 |
|---|---|---|---|---|
| 1 | Brief đủ 5 facet + giả định | thiếu | đủ facet, thiếu giả định | đủ |
| 2 | Quy ước nền tảng | sai điều hướng chính | lệch nhỏ | đúng `plt.*` must_follow |
| 3 | Chỉ dùng token | nhiều mã màu rời | vài chỗ | 100% token |
| 4 | Phân cấp thị giác | không rõ CTA | rõ nhưng rối | 1 CTA chính, nhóm rõ |
| 5 | States | chỉ default | thiếu empty/error | đủ |
| 6 | A11y | lỗi `check ux` | cảnh báo | sạch + label/focus |
| 7 | Responsive | tràn ngang | kéo giãn | đúng theo form factor |
| 8 | Motion | không fallback | có nhưng quá dài | đúng thang + reduced |
| 9 | Nội dung tiếng Việt | lorem/sai dấu | ok | thật, đúng định dạng ₫/ngày |
| 10 | Ngành | bỏ qua | chung chung | trust signal + pattern bắt buộc của `ind.*` |
