"""Điểm vào tìm kiếm: lọc facet → BM25 (+ semantic) → ranking."""
from __future__ import annotations

from dataclasses import dataclass

from ..core.taxonomy import Taxonomy
from .keyword import keyword_scores
from .ranking import combine, facet_match
from .semantic import semantic_scores


@dataclass
class Hit:
    id: str
    score: float
    entity: object


def ref_index(refs: list[dict], min_score: int = 3) -> dict[str, int]:
    idx: dict[str, int] = {}
    for r in refs:
        q = (r.get("quality") or {}).get("score", 0)
        for fld in ("styles", "components", "patterns", "layouts", "motion"):
            for eid in r.get(fld) or []:
                idx[eid] = max(idx.get(eid, 0), q)
    return idx


def search(query: str, catalog, taxonomy: Taxonomy, paths=None, refs=None, kind=None, limit=8,
           semantic: bool = True, include_deprecated=False, **facets) -> list[Hit]:
    norm = {}
    for k, v in facets.items():
        if v:
            field = {"platform": "platforms", "form_factor": "form_factors", "industry": "industries", "style": "styles",
                     "surface": "surfaces", "input_mode": "input_modes", "theme": "themes"}[k]
            norm[k] = taxonomy.normalize_facet(field, v) if taxonomy else v
    fm = {}
    for e in catalog:
        if kind and e.kind != kind:
            continue
        if e.status == "deprecated" and not include_deprecated:
            continue
        m = facet_match(e, norm)
        if m is not None:
            fm[e.id] = m
    db = paths.search_db if paths is not None else None
    bm, _ = keyword_scores(query, [e for e in catalog if e.id in fm], taxonomy, db)
    bm = {k: v for k, v in bm.items() if k in fm}
    sem = semantic_scores(query, paths) if (semantic and paths is not None) else {}
    sem = {k: v for k, v in sem.items() if k in fm}
    scores = combine(bm, sem, fm, catalog, ref_index(refs or []))
    ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))[:limit]
    return [Hit(i, s, catalog.get(i)) for i, s in ranked]
