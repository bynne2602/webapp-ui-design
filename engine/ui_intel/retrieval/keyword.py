"""BM25 (FTS5 nếu có dist/search.db, nếu không thì BM25 thuần Python) + mở rộng synonym."""
from __future__ import annotations

import math
import re
import sqlite3
from collections import Counter

from ..build.index_fts import COLUMNS, WEIGHTS, doc_fields
from ..core.taxonomy import fold

STOP = {"a", "an", "the", "for", "of", "and", "or", "to", "in", "on", "with", "cho", "va", "cua", "la", "cac", "mot", "nhung",
        "trong", "khi", "de", "voi", "co", "the", "nao", "gi", "ui", "giao", "dien"}


def tokenize(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9][a-z0-9-]*", fold(text)) if t not in STOP and len(t) > 1]


def fts_scores(db_path, terms: list[str]) -> dict[str, float]:
    if not terms:
        return {}
    q = " OR ".join('"' + t.replace('"', "") + '"' for t in dict.fromkeys(terms))
    con = sqlite3.connect(db_path)
    try:
        w = ", ".join(str(x) for x in (0.0, *WEIGHTS))
        rows = con.execute(f"SELECT id, bm25(fts, {w}) FROM fts WHERE fts MATCH ? ORDER BY 2 LIMIT 200", (q,)).fetchall()
    finally:
        con.close()
    return {i: -s for i, s in rows}  # bm25() của SQLite trả số âm: càng nhỏ càng tốt


class PyBM25:
    """BM25F đơn giản, dùng khi chưa build search.db."""

    def __init__(self, entities, k1=1.2, b=0.75):
        self.k1, self.b = k1, b
        self.docs = {}
        for e in entities:
            f = doc_fields(e)
            tf = Counter()
            for col, wt in zip(COLUMNS, WEIGHTS):
                for t in tokenize(f[col]):
                    tf[t] += wt
            self.docs[e.id] = tf
        self.N = len(self.docs) or 1
        self.avg = sum(sum(tf.values()) for tf in self.docs.values()) / self.N
        self.df = Counter(t for tf in self.docs.values() for t in tf)

    def scores(self, terms):
        out = {}
        for did, tf in self.docs.items():
            dl = sum(tf.values())
            s = 0.0
            for t in set(terms):
                if t in tf:
                    idf = math.log(1 + (self.N - self.df[t] + 0.5) / (self.df[t] + 0.5))
                    s += idf * tf[t] * (self.k1 + 1) / (tf[t] + self.k1 * (1 - self.b + self.b * dl / self.avg))
            if s > 0:
                out[did] = s
        return out


def keyword_scores(query: str, catalog, taxonomy, db_path=None) -> tuple[dict[str, float], list[str]]:
    extra, boosted = taxonomy.expand_query(query) if taxonomy else ([], [])
    terms = tokenize(query) + [t for x in extra for t in tokenize(x)]
    if db_path is not None and db_path.exists():
        raw = fts_scores(db_path, terms)
    else:
        raw = PyBM25(catalog).scores(terms)
    # khớp nguyên id/slug trong query (vd "cmp.tab-bar" hoặc "tab-bar")
    fq = fold(query)
    fq_sp = " " + re.sub(r"[\s\-_/]+", " ", fq) + " "
    top = max(raw.values(), default=1.0)
    for e in catalog:
        slug = e.id.split(".", 1)[1]
        if e.id in fq or re.search(rf"(^|\s){re.escape(slug)}(\s|$)", fq):
            raw[e.id] = raw.get(e.id, 0.0) + top
            continue
        # khớp nguyên cụm tên / tên Việt / alias (≥ 2 từ hoặc ≥ 5 ký tự) → ưu tiên mạnh hơn synonym một từ
        best = 0
        for ph in (slug.replace("-", " "), e.name, e.data.get("name_vi", ""), *(e.data.get("aliases") or [])):
            f = re.sub(r"[\s\-_/]+", " ", fold(str(ph))).strip()
            if f and (" " in f or len(f) >= 5) and f" {f} " in fq_sp:
                best = max(best, len(f.split()))
        if best:
            raw[e.id] = raw.get(e.id, 0.0) + top * min(1.0, 0.5 * best)
    allowed = {e.id for e in catalog}
    for i in boosted:
        if i in allowed:
            raw[i] = raw.get(i, 0.0) + 0.6 * max(raw.values(), default=1.0)
    return raw, boosted
