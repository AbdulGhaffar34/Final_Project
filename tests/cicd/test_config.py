from pathlib import Path

import yaml

from smartedu_cicd import affected_components, load_catalog

ROOT = Path(__file__).resolve().parents[2]


def test_catalog():
    catalog = load_catalog(ROOT / "config/cicd/components.yaml")
    services = {item.name for item in catalog.components if item.kind == "python-service"}
    expected = {path.name for path in (ROOT / "services").glob("*-service") if (path / "pyproject.toml").exists()}
    assert services == expected
    assert {item.name for item in catalog.components} == services | {"frontend", "api-gateway"}
    for name in ("finance-service", "payroll-service"):
        affected = affected_components(catalog, [f"services/{name}/app/main.py"])
        assert [item.name for item in affected] == [name]
        component = affected[0]
        assert component.build_context == "."
        assert (ROOT / component.dockerfile).is_file()
        assert component.migration_command == "python -m alembic -c alembic.ini upgrade head"


def test_release_policy():
 p=yaml.safe_load((ROOT/'config/cicd/release-policy.yaml').read_text()); assert p['image_policy']['allow_latest_tag'] is False; assert p['image_policy']['require_digest'] is True; assert p['image_policy']['sign_images'] is True
