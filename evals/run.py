#!/usr/bin/env python3
"""Chạy eval: retrieval (Recall@k, MRR), audit (recall luật tĩnh), generation (brief chứa entity mong đợi),
visual (critique máy trên example + golden screen; cần Playwright, chỉ chạy khi gọi rõ).

    python evals/run.py                 # retrieval + audit + generation, so với baseline
    python evals/run.py --suite visual  # render + critique từng trang trong evals/visual/cases.jsonl
    python evals/run.py --suite retrieval --k 3 -v
    python evals/run.py --save-baseline
Exit 1 nếu dưới ngưỡng hoặc tụt so với baseline quá 2 điểm %.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "engine"))

from ui_intel.build.compile import load_catalog, load_references  # noqa: E402
from ui_intel.config import paths as get_paths  # noqa: E402
from ui_intel.core.taxonomy import Taxonomy  # noqa: E402
from ui_intel.retrieval.hybrid import search  # noqa: E402

THRESH = {"retrieval_recall@3": 0.85, "audit_recall": 0.90, "generation_brief": 0.80, "visual_pass_rate": 1.0}


def cases(name):
    return [json.loads(l) for l in (ROOT / "evals" / name / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]


def run_retrieval(ctx, k, verbose):
    p, cat, refs, tax = ctx
    hit_k = rr = 0
    rows = []
    cs = cases("retrieval")
    for c in cs:
        res = [h.id for h in search(c["query"], cat, tax, p, refs, limit=10, **(c.get("facets") or {}))]
        exp = set(c.get("expect_any") or [])
        rank = next((i + 1 for i, r in enumerate(res) if r in exp), None)
        ok = rank is not None and rank <= c.get("k", k)
        hit_k += ok
        rr += 1 / rank if rank else 0
        rows.append((c["id"], ok, rank, c["query"], res[:3]))
    if verbose:
        for r in rows:
            print(f"  {'✓' if r[1] else '✗'} {r[0]} rank={r[2]} {r[3]!r} → {r[4]}")
    return {f"retrieval_recall@{k}": hit_k / len(cs), "retrieval_mrr": rr / len(cs), "retrieval_n": len(cs)}


def run_audit(verbose):
    from ui_intel.validate.ux_rules import check_html
    found_total = exp_total = fp = 0
    for c in cases("audit"):
        html = (ROOT / "evals" / "fixtures" / c["fixture"]).read_text(encoding="utf-8")
        got = {f.entity for f in check_html(html) }
        exp = set(c["expected_issues"])
        exp_total += len(exp)
        found_total += len(exp & got)
        if not exp:
            fp += len([f for f in check_html(html) if f.severity in ("critical", "major")])
        if verbose:
            print(f"  {c['id']}: thiếu {sorted(exp - got)} · thừa {sorted(got - exp)}")
    return {"audit_recall": found_total / max(exp_total, 1), "audit_false_positive_errors": fp}


def run_generation(ctx, verbose):
    from ui_intel.generate.brief import build_brief
    p, cat, refs, tax = ctx
    ok = 0
    cs = cases("generation")
    for c in cs:
        b = build_brief(cat, tax, p, refs, c["query"], **(c.get("brief") or {}))
        blob = json.dumps(b, ensure_ascii=False)
        miss = [e for e in c.get("expect_all") or [] if e not in blob]
        ok += not miss
        if verbose:
            print(f"  {'✓' if not miss else '✗'} {c['id']} thiếu {miss}")
    return {"generation_brief": ok / len(cs), "generation_note": "chỉ kiểm brief; chất lượng code chấm tay theo rubrics/generation.md"}


def run_visual(verbose):
    """Điểm máy (polish/ux/responsive/target/runtime). Thẩm mỹ chấm thêm bằng evals/visual/judge.md."""
    import tempfile
    from ui_intel.review.critique import critique
    from ui_intel.validate.browser import BrowserUnavailable, launch
    try:
        pw, b = launch(); b.close(); pw.stop()
    except (BrowserUnavailable, Exception) as exc:  # noqa: BLE001
        print(f"  bỏ qua visual: {exc}")
        return {}
    ok, scores = 0, []
    cs = cases("visual")
    out_root = Path(tempfile.mkdtemp(prefix="uid-visual-"))
    for c in cs:
        (out_root / c["id"]).mkdir(parents=True, exist_ok=True)
        rep = critique(str(ROOT / c["page"]), out_root / c["id"])
        good = rep["score"] >= c.get("min_score", 85) and (rep["pass"] or not c.get("must_pass", True))
        ok += good
        scores.append(rep["score"])
        if verbose or not good:
            print(f"  {'✓' if good else '✗'} {c['id']} {c['page']} {rep['score']}/100" + ("" if good else f" · {rep['fixes'][:3]}"))
    print(f"  ảnh render: {out_root}")
    return {"visual_pass_rate": ok / len(cs), "visual_mean_score": sum(scores) / len(scores) / 100}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--suite", choices=["retrieval", "audit", "generation", "visual", "all"], default="all")
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("-v", "--verbose", action="store_true")
    ap.add_argument("--save-baseline", action="store_true")
    a = ap.parse_args(argv)
    p = get_paths(ROOT)
    ctx = (p, load_catalog(p), load_references(p), Taxonomy.load(p.taxonomy))
    res = {}
    if a.suite in ("retrieval", "all"):
        res |= run_retrieval(ctx, a.k, a.verbose)
    if a.suite in ("audit", "all"):
        res |= run_audit(a.verbose)
    if a.suite in ("generation", "all"):
        res |= run_generation(ctx, a.verbose)
    if a.suite == "visual":
        res |= run_visual(a.verbose)
    base_f = ROOT / "evals" / "baselines" / "latest.json"
    base = json.loads(base_f.read_text()) if base_f.exists() else {}
    fail = []
    for key, val in res.items():
        if not isinstance(val, float):
            continue
        b = base.get(key)
        delta = f" (baseline {b:.3f})" if isinstance(b, float) else ""
        print(f"{key:28s} {val:.3f}{delta}")
        if key in THRESH and val < THRESH[key]:
            fail.append(f"{key} {val:.3f} < {THRESH[key]}")
        if isinstance(b, float) and val < b - 0.02:
            fail.append(f"{key} tụt {b:.3f} → {val:.3f}")
    if a.save_baseline:
        base_f.write_text(json.dumps(base | res, indent=2, ensure_ascii=False) + "\n")
        print(f"lưu {base_f.relative_to(ROOT)}")
    for f in fail:
        print("FAIL", f)
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
