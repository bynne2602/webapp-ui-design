"""Định dạng output: text gọn (mặc định, tiết kiệm token cho agent), json, markdown."""
from __future__ import annotations

import json

SKIP_SHOW = {"body", "_path", "sources", "maintainers", "summary", "updated", "version", "resolved"}


def hit_line(h, platform=None, form_factor=None) -> str:
    e = h.entity
    d = e.data
    lines = [f"{e.id:30} {e.name}  [{e.kind} · {e.status}]  score {h.score:.2f}", f"  {d.get('summary_vi') or d.get('summary')}"]
    key = platform or form_factor
    if key:
        ov = (d.get("platform_overrides") or {}).get(platform) or (d.get("form_factor_overrides") or {}).get(form_factor)
        if ov and ov.get("notes"):
            lines.append(f"  {key}: {'; '.join(ov['notes'][:2])}")
    rel = (d.get("related") or [])[:3] + (d.get("anti_patterns") or [])[:2]
    if rel:
        lines.append(f"  related: {', '.join(rel)}")
    return "\n".join(lines)


def _fmt_value(v, indent=4) -> str:
    pad = " " * indent
    if isinstance(v, list):
        if all(isinstance(x, str) for x in v) and sum(len(x) for x in v) < 110:
            return ", ".join(v)
        return "\n" + "\n".join(pad + "- " + (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)) for x in v)
    if isinstance(v, dict):
        return "\n" + "\n".join(pad + f"{k}: " + (_fmt_value(x, indent + 2) if isinstance(x, (dict, list)) else str(x)) for k, x in v.items())
    return str(v)


def entity_text(d: dict, full: bool = False, body: str = "") -> str:
    head = f"{d['id']}  {d.get('name')} / {d.get('name_vi')}  [{d.get('kind')} · {d.get('status')} · v{d.get('version')}]"
    out = [head, f"  {d.get('summary_vi')}"]
    r = d.get("resolved") or {}
    if r.get("applied"):
        out.append(f"  resolved: {' → '.join(r['applied'])}")
    order = ["use_when", "avoid_when", "anatomy", "variants", "sizes", "states", "behavior", "content_rules", "native_equivalent",
             "problem", "solution", "steps", "components", "regions", "grid", "breakpoints", "content_priority", "sections",
             "trigger", "duration_token", "easing_token", "properties", "choreography", "reduced_motion_fallback",
             "gesture", "affordance", "feedback", "conflicts", "principle", "apply_checklist", "criterion", "level", "fix_patterns",
             "navigation_model", "metrics", "must_follow", "review_rejection_risks", "user_expectations", "trust_signals", "regulations",
             "color_semantics", "must_have_patterns", "forbidden", "symptom", "why_bad", "fix", "visual_traits", "performance_cost", "a11y_risks",
             "scale", "rules", "notes", "industry_notes", "a11y", "tokens", "related", "anti_patterns", "references", "checklist"]
    if not full:
        order = [k for k in order if k not in ("scale", "implementations")]
    for k in order:
        if d.get(k) not in (None, [], {}, ""):
            out.append(f"  {k}: {_fmt_value(d[k])}")
    if full:
        if d.get("implementations"):
            for fw, snip in d["implementations"].items():
                code = snip if isinstance(snip, str) else snip.get("code") or snip.get("path")
                out.append(f"  impl[{fw}]:\n" + "\n".join("    " + l for l in str(code).splitlines()))
        if body:
            out.append("\n" + body.strip())
    return "\n".join(out)


def to_json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2, default=str)
