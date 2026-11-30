"""Luật tĩnh từ anti-patterns, chạy trên HTML (+ CSS inline/<style>). Mỗi luật map tới một anti.* ID.

Đây là heuristic: bắt lỗi phổ biến nhanh, không thay được audit bằng mắt người.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from html.parser import HTMLParser


@dataclass
class Finding:
    rule: str
    entity: str
    severity: str
    message: str
    where: str = ""


@dataclass
class Node:
    tag: str
    attrs: dict
    parent: "Node | None" = None
    children: list = field(default_factory=list)
    text: str = ""

    def ancestors(self):
        n = self.parent
        while n is not None:
            yield n
            n = n.parent

    def all_text(self) -> str:
        return (self.text + " " + " ".join(c.all_text() for c in self.children)).strip()


VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {})
        self.cur = self.root
        self.nodes: list[Node] = []
        self.styles: list[str] = []
        self.scripts: list[str] = []
        self._in = None

    def handle_starttag(self, tag, attrs):
        n = Node(tag, {k: (v if v is not None else "") for k, v in attrs}, self.cur)
        self.cur.children.append(n)
        self.nodes.append(n)
        if tag in ("style", "script"):
            self._in = tag
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        n = Node(tag, {k: (v if v is not None else "") for k, v in attrs}, self.cur)
        self.cur.children.append(n)
        self.nodes.append(n)

    def handle_endtag(self, tag):
        self._in = None if tag in ("style", "script") else self._in
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        if self._in == "style":
            self.styles.append(data)
        elif self._in == "script":
            self.scripts.append(data)
        else:
            self.cur.text += data


def parse(html: str) -> Tree:
    t = Tree()
    t.feed(html)
    return t


def _desc(n: Node) -> str:
    bits = [n.tag]
    if n.attrs.get("id"):
        bits.append("#" + n.attrs["id"])
    if n.attrs.get("class"):
        bits.append("." + ".".join(n.attrs["class"].split()[:2]))
    return "".join(bits)


def rule_placeholder_as_label(t: Tree):
    labels_for = {n.attrs.get("for") for n in t.nodes if n.tag == "label"}
    for n in t.nodes:
        if n.tag in ("input", "textarea") and n.attrs.get("type", "text") not in ("hidden", "submit", "button", "checkbox", "radio", "range", "color"):
            labelled = (n.attrs.get("id") in labels_for or n.attrs.get("aria-label") or n.attrs.get("aria-labelledby")
                        or any(a.tag == "label" for a in n.ancestors()) or n.attrs.get("title"))
            if not labelled:
                msg = "ô nhập chỉ có placeholder, không có label" if n.attrs.get("placeholder") else "ô nhập không có label"
                yield Finding("placeholder-as-label", "anti.placeholder-as-label", "major", msg, _desc(n))


PRIMARY_RE = re.compile(r"(^|[\s_-])(btn-primary|button-primary|primary|cta-primary|u-btn--primary|btn--primary)($|[\s_])")


def rule_multiple_primary(t: Tree):
    groups: dict[int, list[Node]] = {}
    for n in t.nodes:
        if n.tag in ("a", "button") and (PRIMARY_RE.search(n.attrs.get("class", "")) or n.attrs.get("data-variant") == "primary"):
            scope = next((a for a in n.ancestors() if a.tag in ("section", "header", "form", "dialog", "main", "aside")), t.root)
            groups.setdefault(id(scope), []).append(n)
    for nodes in groups.values():
        if len(nodes) > 1:
            yield Finding("multiple-primary-cta", "anti.multiple-primary-cta", "major",
                          f"{len(nodes)} nút primary trong cùng một vùng", ", ".join(_desc(x) for x in nodes[:3]))


def rule_missing_alt(t: Tree):
    for n in t.nodes:
        if n.tag == "img" and "alt" not in n.attrs and n.attrs.get("role") != "presentation" and n.attrs.get("aria-hidden") != "true":
            yield Finding("missing-alt", "anti.missing-alt-text", "major", "ảnh thiếu thuộc tính alt", _desc(n) + " " + n.attrs.get("src", "")[:40])


def rule_div_button(t: Tree):
    for n in t.nodes:
        if n.tag in ("div", "span") and ("onclick" in n.attrs or "@click" in n.attrs or "v-on:click" in n.attrs):
            if n.attrs.get("role") not in ("button", "link") or "tabindex" not in n.attrs:
                yield Finding("div-button", "anti.div-as-button", "critical", "phần tử click được nhưng không phải button (thiếu role/tabindex)", _desc(n))


def rule_icon_button_name(t: Tree):
    for n in t.nodes:
        if n.tag == "button" and not n.all_text().strip() and not n.attrs.get("aria-label") and not n.attrs.get("aria-labelledby") and not n.attrs.get("title"):
            yield Finding("icon-button-name", "anti.unlabeled-icon-button", "critical", "nút chỉ có icon, không có tên truy cập", _desc(n))


def rule_disabled_zoom(t: Tree):
    for n in t.nodes:
        if n.tag == "meta" and n.attrs.get("name") == "viewport":
            c = n.attrs.get("content", "").replace(" ", "").lower()
            if "user-scalable=no" in c or "user-scalable=0" in c or re.search(r"maximum-scale=1(\.0)?(,|$)", c):
                yield Finding("disabled-zoom", "anti.disabled-zoom", "critical", "viewport chặn phóng to", c)


def rule_autoplay_sound(t: Tree):
    for n in t.nodes:
        if n.tag in ("video", "audio") and "autoplay" in n.attrs and "muted" not in n.attrs:
            yield Finding("autoplay-sound", "anti.autoplay-with-sound", "major", "media tự phát có tiếng", _desc(n))


def rule_outline_none(t: Tree):
    css = "\n".join(t.styles)
    if re.search(r"outline\s*:\s*(none|0)\b", css) and ":focus-visible" not in css:
        yield Finding("outline-none", "anti.removed-focus-outline", "critical", "xóa outline nhưng không có :focus-visible thay thế", "<style>")


def rule_scroll_jacking(t: Tree):
    js = "\n".join(t.scripts)
    if re.search(r"addEventListener\(\s*['\"](wheel|mousewheel)['\"]", js) and "preventDefault" in js:
        yield Finding("scroll-jacking", "anti.scroll-jacking", "major", "chặn sự kiện wheel để tự điều khiển cuộn", "<script>")


CONFIRMSHAME = re.compile(r"(no,? thanks,? i (don'?t|do not|prefer|like|hate)|no,? i (don'?t|do not) (want|like|care)|i prefer (paying|to pay) full price|"
                          r"không,? (cảm ơn,? )?tôi (không|thích|chịu|chấp nhận|muốn bỏ lỡ)|tôi thích trả giá đầy đủ|tôi không quan tâm (đến )?(sức khỏe|tiết kiệm|bảo mật))", re.I)


def rule_confirmshaming(t: Tree):
    for n in t.nodes:
        if n.tag in ("a", "button") and CONFIRMSHAME.search(n.all_text()):
            yield Finding("confirmshaming", "anti.confirmshaming", "major", f"nút từ chối gây áy náy: “{n.all_text()[:60]}”", _desc(n))


def rule_new_tab_unwarned(t: Tree):
    for n in t.nodes:
        if n.tag == "a" and n.attrs.get("target") == "_blank" and "noopener" not in n.attrs.get("rel", "") and "noreferrer" not in n.attrs.get("rel", ""):
            yield Finding("blank-noopener", "anti.unannounced-new-tab", "minor", "target=_blank thiếu rel=noopener", _desc(n))


def rule_lang(t: Tree):
    html = next((n for n in t.nodes if n.tag == "html"), None)
    if html is not None and not html.attrs.get("lang"):
        yield Finding("missing-lang", "anti.missing-alt-text", "minor", "<html> thiếu lang (screen reader đọc sai giọng)", "html")


RULES = [rule_placeholder_as_label, rule_multiple_primary, rule_missing_alt, rule_div_button, rule_icon_button_name,
         rule_disabled_zoom, rule_autoplay_sound, rule_outline_none, rule_scroll_jacking, rule_confirmshaming,
         rule_new_tab_unwarned, rule_lang]
RULE_IDS = {r.__name__[5:].replace("_", "-"): r for r in RULES}


def check_html(html: str) -> list[Finding]:
    t = parse(html)
    out: list[Finding] = []
    for r in RULES:
        for f in r(t):
            out.append(f)
    # Bỏ qua có chủ đích: <body data-uid-ignore="multiple-primary-cta"> hoặc trên phần tử cha (trang showcase/gallery).
    ignored = set()
    for n in t.nodes:
        if "data-uid-ignore" in n.attrs:
            ignored.update(n.attrs["data-uid-ignore"].split())
    return [f for f in out if f.rule not in ignored]
