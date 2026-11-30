# Data model

## ID
`<prefix><slug>` — prefix theo kind (`taxonomy/kinds.yaml`), slug `^[a-z0-9]+(-[a-z0-9]+)*$`. File = `<id>.md`, nằm trong `catalog/<dir>/[subdir/]`.

| Kind | Prefix | Thư mục |
|---|---|---|
| foundation | `fnd.` | foundations |
| style | `sty.` | styles |
| component | `cmp.` | components/{actions,inputs,navigation,containers,feedback,data,media} |
| pattern | `ptn.` | patterns |
| layout | `lay.` | layouts |
| motion | `mot.` | motion |
| interaction | `int.` | interactions |
| ux | `ux.` | ux |
| accessibility | `a11y.` | accessibility |
| platform | `plt.` | platforms |
| industry | `ind.` | industries |
| anti-pattern | `anti.` | anti-patterns |
| reference | `ref-000000` | references/manifests/*.jsonl |
| token | dot-path `color.action.primary` | tokens/ |

ID **không đổi** sau khi phát hành. Thay thế = `status: deprecated` + `replaced_by`.

## Trường chung (`entity.base.schema.json`)
Bắt buộc: `id kind name name_vi summary summary_vi status version updated platforms form_factors tags sources`.
Tuỳ chọn: `aliases surfaces input_modes themes industries styles use_when avoid_when related anti_patterns tokens implementations references platform_overrides form_factor_overrides checklist maintainers replaced_by`.

## Trường riêng theo kind
| Kind | Bắt buộc |
|---|---|
| component | `anatomy`, `variants`, `states` (≥2), `behavior` {role, keyboard, focus} |
| pattern | `problem`, `solution`, `components` |
| layout | `regions`, `grid`, `breakpoints`, `content_priority` |
| style | `visual_traits` {color surface border shadow radius typography imagery}, `a11y_risks`, `performance_cost` |
| motion | `subtype`, `trigger`, `reduced_motion_fallback` |
| platform | `version_covered`, `navigation_model`, `system_components`, `metrics`, `must_follow` (≥3) |
| industry | `user_expectations`, `trust_signals`, `data_density`, `must_have_patterns` (+ `industry_constraints`, `forbidden`) |
| anti-pattern | `symptom`, `why_bad`, `detect` {method: html/css/tokens/visual/manual}, `fix` |
| foundation | `scale`, `rules`, `token_group` |
| interaction | `gesture`, `affordance`, `feedback`, `discoverability` |
| ux | `principle`, `apply_checklist` |
| accessibility | `criterion` (WCAG số), `level`, `test_method`, `fix_patterns` |

## Thân Markdown
9 mục theo thứ tự: Tổng quan · Khi nào dùng / không dùng · Giải phẫu & biến thể · Theo nền tảng · Trạng thái · Accessibility · Code mẫu · Checklist · Reference tiêu biểu. Thiếu mục → cảnh báo.

## Thứ tự resolve
```
base → form_factor_overrides[ff] → platform_overrides[p] → platform_overrides[p].form_factors[ff] → industry_constraints (theo kind, rồi theo id)
```
Dict gộp sâu; scalar bị ghi đè; các list `notes, a11y, checklist, must_follow, …` được **nối thêm**. Kết quả có `resolved.applied` cho biết lớp nào đã áp.

## Vòng đời
`draft` (mới, có thể do AI viết) → `reviewed` (người duyệt) → `stable` (≥2 reference, code ≥2 framework) → `deprecated`.
