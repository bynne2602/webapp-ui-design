# Prompt: builder AI (v0 / Lovable / Bolt / Cursor composer)

Sinh nhanh: `uid brief --purpose "<…>" … --prompt builder`

## Khung
```
Build a {surface} screen: {purpose}.
Stack: {framework} + Tailwind, use CSS variables from the token block below — no hard-coded colors.
Platform conventions: {plt.must_follow}.
Layout ({lay.id}): {regions by breakpoint: phone / tablet / desktop}.
Components: {cmp ids → names + variants}.
States required: loading skeleton, empty state with CTA, error with retry, disabled with reason.
Accessibility: WCAG 2.2 AA — labels on all inputs, visible focus ring, targets ≥ 44px on touch, no color-only status.
Motion: {mot spec}, respect prefers-reduced-motion.
Content: Vietnamese, currency "1.250.000 ₫", dates dd/MM/yyyy.
Avoid: {anti ids → one-line each}.
Tokens:
{uid tokens export --to css --preset <p> | head}
```

## Sau khi builder trả code
1. `uid check ux <file.html>` · `uid check contrast` · `uid check responsive <url>`.
2. Sửa theo `workflows/accessibility-fix.md`.
3. Đối chiếu Checklist trong `references/output-contract.md`.

## Luật
- Không dán ảnh/brand của bên thứ ba vào prompt như “copy this”.
- Một prompt = một màn hình; luồng nhiều màn → nhiều prompt, giữ chung khối token.
