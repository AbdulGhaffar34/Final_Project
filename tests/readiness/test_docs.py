from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_production_guide_covers_readiness():
    guide = (ROOT / "docs" / "PRODUCTION_OPERATIONS.md").read_text(encoding="utf-8")
    assert "## Production readiness" in guide
    assert "PRODUCTION_BACKUP_SCRIPT" in guide
