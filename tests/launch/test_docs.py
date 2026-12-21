from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_production_guide_covers_launch():
    guide = (ROOT / "docs" / "PRODUCTION_OPERATIONS.md").read_text(encoding="utf-8")
    assert "## Rollout and validation" in guide
    assert "deploy-production-k8s.ps1" in guide
    assert "rollback-production-app.ps1" in guide



def test_production_scripts_have_explicit_confirmation_tokens():
    deploy = (ROOT / "scripts" / "deploy-production-k8s.ps1").read_text(
        encoding="utf-8"
    )
    rollback = (ROOT / "scripts" / "rollback-production-app.ps1").read_text(
        encoding="utf-8"
    )
    assert "PRODUCTION_DEPLOY" in deploy
    assert "PRODUCTION_ROLLBACK" in rollback
    assert "SCHEMA_COMPATIBLE" in rollback
