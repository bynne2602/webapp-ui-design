def test_reference_licenses(refs):
    for r in refs:
        src = r.get("source") or {}
        if r.get("media"):
            assert src.get("redistributable") is True, r["id"]
        assert src.get("license"), r["id"]


def test_reference_entities_exist(refs, catalog):
    ids = {e.id for e in catalog}
    for r in refs:
        for fld in ("components", "patterns", "layouts", "styles", "motion"):
            for eid in r.get(fld) or []:
                assert eid in ids, (r["id"], eid)
