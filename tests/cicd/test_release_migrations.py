import subprocess
import sys
from pathlib import Path

import yaml

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "detect-migration-components.py"


def test_release_selects_new_services_and_changed_migrations(tmp_path):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=tmp_path, text=True).strip()

    def write_catalog(*names):
        catalog.write_text(yaml.safe_dump({"components": [
            {
                "name": name,
                "kind": "python-service",
                "path": f"services/{name}",
                "dockerfile": f"services/{name}/Dockerfile",
                "image_suffix": name,
                "migration_command": "python -m alembic upgrade head",
            }
            for name in names
        ]}), encoding="utf-8")

    def tag(version):
        git("add", ".")
        git("commit", "-qm", version)
        git("tag", version)

    def selected(version):
        return subprocess.check_output(
            [sys.executable, str(SCRIPT), "--tag", version], cwd=tmp_path, text=True,
        ).strip()

    git("init", "-q")
    git("config", "user.email", "test@example.test")
    git("config", "user.name", "Release test")
    git("config", "commit.gpgsign", "false")
    catalog = tmp_path / "config" / "cicd" / "components.yaml"
    catalog.parent.mkdir(parents=True)
    for name in ("identity-service", "finance-service", "payroll-service"):
        path = tmp_path / "services" / name / "migrations"
        path.mkdir(parents=True)
        (path / "env.py").write_text("# initial migration environment\n", encoding="utf-8")

    write_catalog("identity-service")
    tag("v1.0.0")

    write_catalog("identity-service", "finance-service", "payroll-service")
    tag("v1.1.0")

    path = tmp_path / "services" / "finance-service" / "migrations" / "env.py"
    path.write_text("# changed migration environment\n", encoding="utf-8")
    tag("v1.1.1")
    (tmp_path / "README.md").write_text("Documentation\n", encoding="utf-8")
    tag("v1.1.2")

    assert selected("v1.0.0") == "identity-service"
    assert selected("v1.1.0") == "finance-service,payroll-service"
    assert selected("v1.1.1") == "finance-service"
    assert selected("v1.1.2") == ""
