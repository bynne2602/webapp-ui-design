"""catalog/*.md → dist/catalog.json (nguồn duy nhất cho search/show)."""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

from .. import SCHEMA_VERSION, __version__
from ..config import Paths
from ..core.loader import iter_entity_files, iter_jsonl, load_entity_file
from ..core.models import Catalog, Entity


def load_catalog(p: Paths, strict: bool = False) -> Catalog:
    cat = Catalog()
    for f in iter_entity_files(p.catalog):
        try:
            data, body = load_entity_file(f)
        except Exception as exc:  # validator báo lỗi chi tiết; ở đây chỉ bỏ qua
            if strict:
                raise
            continue
        if "id" not in data:
            continue
        e = Entity(data=data, body=body, path=f.relative_to(p.home))
        cat.entities[e.id] = e
    for e in cat.entities.values():
        for a in e.data.get("aliases") or []:
            if a.count(".") == 1 and a.split(".")[0] in {"fnd", "sty", "cmp", "ptn", "lay", "mot", "int", "ux", "a11y", "plt", "ind", "anti"}:
                cat.aliases[a] = e.id
    return cat


def load_references(p: Paths) -> list[dict]:
    refs: list[dict] = []
    mdir = p.references / "manifests"
    if mdir.exists():
        for f in sorted(mdir.glob("*.jsonl")):
            for _, r in iter_jsonl(f):
                r["_manifest"] = f.name
                refs.append(r)
    adir = p.references / "annotations"
    ann = {}
    if adir.exists():
        for f in sorted(adir.glob("ref-*.json")):
            a = json.loads(f.read_text(encoding="utf-8"))
            ann[a["ref"]] = a
    for r in refs:
        a = ann.get(r["id"])
        r["annotation"] = {"review_status": a["review_status"], "entities": sorted({i["entity"] for i in a["items"]})} if a else None
    return refs


def dataset_version(n: int) -> str:
    return f"{dt.date.today():%Y.%m}+{n}"


def compile_catalog(p: Paths) -> dict:
    cat = load_catalog(p)
    refs = load_references(p)
    out = {
        "meta": {
            "engine": __version__,
            "schema": SCHEMA_VERSION,
            "dataset": dataset_version(len(cat)),
            "built": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "counts": {},
        },
        "entities": [e.to_dict() for e in sorted(cat, key=lambda e: e.id)],
        "aliases": cat.aliases,
        "references": refs,
    }
    for e in cat:
        out["meta"]["counts"][e.kind] = out["meta"]["counts"].get(e.kind, 0) + 1
    out["meta"]["counts"]["reference"] = len(refs)
    p.dist.mkdir(parents=True, exist_ok=True)
    p.catalog_json.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def load_compiled(p: Paths) -> tuple[Catalog, list[dict]]:
    """Đọc dist/catalog.json; nếu chưa build thì đọc thẳng từ nguồn."""
    if p.catalog_json.exists():
        raw = json.loads(p.catalog_json.read_text(encoding="utf-8"))
        cat = Catalog(aliases=raw.get("aliases", {}))
        for d in raw["entities"]:
            d = dict(d)
            body = d.pop("body", "")
            path = d.pop("_path", None)
            cat.entities[d["id"]] = Entity(d, body, Path(path) if path else None)
        return cat, raw.get("references", [])
    return load_catalog(p), load_references(p)
