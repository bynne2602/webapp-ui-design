"""dist/graph.json: nút = entity/token/reference, cạnh = related/anti/fix/components/tokens/refs."""
from __future__ import annotations

import json

from ..config import Paths
from ..core.models import Catalog


def build_graph(cat: Catalog, refs: list[dict]) -> dict:
    nodes, edges = [], []
    for e in cat:
        nodes.append({"id": e.id, "kind": e.kind, "name": e.name, "status": e.status})
        for rel, targets in e.links().items():
            for t in targets:
                edges.append({"from": e.id, "to": t, "rel": rel})
        for t in e.data.get("tokens") or []:
            edges.append({"from": e.id, "to": t, "rel": "token"})
        for r in e.data.get("references") or []:
            edges.append({"from": e.id, "to": r, "rel": "reference"})
    for r in refs:
        nodes.append({"id": r["id"], "kind": "reference", "name": r.get("name")})
        for fld in ("styles", "components", "patterns", "layouts", "motion"):
            for t in r.get(fld) or []:
                edges.append({"from": r["id"], "to": t, "rel": "illustrates"})
    return {"nodes": nodes, "edges": edges}


def write_graph(p: Paths, cat: Catalog, refs: list[dict]) -> dict:
    g = build_graph(cat, refs)
    p.graph_json.write_text(json.dumps(g, ensure_ascii=False), encoding="utf-8")
    return g


def neighbors(graph: dict, start: str, depth: int = 1, undirected: bool = True) -> list[tuple[str, str, int]]:
    """BFS; trả (id, rel, khoảng cách)."""
    adj: dict[str, list[tuple[str, str]]] = {}
    for ed in graph["edges"]:
        adj.setdefault(ed["from"], []).append((ed["to"], ed["rel"]))
        if undirected:
            adj.setdefault(ed["to"], []).append((ed["from"], "←" + ed["rel"]))
    seen = {start}
    out = []
    frontier = [start]
    for d in range(1, depth + 1):
        nxt = []
        for n in frontier:
            for m, rel in adj.get(n, []):
                if m not in seen:
                    seen.add(m)
                    out.append((m, rel, d))
                    nxt.append(m)
        frontier = nxt
    return out
