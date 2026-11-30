"""dist/embeddings/ — vector cho semantic search (P3).

Mặc định dùng *hashing vectors* (từ + trigram ký tự, không dấu) — không cần model, chạy offline,
bắt được gần nghĩa ở mức chính tả/biến thể từ, KHÔNG phải embedding ngữ nghĩa thật.
Nếu đã cài `sentence-transformers` và đặt UID_EMBED_MODEL, sẽ dùng model đó.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import re

from ..config import Paths
from ..core.models import Catalog
from ..core.taxonomy import fold

DIM = 2048


def _features(text: str):
    text = fold(text)
    words = re.findall(r"[a-z0-9]+", text)
    for w in words:
        yield "w:" + w
        padded = f"#{w}#"
        for i in range(len(padded) - 2):
            yield "c:" + padded[i:i + 3]
    for a, b in zip(words, words[1:]):
        yield f"b:{a}_{b}"


def hash_vector(text: str) -> dict[int, float]:
    v: dict[int, float] = {}
    for f in _features(text):
        h = int.from_bytes(hashlib.blake2b(f.encode(), digest_size=4).digest(), "little")
        idx, sign = h % DIM, (1.0 if (h >> 31) & 1 else -1.0)
        v[idx] = v.get(idx, 0.0) + sign * (2.0 if f.startswith("w:") else 1.0)
    n = math.sqrt(sum(x * x for x in v.values())) or 1.0
    return {k: x / n for k, x in v.items()}


def cosine(a: dict[int, float], b: dict[int, float]) -> float:
    if len(a) > len(b):
        a, b = b, a
    return sum(x * b.get(k, 0.0) for k, x in a.items())


def entity_text(e) -> str:
    d = e.data
    return " ".join([d.get("name", ""), d.get("name_vi", ""), " ".join(d.get("aliases") or []), d.get("summary", ""),
                     d.get("summary_vi", ""), " ".join(d.get("tags") or []), " ".join(d.get("use_when") or [])])


def build_vectors(p: Paths, cat: Catalog) -> dict:
    p.embeddings.mkdir(parents=True, exist_ok=True)
    model = os.environ.get("UID_EMBED_MODEL")
    if model:
        try:
            from sentence_transformers import SentenceTransformer  # type: ignore
            m = SentenceTransformer(model)
            ids = [e.id for e in cat]
            vecs = m.encode([entity_text(e) for e in cat], normalize_embeddings=True).tolist()
            data = {"method": f"st:{model}", "ids": ids, "vectors": vecs}
            (p.embeddings / "vectors.json").write_text(json.dumps(data), encoding="utf-8")
            return {"method": data["method"], "count": len(ids)}
        except ImportError:
            pass
    data = {"method": "hashing-v1", "dim": DIM,
            "vectors": {e.id: {str(k): round(v, 5) for k, v in hash_vector(entity_text(e)).items()} for e in cat}}
    (p.embeddings / "vectors.json").write_text(json.dumps(data), encoding="utf-8")
    return {"method": "hashing-v1", "count": len(cat)}
