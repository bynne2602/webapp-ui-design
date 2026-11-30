# Workflow: handoff — bàn giao cho dev / designer

**Input:** thiết kế đã chốt · **Engine:** `uid show --json`, `tokens export`, `refs` · **Output:** gói bàn giao: spec từng màn hình, token, states, motion, a11y, câu hỏi mở

## Bước

1. **Inventory màn hình**: tên, route, mục đích, entity chính (`lay.*`, `ptn.*`).
2. **Mỗi màn hình:**
   - Bố cục theo breakpoint (390 / 768 / 1280) — từ `responsive-adapt.md`.
   - Component dùng + biến thể + props: `uid show cmp.<id> --json` → `variants`, `states`.
   - Token dùng (chỉ semantic/component).
   - States: default, loading, empty, error, offline, không quyền — có nội dung chữ thật.
   - Copy tiếng Việt cuối cùng (`references/vietnamese-ui.md`): định dạng ngày, tiền, số.
3. **Token:** `uid tokens export --preset <p> --to css,tailwind,figma` → đính kèm.
4. **Motion:** bảng spec từ `motion-spec.md`.
5. **A11y notes:** thứ tự focus, label, live region, phím tắt (`int.keyboard-shortcuts`).
6. **Ảnh/avatar:** `cmp.avatar` fallback chữ cái đầu; `cmp.image` tỷ lệ + `fnd.imagery`.
7. **Acceptance criteria** dạng kiểm được: “Ở 390px không tràn ngang”, “Tab đi hết form theo thứ tự hiển thị”, “`check contrast` 0 lỗi”.
8. **Câu hỏi mở + giả định** — tách riêng, không chôn trong spec.
9. **Reference:** `uid refs <id>` — chỉ đưa link/ảnh có license cho phép (`references/output-contract.md`).

## Mẫu tiêu đề gói
`HANDOFF — <tính năng> — <ngày> — nền tảng: web, ios — preset: <p> — trạng thái: sẵn sàng dev`

## Ngành mẫu
Bất động sản (`ind.real-estate`): bản đồ + list, filter giá/diện tích, gallery. Công cụ làm việc (`ind.productivity`): phím tắt, `ptn.command-palette`, `ptn.undo`.
