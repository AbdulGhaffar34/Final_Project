from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

import yaml

from smartedu_cicd import Component, ComponentCatalog, validate_release_tag


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True)


def migration_services(revision: str, path: str, *, allow_missing: bool = False) -> list[Component]:
    spec = f"{revision}:{path}"
    if allow_missing:
        found = subprocess.run(["git", "cat-file", "-e", spec], capture_output=True, check=False)
        if found.returncode != 0:
            return []
    catalog = ComponentCatalog.model_validate(yaml.safe_load(git("show", spec)))
    return [item for item in catalog.components if item.kind == "python-service" and item.migration_command]


def migration_changed(filename: str, service_path: str) -> bool:
    prefix = service_path.rstrip("/") + "/"
    if not filename.startswith(prefix):
        return False
    relative = filename.removeprefix(prefix)
    return relative == "alembic.ini" or relative.startswith(("migrations/", "alembic/"))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tag", required=True, type=validate_release_tag)
    parser.add_argument("--catalog", default="config/cicd/components.yaml", type=Path)
    args = parser.parse_args()
    catalog_path = args.catalog.as_posix()
    current = f"refs/tags/{args.tag}"
    git("rev-parse", "--verify", f"{current}^{{commit}}")
    previous = subprocess.run(
        ["git", "describe", "--tags", "--match", "v[0-9]*.[0-9]*.[0-9]*", "--abbrev=0", f"{current}^"],
        capture_output=True, text=True, check=False,
    ).stdout.strip()
    previous_names = (
        {item.name for item in migration_services(previous, catalog_path, allow_missing=True)}
        if previous else set()
    )
    changed = git("diff", "--name-only", previous, current).splitlines() if previous else []
    selected = []
    for service in migration_services(current, catalog_path):
        if service.name not in previous_names or any(
            migration_changed(filename, service.path) for filename in changed
        ):
            selected.append(service.name)
    print(",".join(sorted(selected)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
