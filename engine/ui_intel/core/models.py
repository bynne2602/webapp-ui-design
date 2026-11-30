"""Mô hình dữ liệu tối thiểu. Dữ liệu gốc giữ dạng dict để không khóa schema vào code."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

STATUS_WEIGHT = {"stable": 1.0, "reviewed": 0.7, "draft": 0.4, "deprecated": 0.0}
LINK_FIELDS = ("related", "anti_patterns")
KIND_LINK_FIELDS = {
    "pattern": ("components",),
    "industry": ("must_have_patterns",),
    "anti-pattern": ("fix",),
    "style": ("pairs_well_with", "conflicts_with"),
}


@dataclass
class Entity:
    data: dict[str, Any]
    body: str = ""
    path: Path | None = None

    @property
    def id(self) -> str: return self.data["id"]
    @property
    def kind(self) -> str: return self.data["kind"]
    @property
    def name(self) -> str: return self.data.get("name", self.id)
    @property
    def status(self) -> str: return self.data.get("status", "draft")

    def facet(self, key: str) -> list[str]:
        v = self.data.get(key) or []
        return list(v) if isinstance(v, (list, tuple)) else [v]

    def links(self) -> dict[str, list[str]]:
        out = {f: list(self.data.get(f) or []) for f in LINK_FIELDS}
        for f in KIND_LINK_FIELDS.get(self.kind, ()):
            out[f] = list(self.data.get(f) or [])
        if self.data.get("replaced_by"):
            out["replaced_by"] = [self.data["replaced_by"]]
        return out

    def to_dict(self, with_body: bool = True) -> dict:
        d = dict(self.data)
        if with_body:
            d["body"] = self.body
        if self.path is not None:
            d["_path"] = self.path.as_posix()
        return d


@dataclass
class Catalog:
    entities: dict[str, Entity] = field(default_factory=dict)
    aliases: dict[str, str] = field(default_factory=dict)  # alias id cũ → id hiện tại

    def get(self, eid: str) -> Entity | None:
        eid = self.aliases.get(eid, eid)
        return self.entities.get(eid)

    def by_kind(self, kind: str) -> list[Entity]:
        return [e for e in self.entities.values() if e.kind == kind]

    def __len__(self): return len(self.entities)
    def __iter__(self): return iter(self.entities.values())
