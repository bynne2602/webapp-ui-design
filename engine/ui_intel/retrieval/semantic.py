"""Semantic similarity từ dist/embeddings/vectors.json (xem build/index_vector.py)."""
from __future__ import annotations

import json

from ..build.index_vector import cosine, hash_vector


def semantic_scores(query: str, p) -> dict[str, float]:
    f = p.embeddings / "vectors.json"
    if not f.exists():
        return {}
    data = json.loads(f.read_text(encoding="utf-8"))
    if data.get("method") == "hashing-v1":
        q = hash_vector(query)
        return {eid: max(0.0, cosine(q, {int(k): v for k, v in vec.items()})) for eid, vec in data["vectors"].items()}
    try:
        from sentence_transformers import SentenceTransformer  # type: ignore
    except ImportError:
        return {}
    model = SentenceTransformer(data["method"].split(":", 1)[1])
    qv = model.encode([query], normalize_embeddings=True)[0]
    return {i: float(sum(a * b for a, b in zip(qv, v))) for i, v in zip(data["ids"], data["vectors"])}
