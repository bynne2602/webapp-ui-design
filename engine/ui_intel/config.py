"""Tìm UID_HOME (gốc repo dữ liệu) và các đường dẫn chuẩn."""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

MARKER = Path("taxonomy") / "kinds.yaml"


def find_home(start: str | os.PathLike | None = None) -> Path:
    env = os.environ.get("UID_HOME")
    if env:
        p = Path(env).expanduser().resolve()
        if (p / MARKER).exists():
            return p
        raise FileNotFoundError(f"UID_HOME={env} không chứa {MARKER}")
    here = Path(start or os.getcwd()).resolve()
    for p in [here, *here.parents]:
        if (p / MARKER).exists():
            return p
    # cài qua pip: thử thư mục cạnh package (bản editable)
    pkg_root = Path(__file__).resolve().parents[2]
    if (pkg_root / MARKER).exists():
        return pkg_root
    # dữ liệu do `npx github:bynne2602/webapp-ui-design init --global` chép ra
    stable = Path.home() / ".webapp-ui-design"
    if (stable / MARKER).exists():
        return stable
    # bản cài từ PyPI: dữ liệu đóng gói kèm trong ui_intel/_home
    bundled = Path(__file__).resolve().parent / "_home"
    if (bundled / MARKER).exists():
        return bundled
    raise FileNotFoundError(
        "Không tìm thấy dữ liệu webapp-ui-design. Chạy `npx github:bynne2602/webapp-ui-design init --global` "
        "hoặc đặt biến môi trường UID_HOME trỏ tới repo đã clone."
    )


@dataclass(frozen=True)
class Paths:
    home: Path

    @property
    def taxonomy(self) -> Path: return self.home / "taxonomy"
    @property
    def schemas(self) -> Path: return self.home / "schemas"
    @property
    def catalog(self) -> Path: return self.home / "catalog"
    @property
    def tokens(self) -> Path: return self.home / "tokens"
    @property
    def references(self) -> Path: return self.home / "references"
    @property
    def skill(self) -> Path: return self.home / "skill"
    @property
    def adapters(self) -> Path: return self.home / "adapters"
    @property
    def templates(self) -> Path: return self.home / "templates"
    @property
    def evals(self) -> Path: return self.home / "evals"
    @property
    def dist(self) -> Path:
        env = os.environ.get("UID_DIST")
        if env:
            return Path(env)
        # dữ liệu nằm trong site-packages (chỉ đọc) → ghi bản build vào cache người dùng
        if self.home.name == "_home" or not os.access(self.home, os.W_OK):
            return Path.home() / ".cache" / "webapp-ui-design" / "dist"
        return self.home / "dist"
    @property
    def catalog_json(self) -> Path: return self.dist / "catalog.json"
    @property
    def search_db(self) -> Path: return self.dist / "search.db"
    @property
    def graph_json(self) -> Path: return self.dist / "graph.json"
    @property
    def embeddings(self) -> Path: return self.dist / "embeddings"
    @property
    def media(self) -> Path:
        return Path(os.environ.get("UID_MEDIA", self.references / "media"))


def paths(start=None) -> Paths:
    return Paths(find_home(start))
