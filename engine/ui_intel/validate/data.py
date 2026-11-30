"""uid validate: schema, taxonomy, ID, link, orphan, override, license, token contrast."""
from __future__ import annotations

import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from ..config import Paths
from ..core.loader import LoadError, iter_entity_files, iter_jsonl, load_entity_file, load_yaml
from ..core.models import KIND_LINK_FIELDS
from ..core.taxonomy import FACET_FILES, Taxonomy
from . import Issue

REQUIRED_SECTIONS = ["Tổng quan", "Khi nào dùng / không dùng", "Giải phẫu & biến thể", "Theo nền tảng", "Trạng thái",
                     "Accessibility", "Code mẫu", "Checklist", "Reference tiêu biểu"]


def schema_registry(schemas_dir: Path) -> tuple[Registry, dict]:
    reg = Registry()
    by_name = {}
    for f in schemas_dir.glob("*.schema.json"):
        s = json.loads(f.read_text(encoding="utf-8"))
        reg = reg.with_resource(s["$id"], Resource.from_contents(s))
        by_name[f.name] = s
    return reg, by_name


def validator_for(name: str, reg, by_name) -> Draft202012Validator:
    return Draft202012Validator(by_name[name], registry=reg)


class DataValidator:
    def __init__(self, p: Paths, strict: bool = False):
        self.p, self.strict = p, strict
        self.issues: list[Issue] = []
        self.tax = Taxonomy.load(p.taxonomy)
        self.reg, self.schemas = schema_registry(p.schemas)
        self.entities: dict[str, tuple[dict, str, Path]] = {}
        self.ref_ids: set[str] = set()

    def add(self, level, code, where, msg):
        if level == "warning" and self.strict and code in {"tag.unregistered", "body.section", "lifecycle.stable", "orphan"}:
            level = "error"
        self.issues.append(Issue(level, code, str(where), msg))

    # ------------------------------------------------------------ entities
    def load(self):
        for f in iter_entity_files(self.p.catalog):
            rel = f.relative_to(self.p.home)
            try:
                data, body = load_entity_file(f)
            except (LoadError, Exception) as exc:
                self.add("error", "parse", rel, str(exc))
                continue
            eid = data.get("id")
            if not eid:
                self.add("error", "id.missing", rel, "thiếu id")
                continue
            if eid in self.entities:
                self.add("error", "id.duplicate", rel, f"{eid} trùng với {self.entities[eid][2]}")
            self.entities[eid] = (data, body, rel)

    def check_entity(self, eid, data, body, rel):
        kind = data.get("kind")
        meta = self.tax.kinds.get(kind)
        if not meta:
            self.add("error", "kind.unknown", rel, f"kind '{kind}' không có trong taxonomy/kinds.yaml")
            return
        v = validator_for(meta["schema"], self.reg, self.schemas)
        for err in sorted(v.iter_errors(data), key=lambda e: list(e.path)):
            loc = "/".join(str(x) for x in err.path) or "(root)"
            self.add("error", "schema", rel, f"{loc}: {err.message[:200]}")
        # ID & vị trí file
        if not eid.startswith(meta["prefix"]):
            self.add("error", "id.prefix", rel, f"{eid} phải bắt đầu bằng {meta['prefix']}")
        if rel.stem != eid:
            self.add("error", "id.filename", rel, f"tên file phải là {eid}.md")
        parts = rel.parts
        if len(parts) < 3 or parts[1] != meta["dir"]:
            self.add("error", "id.dir", rel, f"entity {kind} phải nằm trong catalog/{meta['dir']}/")
        elif meta.get("subdirs") and (len(parts) != 4 or parts[2] not in meta["subdirs"]):
            self.add("error", "id.dir", rel, f"component phải nằm trong một trong {meta['subdirs']}")
        if not re.match(self.tax_slug(), eid.split(".", 1)[1]):
            self.add("error", "id.slug", rel, "slug phải là kebab-case tiếng Anh")
        # facet
        for facet in FACET_FILES:
            for val in data.get(facet) or []:
                if not self.tax.valid_facet(facet, val):
                    self.add("error", "facet.unknown", rel, f"{facet}: '{val}' không có trong taxonomy")
        for val in data.get("density") or []:
            if not self.tax.valid_facet("density", val):
                self.add("error", "facet.unknown", rel, f"density: '{val}'")
        for t in data.get("tags") or []:
            if t not in self.tax.tags:
                self.add("warning", "tag.unregistered", rel, f"tag '{t}' chưa đăng ký trong taxonomy/tags.yaml")
        # overrides chỉ chứa nền tảng / form factor đã khai báo
        plats = set(data.get("platforms") or [])
        for k, ov in (data.get("platform_overrides") or {}).items():
            if k not in self.tax.facets["platforms"] or k == "any":
                self.add("error", "override.platform", rel, f"platform_overrides.{k} không phải platform hợp lệ")
            elif "any" not in plats and k not in plats:
                self.add("error", "override.platform", rel, f"platform_overrides.{k} nhưng platforms = {sorted(plats)}")
            for ff in (ov or {}).get("form_factors", {}) or {}:
                if ff not in self.tax.facets["form_factors"]:
                    self.add("error", "override.form_factor", rel, f"platform_overrides.{k}.form_factors.{ff} không hợp lệ")
        ffs = set(data.get("form_factors") or [])
        for k in (data.get("form_factor_overrides") or {}):
            if k not in self.tax.facets["form_factors"] or k == "any":
                self.add("error", "override.form_factor", rel, f"form_factor_overrides.{k} không hợp lệ")
            elif "any" not in ffs and k not in ffs:
                self.add("error", "override.form_factor", rel, f"form_factor_overrides.{k} nhưng form_factors = {sorted(ffs)}")
        # trường riêng theo kind
        if kind == "component":
            for s in data.get("states") or []:
                if s not in self.tax.states:
                    self.add("error", "state.unknown", rel, f"state '{s}' không có trong taxonomy/states.yaml")
        if kind == "motion" and data.get("subtype") not in self.tax.motion_subtypes:
            self.add("error", "motion.subtype", rel, f"subtype '{data.get('subtype')}' không hợp lệ")
        for fw in (data.get("implementations") or {}):
            if fw not in self.tax.frameworks:
                self.add("error", "framework.unknown", rel, f"implementations.{fw} không có trong taxonomy/frameworks.yaml")
        # body
        heads = [l[3:].strip() for l in body.splitlines() if l.startswith("## ")]
        for sec in REQUIRED_SECTIONS:
            if sec not in heads:
                self.add("warning", "body.section", rel, f"thiếu mục '## {sec}'")
        # vòng đời
        if data.get("status") == "stable":
            if len(data.get("references") or []) < 2 or len(data.get("implementations") or {}) < 2:
                self.add("warning", "lifecycle.stable", rel, "stable cần ≥ 2 reference và code mẫu ≥ 2 framework")

    def tax_slug(self):
        return load_yaml(self.p.taxonomy / "kinds.yaml")["slug_pattern"]

    def check_links(self, token_paths: set[str]):
        ids = set(self.entities)
        aliases = {}
        for eid, (d, _, _) in self.entities.items():
            for a in d.get("aliases") or []:
                aliases[a] = eid
        for eid, (d, _, rel) in self.entities.items():
            fields = ["related", "anti_patterns", *KIND_LINK_FIELDS.get(d.get("kind"), ())]
            for fld in fields:
                for t in d.get(fld) or []:
                    if t not in ids:
                        self.add("error", "link.broken", rel, f"{fld} → {t} không tồn tại")
                    if t == eid:
                        self.add("error", "link.self", rel, f"{fld} trỏ về chính nó")
            for t in d.get("anti_patterns") or []:
                if not t.startswith("anti."):
                    self.add("error", "link.kind", rel, f"anti_patterns chỉ chứa anti.*, có {t}")
            if d.get("replaced_by") and d["replaced_by"] not in ids:
                self.add("error", "link.broken", rel, f"replaced_by → {d['replaced_by']}")
            for t in d.get("tokens") or []:
                if t not in token_paths and not any(tp.startswith(t + ".") for tp in token_paths):
                    self.add("error", "link.token", rel, f"token {t} không có trong tokens/")
            for r in d.get("references") or []:
                if r not in self.ref_ids:
                    self.add("error", "link.reference", rel, f"reference {r} không có trong manifests")

    def check_orphans(self):
        mentioned: set[str] = set()
        for eid, (d, body, _) in self.entities.items():
            for v in json.dumps(d, ensure_ascii=False).split('"'):
                if v in self.entities and v != eid:
                    mentioned.add(v)
            for m in re.findall(r"\b(?:fnd|sty|cmp|ptn|lay|mot|int|ux|a11y|plt|ind|anti)\.[a-z0-9-]+", body):
                if m != eid:
                    mentioned.add(m)
        skill_text = ""
        if self.p.skill.exists():
            for f in self.p.skill.rglob("*.md"):
                skill_text += f.read_text(encoding="utf-8")
        for eid, (_, _, rel) in self.entities.items():
            if eid not in mentioned and eid not in skill_text:
                self.add("warning", "orphan", rel, "không entity hay workflow nào nhắc tới")

    # ------------------------------------------------------------ references
    def check_references(self):
        mdir = self.p.references / "manifests"
        if not mdir.exists():
            return
        v = validator_for("reference.schema.json", self.reg, self.schemas)
        for f in sorted(mdir.glob("*.jsonl")):
            rel = f.relative_to(self.p.home)
            for ln, r in iter_jsonl(f):
                where = f"{rel}:{ln}"
                for err in v.iter_errors(r):
                    self.add("error", "ref.schema", where, err.message[:200])
                rid = r.get("id")
                if rid in self.ref_ids:
                    self.add("error", "ref.duplicate", where, f"{rid} trùng")
                self.ref_ids.add(rid)
                src = r.get("source") or {}
                lic = self.tax.licenses.get(src.get("license"))
                if lic is None:
                    self.add("error", "license.unknown", where, f"license '{src.get('license')}' không có trong taxonomy/licenses.yaml")
                else:
                    if lic.get("blocks_build"):
                        self.add("error", "license.blocked", where, f"license {src.get('license')} chặn build")
                    if bool(src.get("redistributable")) and not lic["redistributable"]:
                        self.add("error", "license.mismatch", where, f"{src.get('license')} không cho phân phối nhưng redistributable=true")
                    if not src.get("redistributable") and r.get("media"):
                        self.add("error", "license.media", where, "media không được phân phối mà vẫn nằm trong manifest public")
                for fld in ("styles", "components", "patterns", "layouts", "motion"):
                    for t in r.get(fld) or []:
                        if t not in self.entities:
                            self.add("error", "ref.link", where, f"{fld} → {t} không tồn tại")
        av = validator_for("annotation.schema.json", self.reg, self.schemas)
        adir = self.p.references / "annotations"
        for f in sorted(adir.glob("*.json")) if adir.exists() else []:
            rel = f.relative_to(self.p.home)
            a = json.loads(f.read_text(encoding="utf-8"))
            for err in av.iter_errors(a):
                self.add("error", "ann.schema", rel, err.message[:200])
            if a.get("ref") not in self.ref_ids:
                self.add("error", "ann.ref", rel, f"{a.get('ref')} không có trong manifests")
            if f.stem != a.get("ref"):
                self.add("error", "ann.filename", rel, "tên file phải trùng ref")
            for it in a.get("items") or []:
                if it.get("entity") not in self.entities:
                    self.add("error", "ann.entity", rel, f"{it.get('entity')} không tồn tại")
        cdir = self.p.references / "collections"
        for f in sorted(cdir.glob("*.yaml")) if cdir.exists() else []:
            c = load_yaml(f)
            for it in c.get("items") or []:
                if it.get("ref") not in self.ref_ids:
                    self.add("error", "collection.ref", f.relative_to(self.p.home), f"{it.get('ref')} không tồn tại")

    # ------------------------------------------------------------ tokens
    def check_tokens(self) -> set[str]:
        from ..build.tokens_export import THEMES, TokenError, flatten, list_presets, load_tree, resolve_all
        from .contrast import check_tokens
        v = validator_for("token.schema.json", self.reg, self.schemas)
        for f in sorted(self.p.tokens.rglob("*.tokens.json")):
            if "exports" in f.parts:
                continue
            data = json.loads(f.read_text(encoding="utf-8"))
            for err in v.iter_errors(data):
                self.add("error", "token.schema", f.relative_to(self.p.home), f"{'/'.join(map(str, err.path))}: {err.message[:160]}")
        paths: set[str] = set()
        for preset in [None, *list_presets(self.p)]:
            for th in THEMES:
                try:
                    flat = resolve_all(flatten(load_tree(self.p, th, preset)))
                    paths |= set(flat)
                except TokenError as exc:
                    self.add("error", "token.ref", f"tokens/{th}{'+' + preset if preset else ''}", str(exc))
            try:
                _, issues = check_tokens(self.p, preset)
                self.issues += issues
            except TokenError as exc:
                self.add("error", "token.ref", "tokens", str(exc))
        return paths

    def run(self) -> list[Issue]:
        self.load()
        self.check_references()
        token_paths = self.check_tokens()
        for eid, (d, body, rel) in self.entities.items():
            self.check_entity(eid, d, body, rel)
        self.check_links(token_paths)
        self.check_orphans()
        return self.issues


def validate(p: Paths, strict: bool = False) -> list[Issue]:
    return DataValidator(p, strict).run()
