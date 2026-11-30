"""uid analyze repo: đoán platform, framework, styling và token đang dùng từ repo người dùng."""
from __future__ import annotations

import json
import re
from pathlib import Path

SKIP = {"node_modules", ".git", "dist", "build", ".next", "Pods", ".gradle", "venv", ".venv", "target", "DerivedData"}


def _walk(root: Path, limit=4000):
    n = 0
    stack = [root]
    while stack and n < limit:
        d = stack.pop()
        try:
            entries = list(d.iterdir())
        except OSError:
            continue
        for e in entries:
            if e.is_dir():
                if e.name not in SKIP:
                    stack.append(e)
            else:
                n += 1
                yield e


def detect(root: str | Path) -> dict:
    root = Path(root)
    files = list(_walk(root))
    names = {f.name for f in files}
    exts: dict[str, int] = {}
    for f in files:
        exts[f.suffix] = exts.get(f.suffix, 0) + 1
    fw: list[str] = []
    platforms: set[str] = set()
    surfaces: set[str] = set()
    styling: list[str] = []
    deps: dict = {}
    pkg = root / "package.json"
    if pkg.exists():
        try:
            j = json.loads(pkg.read_text(encoding="utf-8"))
            deps = {**j.get("dependencies", {}), **j.get("devDependencies", {})}
        except ValueError:
            pass
    def has(d): return d in deps
    if has("next"): fw.append("nextjs"); platforms.add("web"); surfaces.add("web-app")
    elif has("react") and not has("react-native"): fw.append("react"); platforms.add("web")
    if has("vue") or has("nuxt"): fw.append("vue"); platforms.add("web")
    if has("svelte") or has("@sveltejs/kit"): fw.append("svelte"); platforms.add("web")
    if has("react-native") or has("expo"): fw.append("react-native"); platforms |= {"ios", "android"}; surfaces.add("native-app")
    if has("electron"): fw.append("electron"); platforms |= {"windows", "macos", "linux"}; surfaces.add("desktop-app")
    if has("@tauri-apps/api") or (root / "src-tauri").exists(): fw.append("tauri"); platforms |= {"windows", "macos", "linux"}; surfaces.add("desktop-app")
    if has("tailwindcss") or any(n.startswith("tailwind.config") for n in names): styling.append("tailwind")
    for lib in ("@mui/material", "@chakra-ui/react", "@radix-ui/react-dialog", "antd", "@mantine/core", "styled-components", "@emotion/react", "framer-motion", "motion", "gsap", "shadcn"):
        if has(lib): styling.append(lib)
    if (root / "components.json").exists(): styling.append("shadcn/ui")
    if "pubspec.yaml" in names: fw.append("flutter"); platforms |= {"ios", "android"}; surfaces.add("native-app")
    if exts.get(".swift"):
        swift = " ".join(f.read_text(errors="ignore")[:4000] for f in files if f.suffix == ".swift")[:200000]
        if "import SwiftUI" in swift: fw.append("swiftui")
        if "import UIKit" in swift: fw.append("uikit")
        platforms.add("macos" if "AppKit" in swift and "UIKit" not in swift else "ios"); surfaces.add("native-app")
    gradle = [f for f in files if f.name in ("build.gradle", "build.gradle.kts")]
    if gradle:
        g = " ".join(f.read_text(errors="ignore") for f in gradle)
        if "compose" in g.lower(): fw.append("compose")
        platforms.add("android"); surfaces.add("native-app")
    if not fw and (exts.get(".html") or exts.get(".css")):
        fw.append("html-css"); platforms.add("web"); surfaces.add("website")
    if any(n in names for n in ("manifest.webmanifest", "sw.js", "service-worker.js")) or has("next-pwa") or has("vite-plugin-pwa"):
        surfaces.add("pwa")
    if "web" in platforms and not surfaces:
        surfaces.add("web-app")
    # token đang dùng
    tokens = {"css_vars": 0, "files": []}
    for f in files:
        if f.suffix in (".css", ".scss") and f.stat().st_size < 400_000:
            t = f.read_text(errors="ignore")
            n = len(re.findall(r"--[a-z0-9-]+\s*:", t))
            if n > 10:
                tokens["css_vars"] += n
                tokens["files"].append(str(f.relative_to(root)))
        if f.name.endswith(".tokens.json") or f.name in ("tokens.json", "theme.ts", "theme.js"):
            tokens["files"].append(str(f.relative_to(root)))
    form_factors = set()
    if "ios" in platforms or "android" in platforms: form_factors.add("phone")
    if "web" in platforms: form_factors |= {"phone", "desktop"}
    if surfaces & {"desktop-app"}: form_factors.add("desktop")
    return {
        "frameworks": list(dict.fromkeys(fw)),
        "platforms": sorted(platforms),
        "surfaces": sorted(surfaces),
        "form_factors": sorted(form_factors),
        "styling": styling,
        "tokens": tokens,
        "files_scanned": len(files),
        "assumptions": ["form_factors suy từ platform; xác nhận với người dùng nếu có tablet/foldable"],
    }
