"""Nạp từ vựng kiểm soát: giá trị facet, alias, synonym, tag."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

from .loader import load_yaml

FACET_FILES = {
    "platforms": "platforms.yaml",
    "form_factors": "form-factors.yaml",
    "input_modes": "input-modes.yaml",
    "surfaces": "surfaces.yaml",
    "industries": "industries.yaml",
    "styles": "styles.yaml",
    "themes": "themes.yaml",
}


def fold(text: str) -> str:
    """Bỏ dấu tiếng Việt + lowercase, để so khớp không dấu ('thanh tab dưới' ~ 'thanh tab duoi')."""
    text = text.replace("đ", "d").replace("Đ", "D")
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(c for c in nfkd if not unicodedata.combining(c)).lower().strip()


@dataclass
class Taxonomy:
    root: Path
    kinds: dict = field(default_factory=dict)
    facets: dict[str, dict] = field(default_factory=dict)
    facet_aliases: dict[str, dict[str, str]] = field(default_factory=dict)
    tags: dict[str, dict] = field(default_factory=dict)
    tag_aliases: dict[str, str] = field(default_factory=dict)
    synonyms: list[dict] = field(default_factory=list)
    states: set[str] = field(default_factory=set)
    frameworks: set[str] = field(default_factory=set)
    licenses: dict[str, dict] = field(default_factory=dict)
    motion_subtypes: set[str] = field(default_factory=set)
    density: list[str] = field(default_factory=list)

    @classmethod
    def load(cls, root: Path) -> "Taxonomy":
        t = cls(root=root)
        k = load_yaml(root / "kinds.yaml")
        t.kinds = k["kinds"]
        for facet, fname in FACET_FILES.items():
            y = load_yaml(root / fname)
            t.facets[facet] = y.get("values", {})
            t.facet_aliases[facet] = {fold(a): v for a, v in (y.get("aliases") or {}).items()}
            if facet == "themes":
                t.density = y.get("density", [])
        st = load_yaml(root / "states.yaml")
        t.states = set(st["values"]) | set((st.get("aliases") or {}).keys())
        t.frameworks = set(load_yaml(root / "frameworks.yaml")["values"])
        t.licenses = load_yaml(root / "licenses.yaml")["values"]
        t.motion_subtypes = set(load_yaml(root / "motion-subtypes.yaml")["values"])
        tg = load_yaml(root / "tags.yaml") or {}
        t.tags = tg.get("tags", {}) or {}
        for tag, meta in t.tags.items():
            for a in (meta or {}).get("aliases", []) or []:
                t.tag_aliases[fold(a)] = tag
        sy = load_yaml(root / "synonyms.yaml") or {}
        t.synonyms = sy.get("groups", []) or []
        return t

    # ---- facets
    def normalize_facet(self, facet: str, value: str | None) -> str | None:
        if value is None:
            return None
        v = fold(value)
        if v in self.facets.get(facet, {}):
            return v
        return self.facet_aliases.get(facet, {}).get(v, value)

    def valid_facet(self, facet: str, value: str) -> bool:
        if facet == "density":
            return value in self.density
        return value in self.facets.get(facet, {})

    def prefix_for(self, kind: str) -> str:
        return self.kinds[kind]["prefix"]

    def kind_for_id(self, eid: str) -> str | None:
        for kind, meta in self.kinds.items():
            if eid.startswith(meta["prefix"]):
                return kind
        return None

    # ---- search expansion
    @property
    def _syn_index(self) -> list[tuple[list[str], list[str]]]:
        return _build_syn_index(tuple((tuple(g.get("terms", [])), tuple(g.get("ids", []))) for g in self.synonyms))

    def expand_query(self, query: str) -> tuple[list[str], list[str]]:
        """Trả về (thuật ngữ bổ sung, id được chỉ định trực tiếp) từ synonyms.yaml."""
        q = " " + re.sub(r"\s+", " ", fold(query)) + " "
        extra: list[str] = []
        boosted: list[str] = []
        for terms, ids in self._syn_index:
            if any(f" {t} " in q for t in terms):
                extra.extend(t for t in terms if f" {t} " not in q)
                boosted.extend(ids)
        return extra, list(dict.fromkeys(boosted))


@lru_cache(maxsize=8)
def _build_syn_index(groups):
    return [([fold(t) for t in terms], list(ids)) for terms, ids in groups]


@lru_cache(maxsize=4)
def load_taxonomy(root: str) -> Taxonomy:
    return Taxonomy.load(Path(root))
