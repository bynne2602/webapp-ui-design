import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "engine"))
os.environ.setdefault("UID_HOME", str(ROOT))


@pytest.fixture(scope="session")
def paths():
    from ui_intel.config import paths as get_paths
    return get_paths(ROOT)


@pytest.fixture(scope="session")
def taxonomy(paths):
    from ui_intel.core.taxonomy import Taxonomy
    return Taxonomy.load(paths.taxonomy)


@pytest.fixture(scope="session")
def catalog(paths):
    from ui_intel.build.compile import load_catalog
    return load_catalog(paths)


@pytest.fixture(scope="session")
def refs(paths):
    from ui_intel.build.compile import load_references
    return load_references(paths)


@pytest.fixture(scope="session")
def built(paths):
    """Build dist/ một lần cho integration test."""
    from ui_intel import cli
    assert cli.main(["build"]) == 0
    return paths
