# Evals

```bash
python evals/run.py -v                 # retrieval + audit + generation, so với evals/baselines/latest.json
python evals/run.py --suite visual -v  # render + critique 10 trang (cần Playwright Python, ~40 giây)
python evals/run.py --save-baseline
```

| Suite | Đo | Ngưỡng | Hiện tại |
|---|---|---|---|
| retrieval (76 câu Anh/Việt, có facet; 13 câu “unseen” viết sau) | Recall@3, MRR | ≥ 0.85 | 0.974 / 0.927 (unseen: 11/13) |
| audit (3 fixture HTML) | recall luật tĩnh, false positive trên trang sạch | ≥ 0.90, 0 | 1.000, 0 |
| generation (5 brief) | brief chứa entity bắt buộc | ≥ 0.80 | 1.000 |
| visual (2 example + 8 golden screen) | critique máy: tỉ lệ trang đạt, điểm trung bình | 100% đạt, mỗi trang ≥ 90 | 10/10, trung bình 99.5 |

CI fail nếu dưới ngưỡng hoặc tụt > 2 điểm % so với baseline.

## Đọc kết quả cho đúng
- 47 câu đầu do cùng người soạn catalog viết → 100%. 13 câu `u*` viết sau và **không** chỉnh catalog theo chúng: trượt 2 (“giỏ hàng trống”, “chế độ xem lưới ảnh”). Thử thêm ngoài eval: “menu chuột phải”, “wizard nhiều bước” không có entity phù hợp (thiếu context menu, stepper).
- Câu hỏi eval do cùng người soạn catalog viết → điểm cao **không** chứng minh tìm tốt với câu hỏi thật. Cần thêm câu từ người dùng (issue template “Search miss”).
- Có 4 chỗ được chỉnh sau khi chạy eval (regex confirmshaming, suy layout “tổng quan” trong brief, ưu tiên khớp nguyên cụm tên, bỏ “picker” khỏi synonym của select) — đó là cải tiến thật nhưng cũng là nguy cơ khớp quá với bộ eval.
- Chất lượng code sinh ra **chưa** tự động chấm: dùng `evals/rubrics/generation.md` để chấm tay hoặc LLM-judge.
- Suite **visual** chỉ đo lỗi đo được. Trang 100 điểm máy chưa chắc đẹp. Thẩm mỹ chấm bằng `evals/visual/judge.md` (rubric 12 câu, prompt LLM judge, quy trình A/B có/không skill). A/B đã chạy 1 lần (2 đề): bản có skill thắng cả hai khi chấm mù (23 vs 15, 21 vs 18) — xem `evals/visual/ab-results.md` và giới hạn của nó (n nhỏ, cùng họ model).
- Golden screen do chính tác giả kit viết và đã sửa theo critique → điểm visual cao là kỳ vọng, không phải bằng chứng độc lập.
