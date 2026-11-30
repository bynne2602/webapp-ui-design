"""Công thức xếp hạng (kiến trúc mục 5.3).

score = 0.45·BM25_norm + 0.30·semantic + 0.15·facet_match + 0.05·status + 0.05·ref_quality − penalty(deprecated)
Khi chưa có embedding, trọng số semantic chia lại cho BM25 (0.75) để thang điểm vẫn 0..1.
"""
from __future__ import annotations

from ..core.models import STATUS_WEIGHT

W_BM25, W_SEM, W_FACET, W_STATUS, W_REF = 0.45, 0.30, 0.15, 0.05, 0.05
DEPRECATED_PENALTY = 0.5
FACET_KEYS = {"platform": "platforms", "form_factor": "form_factors", "industry": "industries", "style": "styles",
              "surface": "surfaces", "input_mode": "input_modes", "theme": "themes"}


def facet_match(entity, filters: dict[str, str | None]) -> float | None:
    """1.0 khớp chính xác, 0.5 khớp qua 'any'/không khai báo, None = loại."""
    vals = []
    for key, value in filters.items():
        if not value:
            continue
        field = FACET_KEYS[key]
        have = entity.facet(field)
        if value in have:
            vals.append(1.0)
        elif not have or "any" in have:
            vals.append(0.5)
        else:
            return None
    return sum(vals) / len(vals) if vals else 0.5


def ref_quality(entity_id: str, ref_index: dict[str, int]) -> float:
    return ref_index.get(entity_id, 0) / 5.0


def combine(bm25: dict[str, float], sem: dict[str, float], facet: dict[str, float], catalog, ref_index) -> dict[str, float]:
    mx = max(bm25.values(), default=0.0) or 1.0
    use_sem = bool(sem)
    wb = W_BM25 if use_sem else W_BM25 + W_SEM
    out = {}
    for eid in set(bm25) | ({k for k, v in sem.items() if v > 0.15} if use_sem else set()):
        if eid not in facet:
            continue
        e = catalog.get(eid)
        if e is None:
            continue
        s = wb * (bm25.get(eid, 0.0) / mx)
        if use_sem:
            s += W_SEM * sem.get(eid, 0.0)
        s += W_FACET * facet[eid] + W_STATUS * STATUS_WEIGHT.get(e.status, 0.4) + W_REF * ref_quality(eid, ref_index)
        if e.status == "deprecated":
            s -= DEPRECATED_PENALTY
        out[eid] = round(s, 4)
    return out
