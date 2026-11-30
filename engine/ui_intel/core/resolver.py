"""Gộp base + overrides theo thứ tự kế thừa (mục 2.3 của kiến trúc).

base
 └─ form_factor_overrides[ff]
     └─ platform_overrides[platform]
         └─ platform_overrides[platform].form_factors[ff]   # cụ thể nhất thắng
             └─ industry_constraints (từ ind.<industry>)    # ràng buộc ngành áp chồng
"""
from __future__ import annotations

import copy
from typing import Any

from .models import Catalog, Entity

OVERRIDE_KEYS = ("platform_overrides", "form_factor_overrides")
APPEND_KEYS = {"notes", "a11y", "checklist", "avoid_when", "use_when", "content_rules", "constraints"}


def deep_merge(base: Any, over: Any, key: str | None = None) -> Any:
    """dict: gộp đệ quy; list ở APPEND_KEYS: nối (bỏ trùng); còn lại: over thắng."""
    if isinstance(base, dict) and isinstance(over, dict):
        out = dict(base)
        for k, v in over.items():
            out[k] = deep_merge(base.get(k), v, k) if k in base else copy.deepcopy(v)
        return out
    if isinstance(base, list) and isinstance(over, list) and key in APPEND_KEYS:
        return list(dict.fromkeys([*base, *over]))
    return copy.deepcopy(over)


def resolve(entity: Entity, platform: str | None = None, form_factor: str | None = None,
            industry: str | None = None, catalog: Catalog | None = None) -> dict:
    d = copy.deepcopy(entity.data)
    pov = d.pop("platform_overrides", {}) or {}
    fov = d.pop("form_factor_overrides", {}) or {}
    applied: list[str] = []
    if form_factor and form_factor in fov:
        d = deep_merge(d, fov[form_factor]); applied.append(f"form_factor:{form_factor}")
    if platform and platform in pov:
        p = copy.deepcopy(pov[platform])
        nested = p.pop("form_factors", {}) or {}
        d = deep_merge(d, p); applied.append(f"platform:{platform}")
        if form_factor and form_factor in nested:
            d = deep_merge(d, nested[form_factor]); applied.append(f"platform:{platform}/{form_factor}")
    if industry and catalog is not None:
        ind = catalog.get(industry if industry.startswith("ind.") else f"ind.{industry}")
        if ind is not None:
            cons = (ind.data.get("industry_constraints") or {})
            layer = cons.get(entity.kind) or {}
            layer = deep_merge(layer, cons.get(entity.id) or {}) if cons.get(entity.id) else layer
            if layer:
                d = deep_merge(d, layer); applied.append(f"industry:{ind.id}")
            # luôn đính kèm các điều cấm/nhắc chung của ngành
            d.setdefault("industry_notes", [])
            d["industry_notes"] = list(dict.fromkeys([*d["industry_notes"], *(ind.data.get("forbidden") or [])]))
    d["resolved"] = {"platform": platform, "form_factor": form_factor, "industry": industry, "applied": applied}
    return d
