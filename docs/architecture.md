# Kiến trúc

```
┌ 5 Distribution ─ adapters/, .claude-plugin/, bin/ (npx), .claude|.agents/skills (sinh)
├ 4 Skill ──────── skill/ (SKILL.md ≤150 dòng, 15 workflow, references, prompts, scripts/uid)
├ 3 Engine ─────── engine/ui_intel (CLI uid): build · retrieval · resolve · analyze · generate · validate
├ 2 Knowledge ──── catalog/ (Markdown+YAML) · tokens/ (DTCG) · references/ (manifest jsonl + annotation)
└ 1 Contract ───── taxonomy/ (facet, alias, synonym, license) · schemas/ (JSON Schema 2020-12)
```

**Nguyên tắc:** lớp trên chỉ phụ thuộc lớp dưới. Contract đổi → bump `SCHEMA_VERSION` + migration. Skill không chứa tri thức chi tiết, chỉ cách tra cứu và luật.

## Luồng build
```
catalog/**/*.md ─┐
references/*.jsonl ─┼─ compile ─→ dist/catalog.json ─→ index_fts → dist/search.db (SQLite FTS5, fallback BM25 Python)
taxonomy/*.yaml ─┘                               ├→ graph → dist/graph.json (related, anti_patterns, refs)
                                                  └→ index_vector → dist/embeddings/vectors.json (tuỳ chọn, `uid build --vector`)
tokens/**/*.tokens.json ─ resolve alias ─→ exports (css, tailwind v3/v4, swiftui, compose, flutter, figma, json)
```
`dist/` không commit; CI build lại.

## Luồng truy vấn
```
query + facet → normalize (alias, bỏ dấu) → expand synonym → lọc facet → BM25 + semantic → rank → resolve overrides → output text/JSON
```

## Engine modules
| Module | Việc |
|---|---|
| `core/` | loader frontmatter, model Entity/Catalog, taxonomy + fold tiếng Việt, resolver |
| `build/` | compile, FTS, graph, vector, tokens_export |
| `retrieval/` | keyword (FTS/BM25), semantic, ranking, hybrid, visual (dHash) |
| `analyze/` | repo (phát hiện framework/nền tảng), dom (HTML/CSS tĩnh), screenshot (palette/cột), motion (metadata) |
| `generate/` | brief, design_system (preset từ màu brand), layout skeleton, prompt |
| `validate/` | data (schema + link + license + orphan), contrast, ux_rules, motion, browser checks |
