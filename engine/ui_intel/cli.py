"""uid — CLI của ui_intel. Mặc định in text gọn cho agent; thêm --json để parse."""
from __future__ import annotations

import argparse
import json
import runpy
import sys
from pathlib import Path

from . import SCHEMA_VERSION, __version__
from .config import paths as get_paths
from .output.formats import entity_text, hit_line, to_json

FACET_ARGS = ("platform", "form_factor", "industry", "style", "surface", "input_mode", "theme")


def _ctx():
    from .build.compile import load_compiled
    from .core.taxonomy import Taxonomy
    p = get_paths()
    cat, refs = load_compiled(p)
    return p, cat, refs, Taxonomy.load(p.taxonomy)


def _out(args, obj, text: str):
    print(to_json(obj) if getattr(args, "json", False) else text)


def _add_facets(sp, with_style=True):
    sp.add_argument("--platform")
    sp.add_argument("--form-factor", dest="form_factor")
    sp.add_argument("--industry")
    if with_style:
        sp.add_argument("--style")
        sp.add_argument("--surface")
        sp.add_argument("--input-mode", dest="input_mode")


# ------------------------------------------------------------------ build / validate
def cmd_build(a):
    from .build.compile import compile_catalog, load_compiled
    from .build.graph import write_graph
    from .build.index_fts import build_fts
    from .build.tokens_export import export, list_presets
    p = get_paths()
    out = compile_catalog(p)
    cat, refs = load_compiled(p)
    n = build_fts(p, cat)
    g = write_graph(p, cat, refs)
    tok_files = export(p, out_dir=p.dist / "tokens" / "default")
    for pr in list_presets(p):
        tok_files += export(p, out_dir=p.dist / "tokens" / pr, preset=pr)
    if a.export_tokens:
        export(p)  # tokens/exports/default (bản commit vào repo)
        for pr in list_presets(p):
            export(p, preset=pr)
    vec = None
    if a.vector:
        from .build.index_vector import build_vectors
        vec = build_vectors(p, cat)
    res = {"dataset": out["meta"]["dataset"], "counts": out["meta"]["counts"], "fts_docs": n, "graph_edges": len(g["edges"]),
           "token_files": len(tok_files), "vectors": vec, "dist": str(p.dist)}
    _out(a, res, "\n".join([f"built {out['meta']['dataset']} → {p.dist}",
                            "  " + ", ".join(f"{k}:{v}" for k, v in sorted(out['meta']['counts'].items())),
                            f"  search.db {n} docs · graph {len(g['edges'])} edges · tokens {len(tok_files)} files" + (f" · vectors {vec['method']}" if vec else "")]))
    return 0


def cmd_validate(a):
    from .validate.data import validate
    p = get_paths()
    issues = validate(p, strict=a.strict)
    errs = [i for i in issues if i.level == "error"]
    warns = [i for i in issues if i.level == "warning"]
    if a.json:
        print(to_json([i.__dict__ for i in issues]))
    else:
        for i in issues if not a.quiet else errs:
            print(i)
        print(f"\n{len(errs)} lỗi, {len(warns)} cảnh báo" + (" (strict)" if a.strict else ""))
    return 1 if errs else 0


# ------------------------------------------------------------------ lookup
def cmd_search(a):
    from .retrieval.hybrid import search
    p, cat, refs, tax = _ctx()
    kind = a.kind
    if kind and kind not in tax.kinds:
        kind = next((k for k, m in tax.kinds.items() if m["prefix"].rstrip(".") == kind), kind)
    hits = search(a.query, cat, tax, p, refs, kind=kind, limit=a.limit, semantic=not a.no_semantic,
                  **{k: getattr(a, k, None) for k in FACET_ARGS if hasattr(a, k)})
    _out(a, [{"id": h.id, "score": h.score, "name": h.entity.name, "kind": h.entity.kind, "summary_vi": h.entity.data.get("summary_vi")} for h in hits],
         "\n".join(hit_line(h, a.platform, a.form_factor) for h in hits) or "(không có kết quả — thử bỏ bớt facet, hoặc đề xuất entity mới bằng `uid new`)")
    return 0


def cmd_show(a):
    from .core.resolver import resolve
    p, cat, refs, tax = _ctx()
    rc = 0
    blocks, objs = [], []
    for eid in a.ids:
        e = cat.get(eid)
        if e is None:
            from .retrieval.hybrid import search
            sug = [h.id for h in search(eid, cat, tax, p, refs, limit=3)]
            blocks.append(f"không có {eid}. Gợi ý: {', '.join(sug) or '—'}")
            rc = 1
            continue
        plat = tax.normalize_facet("platforms", a.platform) if a.platform else None
        ff = tax.normalize_facet("form_factors", a.form_factor) if a.form_factor else None
        d = resolve(e, plat, ff, a.industry, cat)
        if e.data.get("status") == "deprecated":
            d.setdefault("notes", []).append(f"DEPRECATED → dùng {e.data.get('replaced_by')}")
        objs.append({**d, **({"body": e.body} if a.full else {})})
        blocks.append(entity_text(d, a.full, e.body))
    _out(a, objs if len(objs) != 1 else objs[0], "\n\n".join(blocks))
    return rc


def cmd_related(a):
    from .build.graph import build_graph, neighbors
    p, cat, refs, tax = _ctx()
    g = json.loads(p.graph_json.read_text(encoding="utf-8")) if p.graph_json.exists() else build_graph(cat, refs)
    if cat.get(a.id) is None:
        print(f"không có {a.id}")
        return 1
    nb = [n for n in neighbors(g, cat.get(a.id).id, a.depth) if not n[0].startswith("ref-") or a.refs]
    nb = [n for n in nb if "." in n[0] and (cat.get(n[0]) or n[0].startswith("ref-") or a.tokens)]
    rows = [{"id": i, "rel": r, "depth": d, "name": cat.get(i).name if cat.get(i) else ""} for i, r, d in nb]
    _out(a, rows, "\n".join(f"{'  ' * (r['depth'] - 1)}{r['rel']:>16} → {r['id']:30} {r['name']}" for r in rows) or "(không có liên kết)")
    return 0


def _ref_ok(r, show_all):
    if show_all:
        return True
    ann = r.get("annotation") or {}
    return (r.get("quality") or {}).get("score", 0) >= 3 and ann.get("review_status") == "reviewed"


def _media_path(p, r):
    for m in r.get("media") or []:
        ext = Path(m["uri"]).suffix or ".webp"
        f = p.media / m["sha256"][:2] / f"{m['sha256']}{ext}"
        return str(f) if f.exists() else None
    return None


def cmd_refs(a):
    p, cat, refs, tax = _ctx()
    e = cat.get(a.id)
    eid = e.id if e else a.id
    out = []
    for r in refs:
        linked = any(eid in (r.get(f) or []) for f in ("styles", "components", "patterns", "layouts", "motion")) or eid in ((r.get("annotation") or {}).get("entities") or [])
        if e and r["id"] in (e.data.get("references") or []):
            linked = True
        if not linked or not _ref_ok(r, a.all):
            continue
        if a.platform and r.get("platform") not in (a.platform, "any"):
            continue
        out.append({**{k: r.get(k) for k in ("id", "name", "kind", "platform", "form_factor", "theme", "palette")},
                    "quality": (r.get("quality") or {}).get("score"), "url": (r.get("source") or {}).get("url"),
                    "license": (r.get("source") or {}).get("license"), "local_media": _media_path(p, r)})
    out.sort(key=lambda x: -(x["quality"] or 0))
    out = out[: a.limit]
    _out(a, out, "\n".join(f"{r['id']}  {r['name']}  [{r['kind']} · {r['platform']}/{r['form_factor']} · q{r['quality']} · {r['license']}]\n  {r['local_media'] or r['url'] or ''}" for r in out)
         or "(chưa có reference đã duyệt — thêm --all để xem cả bản nháp)")
    return 0


def cmd_refs_like(a):
    from .retrieval.visual import refs_like
    p, cat, refs, tax = _ctx()
    try:
        res = refs_like(a.image, refs, a.limit)
    except ImportError:
        print("cần Pillow: pip install 'ui-intel[image]'")
        return 2
    _out(a, [{"distance": d, "id": r["id"], "name": r["name"]} for d, r in res],
         "\n".join(f"{r['id']}  d={d:2}  {r['name']}" for d, r in res) or "(không có reference nào đủ giống)")
    return 0


def cmd_list(a):
    p, cat, refs, tax = _ctx()
    from .retrieval.ranking import facet_match
    kind = a.kind
    if kind not in tax.kinds:
        kind = next((k for k, m in tax.kinds.items() if m["prefix"].rstrip(".") == kind or m["dir"] == kind), kind)
    filt = {k: getattr(a, k) for k in ("platform", "form_factor", "industry", "style") if getattr(a, k, None)}
    rows = [e for e in sorted(cat, key=lambda e: e.id) if e.kind == kind and facet_match(e, filt) is not None and (not a.status or e.status == a.status)]
    _out(a, [{"id": e.id, "name": e.name, "status": e.status} for e in rows],
         "\n".join(f"{e.id:34} {e.name:32} {e.status}" for e in rows) + f"\n({len(rows)})")
    return 0


# ------------------------------------------------------------------ analyze / generate
def cmd_analyze(a):
    if a.target_kind == "repo":
        from .analyze.platform_detect import detect
        r = detect(a.target)
        txt = "\n".join(f"{k}: {v}" for k, v in r.items())
    elif a.target_kind in ("url", "html"):
        from .analyze.dom import analyze
        r = analyze(a.target)
        txt = "\n".join(f"{k}: {v}" for k, v in r.items())
    elif a.target_kind == "screenshot":
        from .analyze.screenshot import analyze
        r = analyze(a.target)
        txt = "\n".join(f"{k}: {v}" for k, v in r.items())
    else:
        from .analyze.motion import analyze
        r = analyze(a.target)
        txt = "\n".join(f"{k}: {v}" for k, v in r.items())
    _out(a, r, txt)
    return 0


def cmd_brief(a):
    from .generate.brief import brief_markdown, build_brief
    from .generate.prompt import builder_prompt, image_prompt
    p, cat, refs, tax = _ctx()
    b = build_brief(cat, tax, p, refs, a.purpose, a.platform, a.form_factor, a.industry, a.style, a.surface)
    if a.prompt == "image":
        _out(a, {"prompt": image_prompt(b, cat)}, image_prompt(b, cat))
    elif a.prompt == "builder":
        _out(a, {"prompt": builder_prompt(b, cat)}, builder_prompt(b, cat))
    else:
        _out(a, b, brief_markdown(b, cat))
    return 0


def cmd_tokens(a):
    p = get_paths()
    from .build import tokens_export as te
    if a.tokens_cmd == "export":
        targets = te.TARGETS if a.to == "all" else tuple(a.to.split(","))
        files = te.export(p, targets, Path(a.out) if a.out else None, a.preset)
        _out(a, [str(f) for f in files], "\n".join(f"wrote {f}" for f in files))
    elif a.tokens_cmd == "generate":
        from .generate.design_system import generate, write
        res = generate(a.brand_color, a.preset, a.name)
        out = Path(a.out or (p.tokens / "presets" / f"{a.name}.tokens.json"))
        write(res["tokens"], out)
        rep = res["report"]
        _out(a, {**rep, "file": str(out)}, f"wrote {out}\n  light primary {rep['light_primary']} ({rep['contrast']['light on-primary']}:1 với chữ trắng)\n"
             f"  dark primary {rep['dark_primary']} ({rep['contrast']['dark on-primary']}:1 với chữ tối)\n  chạy `uid check contrast --preset {a.name}` để kiểm toàn bộ")
    elif a.tokens_cmd == "list":
        print("\n".join(te.list_presets(p)))
    elif a.tokens_cmd == "get":
        r = te.resolved(p, a.theme, a.preset)
        rows = {k: v["value"] for k, v in r.items() if k.startswith(a.path)}
        _out(a, rows, "\n".join(f"{k} = {v}" for k, v in rows.items()))
    return 0


def cmd_check(a):
    p = get_paths()
    if a.check_cmd == "contrast":
        from .validate.contrast import check_tokens, ratio
        if a.target and Path(a.target).suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
            from .analyze.screenshot import palette
            from PIL import Image  # type: ignore
            pal = palette(Image.open(a.target))
            bg = pal[0]["hex"]
            rows = [{"fg": c["hex"], "bg": bg, "ratio": ratio(c["hex"], bg), "share": c["share"]} for c in pal[1:]]
            _out(a, rows, f"nền chủ đạo {bg}\n" + "\n".join(f"  {r['fg']} {r['ratio']:5}:1 {'OK' if r['ratio'] >= 4.5 else 'chỉ đạt chữ lớn' if r['ratio'] >= 3 else 'FAIL'}" for r in rows))
            return 0
        rows, issues = check_tokens(p, a.preset)
        _out(a, rows, "\n".join(f"{'✓' if r['ok'] else '✗'} {r['theme']:14} {r['fg']:30} / {r['bg']:26} {r['ratio']:5}:1 (≥{r['need']})" for r in rows if a.verbose or not r["ok"])
             + f"\n{sum(r['ok'] for r in rows)}/{len(rows)} cặp đạt")
        return 1 if issues else 0
    if a.check_cmd == "ux":
        from .analyze.dom import fetch
        from .validate.ux_rules import check_html
        html, _ = fetch(a.target)
        f = check_html(html)
        _out(a, [x.__dict__ for x in f], "\n".join(f"[{x.severity}] {x.entity:36} {x.message}  ({x.where})" for x in f) or "không phát hiện lỗi theo luật tĩnh")
        return 1 if any(x.severity == "critical" for x in f) else 0
    if a.check_cmd == "motion":
        from .validate.motion import check_path
        f = check_path(Path(a.target))
        _out(a, f, "\n".join(f"[{x['severity']}] {x['entity']}: {x['message']}" for x in f) or "OK: có fallback reduced-motion")
        return 1 if f else 0
    if a.check_cmd in ("responsive", "a11y", "target-size"):
        from .validate.browser import BrowserUnavailable
        try:
            if a.check_cmd == "responsive":
                from .validate.responsive import check
                vps = [tuple(int(x) for x in v.split("x")) for v in a.viewports.split(",")] if a.viewports else None
                r = check(a.target, vps)
                _out(a, r, "\n".join(f"{'OK ' if x['ok'] else 'FAIL'} {x['viewport']:9} scrollWidth={x['scrollWidth']} vw={x['vw']} tràn={len(x['overflow'])} lỗiJS={len(x['js_errors'])}"
                                     + "".join(f"\n      {o['tag']}.{o['cls']} right={o['right']}" for o in x['overflow'][:3]) for x in r))
                return 0 if all(x["ok"] for x in r) else 1
            from .validate.target_size import check as ts
            small = ts(a.target, 44 if a.touch else 24)
            if a.check_cmd == "target-size":
                _out(a, small, "\n".join(f"{s['tag']:8} {s['w']}x{s['h']}  {s['text']}" for s in small) or "OK")
                return 1 if small else 0
            from .analyze.dom import fetch
            from .validate.ux_rules import check_html
            html, _ = fetch(a.target) if not a.target.startswith("http") else (__import__("urllib.request").request.urlopen(a.target).read().decode("utf-8", "ignore"), "")
            f = [x.__dict__ for x in check_html(html)]
            res = {"static": f, "small_targets": small}
            _out(a, res, "\n".join(f"[{x['severity']}] {x['entity']}: {x['message']}" for x in f) + f"\nvùng chạm < {44 if a.touch else 24}px: {len(small)}")
            return 1 if f or small else 0
        except BrowserUnavailable as exc:
            print(f"bỏ qua: {exc}")
            return 2
    if a.check_cmd == "polish":
        from .validate.browser import BrowserUnavailable
        from .validate.polish import check as polish
        try:
            vps = [tuple(int(x) for x in v.split("x")) for v in a.viewports.split(",")]
            r = polish(a.target, vps)
        except BrowserUnavailable as exc:
            print(f"bỏ qua: {exc}")
            return 2
        lines = []
        for x in r:
            lines.append(f"{x['viewport']:9} điểm {x['score']} ({x['grade']})  cỡ chữ {x['stats']['font_sizes']}  radius {x['stats']['radii']}  font {x['stats']['families']}")
            lines += [f"  [{i['severity']}] {i['rule']}: {i['message']} → {i['fix']}" + (f"\n      vd: {'; '.join(map(str, i['examples'][:3]))}" if i['examples'] else "") for i in x["issues"]]
        _out(a, r, "\n".join(lines))
        return 1 if any(i["severity"] == "major" for x in r for i in x["issues"]) else 0
    return 0


def _render_dir(a, target):
    from .review.render import slug
    return Path(a.out) if a.out else Path(".uid") / "render" / slug(target)


def cmd_render(a):
    from .review.render import render
    from .validate.browser import BrowserUnavailable
    out = _render_dir(a, a.target)
    try:
        r = render(a.target, out, sizes=tuple(a.sizes.split(",")), themes=tuple(a.themes.split(",")), full_page=not a.viewport_only,
                   scale=a.scale, measure=False)
    except BrowserUnavailable as exc:
        print(f"bỏ qua: {exc}")
        return 2
    _out(a, r, "\n".join(f"{out / s['file']}  {s['viewport']}  cao {s['h']}px" + ("  ⚠ tràn ngang" if s["overflow"] else "") for s in r["shots"])
         + ("\nlỗi JS:\n  " + "\n  ".join(r["js_errors"]) if r["js_errors"] else "") + "\n→ mở các ảnh trên để tự kiểm (skill/references/visual-rubric.md)")
    return 1 if r["js_errors"] else 0


def cmd_critique(a):
    from .review.critique import critique
    from .validate.browser import BrowserUnavailable
    out = _render_dir(a, a.target)
    try:
        rep = critique(a.target, out, sizes=tuple(a.sizes.split(",")), themes=tuple(a.themes.split(",")))
    except BrowserUnavailable as exc:
        print(f"bỏ qua: {exc}")
        return 2
    _out(a, rep, (out / "critique.md").read_text(encoding="utf-8"))
    return 0 if rep["pass"] else 1


# ------------------------------------------------------------------ repo tooling
def _run_tool(name, argv):
    p = get_paths()
    tool = p.home / "tools" / name
    old = sys.argv
    sys.argv = [str(tool), *argv]
    try:
        ns = runpy.run_path(str(tool), run_name="__uid__")
        return ns["main"](argv)
    finally:
        sys.argv = old


def cmd_new(a):
    return _run_tool("new_entity.py", [a.kind, a.slug, *(["--subdir", a.subdir] if a.subdir else []), *(["--force"] if a.force else [])])


def cmd_sync(a):
    return _run_tool("sync_skill.py", ["--check"] if a.check else [])


def cmd_media(a):
    import hashlib
    import shutil
    import urllib.request
    p, cat, refs, tax = _ctx()
    import os
    base = a.source or os.environ.get("UID_MEDIA_BASE")
    if not base:
        print("chưa cấu hình nguồn media: đặt UID_MEDIA_BASE (URL hoặc thư mục) hoặc truyền --from. Xem references/STORAGE.md")
        return 2
    coll = None
    if a.collection:
        from .core.loader import load_yaml
        coll = {i["ref"] for i in load_yaml(p.references / "collections" / f"{a.collection}.yaml")["items"]}
    n_ok = n_skip = n_fail = 0
    for r in refs:
        if coll and r["id"] not in coll:
            continue
        for m in r.get("media") or []:
            ext = Path(m["uri"]).suffix or ".webp"
            dest = p.media / m["sha256"][:2] / f"{m['sha256']}{ext}"
            if dest.exists():
                n_skip += 1
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            rel = f"{m['sha256'][:2]}/{m['sha256']}{ext}"
            try:
                if base.startswith(("http://", "https://")):
                    with urllib.request.urlopen(base.rstrip("/") + "/" + rel, timeout=30) as resp:
                        data = resp.read()
                else:
                    data = (Path(base) / rel).read_bytes()
                if hashlib.sha256(data).hexdigest() != m["sha256"]:
                    raise ValueError("sha256 không khớp")
                dest.write_bytes(data)
                n_ok += 1
            except Exception as exc:  # noqa: BLE001
                n_fail += 1
                print(f"  lỗi {r['id']}: {exc}")
    print(f"media: tải {n_ok}, đã có {n_skip}, lỗi {n_fail} → {p.media}")
    return 1 if n_fail else 0


def cmd_stats(a):
    p, cat, refs, tax = _ctx()
    kinds = list(tax.kinds)
    plats = [x for x in tax.facets["platforms"] if x != "any"]
    ffs = [x for x in tax.facets["form_factors"] if x != "any"]

    def count(kind, field, val):
        return sum(1 for e in cat if e.kind == kind and (val in e.facet(field) or "any" in e.facet(field)))
    mat_p = {k: {pl: count(k, "platforms", pl) for pl in plats} for k in kinds}
    mat_f = {k: {f: count(k, "form_factors", f) for f in ffs} for k in kinds}
    status = {}
    for e in cat:
        status[e.status] = status.get(e.status, 0) + 1
    total = {k: len(cat.by_kind(k)) for k in kinds}
    res = {"total": len(cat), "by_kind": total, "status": status, "kind_x_platform": mat_p, "kind_x_form_factor": mat_f,
           "references": len(refs), "references_reviewed": sum(1 for r in refs if _ref_ok(r, False))}
    if a.json:
        print(to_json(res))
        return 0
    L = [f"{len(cat)} entity · {len(refs)} reference ({res['references_reviewed']} đã duyệt, q≥3) · status {status}", "",
         "kind × platform (tính cả 'any')", f"{'':15}{'tổng':>5}" + "".join(f"{x[:7]:>8}" for x in plats)]
    L += [f"{k:15}{total[k]:5}" + "".join(f"{mat_p[k][x]:8}" for x in plats) for k in kinds]
    L += ["", "kind × form factor (tính cả 'any')", f"{'':15}" + "".join(f"{x[:7]:>8}" for x in ffs)]
    L += [f"{k:15}" + "".join(f"{mat_f[k][x]:8}" for x in ffs) for k in kinds]
    gaps = [f"{k}/{x}={mat_p[k][x]}" for k in ("component", "pattern", "layout") for x in plats if 0 < total[k] and mat_p[k][x] < 3]
    if gaps:
        L += ["", "Độ phủ mỏng (< 3): " + ", ".join(gaps)]
    print("\n".join(L))
    return 0


SKILL_TARGETS = {"claude": ".claude/skills/webapp-ui-design", "agents": ".agents/skills/webapp-ui-design"}


def cmd_install_skill(a):
    """Chép skill/ vào dự án hoặc thư mục người dùng (giống `npx ... init`)."""
    import shutil
    import stat

    P = get_paths()
    base = Path.home() if a.global_ else Path(a.dir).resolve()
    targets = [t.strip() for t in (a.target or ("claude,agents" if a.global_ else "claude")).split(",") if t.strip()]
    if "all" in targets:
        targets = list(SKILL_TARGETS)
    code = 0
    for t in targets:
        rel = SKILL_TARGETS.get(t)
        if not rel:
            print(f"✗ target không hợp lệ: {t} (chọn: {', '.join(SKILL_TARGETS)})")
            code = 2
            continue
        dest = base / rel
        if dest.exists() and not (a.force or a.global_):
            print(f"bỏ qua {dest} (đã có, dùng --force)")
            continue
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(P.skill, dest, ignore=shutil.ignore_patterns("__pycache__"))
        for f in dest.rglob("*"):
            if f.is_file() and (f.suffix in (".md", ".cmd") or f.name == "uid"):
                txt = f.read_text(encoding="utf-8")
                new = txt.replace("skill/scripts/uid", f"{rel}/scripts/uid").replace("S=skill/", f"S={rel}/")
                if new != txt:
                    f.write_text(new, encoding="utf-8")
        (dest / "scripts" / ".uid-home").write_text(str(P.home), encoding="utf-8")
        (dest / "scripts" / ".uid-python").write_text(sys.executable, encoding="utf-8")
        u = dest / "scripts" / "uid"
        if u.exists():
            u.chmod(u.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        print(f"✓ {dest}")
    if code == 0:
        print("Xong. Mở Claude Code (hoặc agent tương ứng) và nhờ thiết kế UI — skill tự kích hoạt.")
    return code


def cmd_version(a):
    print(f"ui-intel {__version__} · schema {SCHEMA_VERSION}")
    return 0


# ------------------------------------------------------------------ parser
def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="uid", description="Engine tri thức thiết kế UI (webapp-ui-design)")
    ap.add_argument("--json", action="store_true", help="output JSON")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("build", help="compile catalog, FTS, graph, tokens → dist/")
    s.add_argument("--vector", action="store_true", help="tạo dist/embeddings (hashing hoặc UID_EMBED_MODEL)")
    s.add_argument("--export-tokens", action="store_true", help="ghi lại tokens/exports/ trong repo")
    s.set_defaults(fn=cmd_build)
    s = sub.add_parser("validate", help="schema, taxonomy, link, orphan, license, contrast")
    s.add_argument("--strict", action="store_true")
    s.add_argument("-q", "--quiet", action="store_true", help="chỉ in lỗi")
    s.set_defaults(fn=cmd_validate)

    s = sub.add_parser("search", help="tìm entity")
    s.add_argument("query")
    s.add_argument("--kind")
    s.add_argument("--limit", type=int, default=8)
    s.add_argument("--no-semantic", action="store_true")
    _add_facets(s)
    s.set_defaults(fn=cmd_search)
    s = sub.add_parser("show", help="entity đã resolve theo facet")
    s.add_argument("ids", nargs="+")
    s.add_argument("--full", action="store_true", help="kèm code mẫu + body")
    _add_facets(s, with_style=False)
    s.set_defaults(fn=cmd_show)
    s = sub.add_parser("related", help="đi theo graph")
    s.add_argument("id")
    s.add_argument("--depth", type=int, default=1)
    s.add_argument("--refs", action="store_true")
    s.add_argument("--tokens", action="store_true")
    s.set_defaults(fn=cmd_related)
    s = sub.add_parser("refs", help="reference minh họa entity")
    s.add_argument("id")
    s.add_argument("--platform")
    s.add_argument("--limit", type=int, default=5)
    s.add_argument("--all", action="store_true", help="kể cả chưa duyệt / điểm thấp")
    s.set_defaults(fn=cmd_refs)
    s = sub.add_parser("refs-like", help="reference giống ảnh (phash)")
    s.add_argument("image")
    s.add_argument("--limit", type=int, default=5)
    s.set_defaults(fn=cmd_refs_like)
    s = sub.add_parser("list", help="liệt kê entity theo kind")
    s.add_argument("kind")
    s.add_argument("--status")
    _add_facets(s)
    s.set_defaults(fn=cmd_list)

    s = sub.add_parser("analyze", help="phân tích repo / url / html / screenshot / motion")
    s.add_argument("target_kind", choices=["repo", "url", "html", "screenshot", "motion"])
    s.add_argument("target")
    s.set_defaults(fn=cmd_analyze)
    s = sub.add_parser("brief", help="sinh design brief")
    s.add_argument("--purpose", required=True)
    s.add_argument("--prompt", choices=["image", "builder"], help="in prompt cho generator bên ngoài thay vì brief")
    _add_facets(s)
    s.set_defaults(fn=cmd_brief)

    s = sub.add_parser("tokens", help="design tokens")
    ts = s.add_subparsers(dest="tokens_cmd", required=True)
    t = ts.add_parser("export")
    t.add_argument("--to", default="all", help="css,tailwind,swiftui,compose,flutter,figma,json | all")
    t.add_argument("--preset")
    t.add_argument("--out")
    t = ts.add_parser("generate")
    t.add_argument("--brand-color", required=True)
    t.add_argument("--preset", default="minimal")
    t.add_argument("--name", default="brand")
    t.add_argument("--out")
    ts.add_parser("list")
    t = ts.add_parser("get")
    t.add_argument("path")
    t.add_argument("--theme", default="light")
    t.add_argument("--preset")
    s.set_defaults(fn=cmd_tokens)

    s = sub.add_parser("check", help="kiểm contrast / ux / motion / responsive / a11y / target-size")
    cs = s.add_subparsers(dest="check_cmd", required=True)
    c = cs.add_parser("contrast")
    c.add_argument("target", nargs="?", help="ảnh (png/jpg/webp); bỏ trống = tokens của repo")
    c.add_argument("--preset")
    c.add_argument("-v", "--verbose", action="store_true")
    for name in ("ux", "motion"):
        c = cs.add_parser(name)
        c.add_argument("target")
    c = cs.add_parser("responsive")
    c.add_argument("target")
    c.add_argument("--viewports", help="vd 390x844,768x1024,1440x900")
    for name in ("a11y", "target-size"):
        c = cs.add_parser(name)
        c.add_argument("target")
        c.add_argument("--touch", action="store_true", help="ngưỡng 44px thay vì 24px")
    c = cs.add_parser("polish", help="độ tinh: thang 4px, số cỡ chữ/màu/radius, contrast thật, căn lề… (Playwright)")
    c.add_argument("target")
    c.add_argument("--viewports", default="1280x800,390x844")
    s.set_defaults(fn=cmd_check)

    s = sub.add_parser("render", help="chụp UI ở nhiều viewport/theme để NHÌN kết quả (Playwright)")
    s.add_argument("target")
    s.add_argument("--out", help="thư mục ảnh (mặc định .uid/render/<tên>)")
    s.add_argument("--sizes", default="phone,desktop", help="phone,tablet,desktop,wide hoặc WxH")
    s.add_argument("--themes", default="light", help="light,dark,high-contrast")
    s.add_argument("--viewport-only", action="store_true", help="chỉ chụp màn đầu thay vì cả trang")
    s.add_argument("--scale", type=int, default=1)
    s.set_defaults(fn=cmd_render)

    s = sub.add_parser("critique", help="render + đo polish/UX/responsive/vùng chạm → báo cáo điểm + danh sách sửa + rubric tự nhìn")
    s.add_argument("target")
    s.add_argument("--out")
    s.add_argument("--sizes", default="phone,desktop")
    s.add_argument("--themes", default="light,dark")
    s.set_defaults(fn=cmd_critique)

    s = sub.add_parser("media", help="media của reference")
    ms = s.add_subparsers(dest="media_cmd", required=True)
    m = ms.add_parser("pull")
    m.add_argument("--collection")
    m.add_argument("--from", dest="source", help="URL gốc hoặc thư mục chứa <sha[:2]>/<sha>.<ext>")
    s.set_defaults(fn=cmd_media)

    s = sub.add_parser("new", help="scaffold entity từ templates/entity/")
    s.add_argument("kind")
    s.add_argument("slug")
    s.add_argument("--subdir", help="nhóm component: actions|inputs|navigation|containers|feedback|data|media")
    s.add_argument("--force", action="store_true")
    s.set_defaults(fn=cmd_new)
    s = sub.add_parser("sync-skill", help="sinh adapter từ skill/ (tools/sync_skill.py)")
    s.add_argument("--check", action="store_true", help="chỉ kiểm, fail nếu lệch")
    s.set_defaults(fn=cmd_sync)
    s = sub.add_parser("stats", help="ma trận độ phủ")
    s.set_defaults(fn=cmd_stats)
    s = sub.add_parser("install-skill", aliases=["init"], help="cài skill vào dự án (.claude/skills) hoặc --global (~/.claude/skills, ~/.agents/skills)")
    s.add_argument("--global", dest="global_", action="store_true", help="cài cho mọi dự án")
    s.add_argument("--dir", default=".", help="thư mục dự án (mặc định: thư mục hiện tại)")
    s.add_argument("--target", help="claude,agents hoặc all")
    s.add_argument("--force", action="store_true", help="ghi đè bản đã cài")
    s.set_defaults(fn=cmd_install_skill)

    s = sub.add_parser("version")
    s.set_defaults(fn=cmd_version)
    return ap


def main(argv=None) -> int:
    ap = build_parser()
    # cho phép --json đặt ở cuối lệnh
    argv = list(sys.argv[1:] if argv is None else argv)
    want_json = "--json" in argv
    argv = [x for x in argv if x != "--json"]
    args = ap.parse_args(argv)
    args.json = want_json
    try:
        return args.fn(args) or 0
    except FileNotFoundError as exc:
        print(f"lỗi: {exc}", file=sys.stderr)
        return 2
    except BrokenPipeError:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
