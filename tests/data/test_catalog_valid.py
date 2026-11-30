from ui_intel.validate.data import DataValidator


def test_validate_no_errors(paths):
    v = DataValidator(paths)
    issues = v.run()
    errors = [i for i in issues if i.level == "error"]
    assert errors == [], "\n".join(f"{i.code} {i.where}: {i.message}" for i in errors[:20])


def test_min_entity_counts(catalog):
    from collections import Counter
    c = Counter(e.kind for e in catalog)
    assert sum(c.values()) >= 110
    for kind, n in {"component": 30, "anti-pattern": 20, "pattern": 10, "platform": 8, "style": 8}.items():
        assert c[kind] >= n, (kind, c[kind])


def test_ids_unique_and_prefixed(catalog, taxonomy):
    ids = [e.id for e in catalog]
    assert len(ids) == len(set(ids))
    for e in catalog:
        assert e.id.startswith(taxonomy.kinds[e.kind]["prefix"])


def test_every_component_has_states_and_a11y(catalog):
    for e in catalog:
        if e.kind == "component":
            assert len(e.data["states"]) >= 2
            assert "Accessibility" in e.body
