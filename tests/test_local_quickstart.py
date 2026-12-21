import subprocess
import sys
from types import SimpleNamespace

import pytest
import yaml

import run
from scripts import configure_local, local_stack


def test_configuration_preserves_credentials_without_rewriting_compose(monkeypatch, tmp_path):
    runtime = tmp_path / ".integration" / "runtime"
    infra = tmp_path / "infra" / "redis"
    infra.mkdir(parents=True)
    for name in ("cache", "durable"):
        (infra / f"{name}.conf").write_text("port 6379\n", encoding="utf-8")
    compose = tmp_path / "docker-compose.local.yml"
    compose.write_text("name: smartedu-local\n", encoding="utf-8")
    monkeypatch.setattr(configure_local, "ROOT", tmp_path)
    monkeypatch.setattr(configure_local, "RUNTIME", runtime)

    configure_local.main()
    secrets = (runtime / "secrets.json").read_bytes()
    (runtime / "payroll-service.env").unlink()
    configure_local.main()

    assert (runtime / "secrets.json").read_bytes() == secrets
    assert (runtime / "payroll-service.env").is_file()
    assert compose.read_text(encoding="utf-8") == "name: smartedu-local\n"
    for filename in ("docker-compose.local.yml", "docker-compose.infrastructure.yml"):
        source = yaml.safe_load((run.ROOT / filename).read_text(encoding="utf-8"))
        postgres = source["services"]["infra-postgres"]
        for service in local_stack.NAMES:
            assert f"{service.upper()}_DB_PASSWORD" in postgres["environment"]
        assert "-h 127.0.0.1" in postgres["healthcheck"]["test"][1]


def test_compose_uses_generated_environment_and_waits_for_infrastructure(monkeypatch, tmp_path):
    runtime = tmp_path / ".integration" / "runtime"
    runtime.mkdir(parents=True)
    (runtime / "secrets.json").write_text("{}", encoding="utf-8")
    (runtime / "infrastructure.env").write_text("POSTGRES_HOST_PORT=15432\n", encoding="utf-8")
    monkeypatch.setattr(local_stack, "ROOT", tmp_path)
    monkeypatch.setattr(local_stack, "RUNTIME", runtime)
    monkeypatch.setattr(local_stack.shutil, "which", lambda _: "docker")
    monkeypatch.setenv("POSTGRES_HOST_PORT", "12345")
    monkeypatch.setattr(sys, "argv", ["local_stack.py", "infrastructure"])
    calls = []

    def execute(command, *, cwd, env, check):
        calls.append(command)
        assert "POSTGRES_HOST_PORT" not in env
        assert cwd == tmp_path and check

    monkeypatch.setattr(local_stack.subprocess, "run", execute)
    local_stack.main()

    prefix = [
        "docker", "compose", "--project-name", "smartedu-local", "--env-file",
        ".integration/runtime/infrastructure.env", "-f", "docker-compose.local.yml",
    ]
    assert calls == [
        prefix + ["up", "-d", "--build", "--wait", "--wait-timeout", "180", *local_stack.INFRASTRUCTURE],
        prefix + ["exec", "-T", "infra-postgres", "sh", "/docker-entrypoint-initdb.d/01-create-service-databases.sh"],
        prefix + ["run", "--build", "--rm", "minio-bootstrap"],
    ]


@pytest.mark.parametrize("migration_ok", [True, False])
def test_runner_applies_migrations_before_starting_apis(monkeypatch, tmp_path, migration_ok):
    monkeypatch.setattr(run, "RUNTIME", tmp_path)
    monkeypatch.setattr(run.shutil, "which", lambda _: "docker")
    monkeypatch.setattr(run.subprocess, "run", lambda *args, **kwargs: None)
    monkeypatch.setattr(run, "prepare_python", lambda: "python")
    monkeypatch.setattr(run, "ensure_configuration", lambda _: phases.append("configure"))
    monkeypatch.setattr(run, "is_port_open", lambda _: False)
    monkeypatch.setattr(run, "build_service_env", lambda _: {})
    monkeypatch.setattr(run, "wait_for_http", lambda *args: None)
    monkeypatch.setattr(run, "wait_for_services", lambda _: phases.append("ready"))
    monkeypatch.setattr(run, "kill_process_tree", lambda _: phases.append("stop"))
    phases = []

    def stack_action(_, action):
        phases.append(action)
        if action == "migrate" and not migration_ok:
            raise subprocess.CalledProcessError(1, action)

    def start_process(name, *_):
        phases.append(name)
        return SimpleNamespace()

    def interrupt(_):
        raise KeyboardInterrupt

    monkeypatch.setattr(run, "local_stack", stack_action)
    monkeypatch.setattr(run, "start_process", start_process)
    monkeypatch.setattr(run.time, "sleep", interrupt)
    if migration_ok:
        with pytest.raises(KeyboardInterrupt):
            run.run_platform(services_only=True, with_docker=True)
        assert phases[:5] == ["configure", "infrastructure", "migrate", "bootstrap-admin", "identity-api"]
        assert phases.index("ready") > phases.index("payroll-api")
    else:
        with pytest.raises(subprocess.CalledProcessError, match="migrate"):
            run.run_platform(services_only=True, with_docker=True)
        assert phases == ["configure", "infrastructure", "migrate"]


def test_missing_postgres_fails_before_install_or_startup(monkeypatch):
    monkeypatch.setattr(run, "is_port_open", lambda _: False)
    monkeypatch.setattr(run, "prepare_python", lambda: pytest.fail("Attempted dependency installation"))
    with pytest.raises(RuntimeError, match="python run.py --with-docker"):
        run.run_platform()


def test_frontend_installs_and_builds_the_directory_that_preview_serves(monkeypatch, tmp_path):
    frontend = tmp_path / "frontend"
    frontend.mkdir()
    (frontend / "package-lock.json").write_text("{}", encoding="utf-8")
    monkeypatch.setattr(run, "FRONTEND", frontend)
    monkeypatch.setattr(run.shutil, "which", lambda _: "npm")
    commands = []

    def execute(command, **kwargs):
        commands.append(command[1:])
        assert kwargs["cwd"] == frontend and kwargs["check"]
        if command[1] == "ci":
            (frontend / "node_modules").mkdir()

    monkeypatch.setattr(run.subprocess, "run", execute)
    preview, env = run.prepare_frontend()
    run.prepare_frontend()

    assert commands == [["ci"], ["run", "build", "--", "--outDir", "dist"]] + [
        ["run", "build", "--", "--outDir", "dist"]
    ]
    assert preview[1:3] == ["run", "preview"]
    assert preview[-2:] == ["--outDir", "dist"]
    assert env["VITE_API_BASE_URL"] == f"http://localhost:{run.GATEWAY_PORT}"
