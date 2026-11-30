import pytest

PIL = pytest.importorskip("PIL")
from PIL import Image  # noqa: E402

from ui_intel.retrieval.visual import dhash, hamming  # noqa: E402


def test_dhash_stable_and_distinct(tmp_path):
    a = Image.new("RGB", (64, 64), "white")
    for x in range(32):
        for y in range(64):
            a.putpixel((x, y), (0, 0, 0))
    b = a.transpose(Image.FLIP_LEFT_RIGHT)
    pa, pb = tmp_path / "a.png", tmp_path / "b.png"
    a.save(pa); b.save(pb)
    assert hamming(dhash(pa), dhash(pa)) == 0
    assert hamming(dhash(pa), dhash(pb)) > 0
