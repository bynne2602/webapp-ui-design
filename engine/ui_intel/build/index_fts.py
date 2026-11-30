"""dist/search.db: SQLite FTS5, trọng số cột theo công thức xếp hạng (name×3, aliases×3, summary×2, tags×2, body×1)."""
from __future__ import annotations

import json
import sqlite3

from ..config import Paths
from ..core.models import Catalog
from ..core.taxonomy import fold

COLUMNS = ("name", "aliases", "summary", "tags", "body")
WEIGHTS = (3.0, 3.0, 2.0, 2.0, 1.0)


def doc_fields(e) -> dict[str, str]:
    d = e.data
    return {
        "name": f"{d.get('name','')} {d.get('name_vi','')} {e.id} {e.id.split('.',1)[1].replace('-',' ')}",
        "aliases": " ".join(d.get("aliases") or []),
        "summary": f"{d.get('summary','')} {d.get('summary_vi','')}",
        "tags": " ".join(d.get("tags") or []) + " " + " ".join(d.get("use_when") or []),
        "body": e.body,
    }


def build_fts(p: Paths, cat: Catalog) -> int:
    p.dist.mkdir(parents=True, exist_ok=True)
    if p.search_db.exists():
        p.search_db.unlink()
    con = sqlite3.connect(p.search_db)
    con.execute("CREATE VIRTUAL TABLE fts USING fts5(id UNINDEXED, name, aliases, summary, tags, body,"
                " tokenize = \"unicode61 remove_diacritics 2 tokenchars '-'\")")
    con.execute("CREATE TABLE meta(id TEXT PRIMARY KEY, kind TEXT, status TEXT, facets TEXT)")
    for e in cat:
        f = doc_fields(e)
        con.execute("INSERT INTO fts VALUES (?,?,?,?,?,?)", (e.id, *(fold(f[c]) for c in COLUMNS)))
        facets = {k: e.facet(k) for k in ("platforms", "form_factors", "industries", "styles", "surfaces", "input_modes")}
        con.execute("INSERT INTO meta VALUES (?,?,?,?)", (e.id, e.kind, e.status, json.dumps(facets)))
    con.commit()
    con.close()
    return len(cat)
