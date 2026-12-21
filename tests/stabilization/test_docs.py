from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_production_guide_covers_stabilization():
    guide = (ROOT / "docs" / "PRODUCTION_OPERATIONS.md").read_text(encoding="utf-8")
    assert "## Rollback and stabilization" in guide
    assert "stabilization checklist" in guide
    assert "alert runbooks" in guide
