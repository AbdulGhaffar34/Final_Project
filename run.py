#!/usr/bin/env python3
"""Start SmartEdu's local APIs, gateway, and frontend.

Use --with-docker to provision the local infrastructure on a fresh checkout.
Run without that flag to use the already provisioned local infrastructure.
"""
from __future__ import annotations

import argparse
import hashlib
import http.server
import json
import os
import shutil
import signal
import socket
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from contextlib import contextmanager
from pathlib import Path

# Paths
ROOT = Path(__file__).resolve().parent
RUNTIME = ROOT / ".integration" / "runtime"
FRONTEND = ROOT / "apps" / "frontend"

# Services: (name, port)
SERVICES = [
    ("identity", 8001),
    ("academic", 8002),
    ("attendance", 8003),
    ("scheduling", 8004),
    ("notification", 8005),
    ("facility", 8006),
    ("learning", 8007),
    ("assessment", 8008),
    ("reporting", 8009),
    ("platform", 8010),
    ("finance", 8011),
    ("payroll", 8012),
]

ROUTE_MAP = {
    "identity": 8001,
    "academic": 8002,
    "attendance": 8003,
    "scheduling": 8004,
    "notification": 8005,
    "notifications": 8005,
    "facility": 8006,
    "facilities": 8006,
    "learning": 8007,
    "assessment": 8008,
    "assessments": 8008,
    "reporting": 8009,
    "platform": 8010,
    "finance": 8011,
    "payroll": 8012,
}

FRONTEND_PORT = 5173
LOCAL_FRONTEND_ORIGINS = {"http://localhost:5173", "http://127.0.0.1:5173",
                          "http://localhost:3000", "http://127.0.0.1:3000"}
GATEWAY_PORT = int(os.environ.get("GATEWAY_PORT", os.environ.get("PORT", "18080")))


# ==============================================================================
# Helper Utilities
# ==============================================================================

def get_python_executable() -> str:
    """Return the virtualenv python if available, else current sys.executable."""
    if os.name == "nt":
        venv_py = ROOT / ".venv" / "Scripts" / "python.exe"
    else:
        venv_py = ROOT / ".venv" / "bin" / "python"
    if venv_py.exists():
        return str(venv_py)
    return sys.executable


def is_port_open(port: int, host: str = "127.0.0.1", timeout: float = 0.25) -> bool:
    """Check if a TCP port is currently listening."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            return sock.connect_ex((host, port)) == 0
    except Exception:
        return False


def check_http_health(url: str, timeout: float = 0.5) -> tuple[bool, int | str]:
    """Check HTTP GET endpoint health."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "SmartEdu-Runner"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return (resp.status == 200, resp.status)
    except urllib.error.HTTPError as exc:
        return (False, exc.code)
    except Exception as exc:
        return (False, str(exc))


def parse_env_file(path: Path) -> dict[str, str]:
    """Parse a .env file safely without external dependencies."""
    if not path.exists():
        return {}
    try:
        from dotenv import dotenv_values
        return {k: v for k, v in dotenv_values(path).items() if v is not None}
    except ImportError:
        res = {}
        for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            res[k.strip()] = v.strip().strip("\"'")
        return res


@contextmanager
def platform_lock(mode: str = "runner"):
    """Serialize full-stack launches, including credential generation and migrations."""
    RUNTIME.mkdir(parents=True, exist_ok=True)
    with (RUNTIME / f"{mode}.lock").open("a+b") as lock:
        lock.seek(0)
        try:
            if os.name == "nt":
                import msvcrt

                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl

                fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise RuntimeError("A SmartEdu stack is already starting or running in this checkout.") from exc
        marker = RUNTIME / f"{mode}.stop"
        marker.unlink(missing_ok=True)
        try:
            yield
        finally:
            marker.unlink(missing_ok=True)


def load_secrets() -> dict[str, str]:
    """Load secrets from runtime configuration."""
    secrets_file = RUNTIME / "secrets.json"
    if secrets_file.exists():
        try:
            return json.loads(secrets_file.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def prepare_python() -> str:
    """Create the local virtualenv and install its pinned integration dependencies."""
    venv = ROOT / ".venv"
    venv_python = venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not venv_python.is_file():
        print("[*] Creating the local Python environment.", flush=True)
        subprocess.run([sys.executable, "-m", "venv", str(venv)], cwd=ROOT, check=True)

    inputs = [
        *ROOT.glob("requirements*.txt"),
        *ROOT.glob("services/*/requirements*.txt"),
        *ROOT.glob("libs/python/*/pyproject.toml"),
    ]
    # Editable package metadata stores absolute checkout paths.
    signature = hashlib.sha256(os.fsencode(ROOT.resolve()))
    for path in sorted(inputs):
        signature.update(path.relative_to(ROOT).as_posix().encode())
        signature.update(path.read_bytes())
    fingerprint = signature.hexdigest()
    stamp = venv / ".smartedu-requirements"
    if not stamp.is_file() or stamp.read_text(encoding="utf-8") != fingerprint:
        print("[*] Installing local Python dependencies.", flush=True)
        subprocess.run(
            [str(venv_python), "-m", "pip", "install", "-r", "requirements.integration.txt"],
            cwd=ROOT,
            check=True,
        )
        stamp.write_text(fingerprint, encoding="utf-8")
    return str(venv_python)


def ensure_configuration(python: str):
    """Regenerate missing configuration while keeping existing database and account credentials."""
    infra = parse_env_file(RUNTIME / "infrastructure.env")
    required = [
        "identity-private.pem",
        "redis-cache.conf",
        "redis-durable.conf",
        *(f"{name}-service.env" for name, _ in SERVICES),
        *(f"{name}-internal-private.pem" for name, _ in SERVICES),
    ]
    if (
        not load_secrets().get("CHECKER_PASSWORD")
        or not parse_env_file(RUNTIME / "finance-service.env").get("PAYMENT_WEBHOOK_SECRET")
        or parse_env_file(RUNTIME / "identity-service.env").get("JWT_PRIVATE_KEY_FILE")
        != (RUNTIME / "identity-private.pem").as_posix()
        or any(not infra.get(f"{name.upper()}_DB_PASSWORD") for name, _ in SERVICES)
        or any(not (RUNTIME / filename).is_file() for filename in required)
    ):
        print("[*] Generating missing local configuration.", flush=True)
        subprocess.run([python, "scripts/configure_local.py"], cwd=ROOT, check=True)


def local_stack(python: str, action: str):
    env = {**os.environ, "GATEWAY_PORT": str(GATEWAY_PORT)}
    subprocess.run(
        [python, "scripts/local_stack.py", action], cwd=ROOT, env=env, check=True,
    )


def build_service_env(name: str) -> dict[str, str]:
    """Build environment dictionary for a specific microservice."""
    env_file = RUNTIME / f"{name}-service.env"
    file_vars = parse_env_file(env_file)
    libs_paths = [
        str(ROOT / "libs" / "python" / "smartedu_contracts"),
        str(ROOT / "libs" / "python" / "smartedu_infra"),
        str(ROOT / "libs" / "python" / "smartedu_observability"),
        str(ROOT / "libs" / "python" / "smartedu_perf"),
        str(ROOT / "libs" / "python" / "smartedu_security"),
        str(ROOT / "services" / f"{name}-service"),
    ]
    existing_pythonpath = os.environ.get("PYTHONPATH", "")
    pythonpath = os.pathsep.join(libs_paths + ([existing_pythonpath] if existing_pythonpath else []))
    return {
        **os.environ,
        "PYTHONPATH": pythonpath,
        **file_vars,
    }


def kill_process_tree(proc: subprocess.Popen):
    """Terminate a process and all its children cleanly."""
    if proc.poll() is not None:
        return
    pid = proc.pid
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(pid)], capture_output=True)
        else:
            os.killpg(pid, signal.SIGTERM)
            try:
                proc.wait(timeout=2)
            except subprocess.TimeoutExpired:
                os.killpg(pid, signal.SIGKILL)
    except Exception:
        pass


def stop_running_services():
    """Stop the supervisor and processes recorded by the local PowerShell runner."""
    for mode in ("runner", "frontend", "gateway"):
        try:
            with platform_lock(mode):
                pass
        except RuntimeError:
            (RUNTIME / f"{mode}.stop").touch()
            print(f"[*] Requested shutdown of this checkout's {mode}.")
    result = subprocess.run(
        [get_python_executable(), "scripts/local_stack.py", "stop"], cwd=ROOT,
    )
    if result.returncode:
        print("[!] The local process registry could not be stopped.", file=sys.stderr)


# ==============================================================================
# Native Python API Gateway (Port 18080)
# ==============================================================================

class SmartEduGatewayHandler(http.server.BaseHTTPRequestHandler):
    """Native Python reverse proxy routing to downstream microservices."""

    def log_message(self, format, *args):
        # Suppress verbose standard output; log to file if needed
        pass

    def send_cors_headers(self):
        origin = self.headers.get("Origin")
        self.send_header("Vary", "Origin")
        if origin not in LOCAL_FRONTEND_ORIGINS:
            return
        self.send_header("Access-Control-Allow-Origin", origin)
        self.send_header("Access-Control-Allow-Credentials", "true")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, PATCH, DELETE, OPTIONS")
        self.send_header(
            "Access-Control-Allow-Headers",
            "Authorization, Content-Type, Accept, Idempotency-Key, X-Requested-With, X-Request-ID, X-Correlation-ID, traceparent, tracestate",
        )
        self.send_header(
            "Access-Control-Expose-Headers",
            "X-Request-ID, X-Correlation-ID, X-Service-Name, X-Idempotent-Replay, Set-Cookie",
        )

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_cors_headers()
        self.end_headers()

    def do_GET(self):
        self._proxy("GET")

    def do_POST(self):
        self._proxy("POST")

    def do_PUT(self):
        self._proxy("PUT")

    def do_PATCH(self):
        self._proxy("PATCH")

    def do_DELETE(self):
        self._proxy("DELETE")

    def _proxy(self, method: str):
        path = self.path
        if path in ("/health", "/ready", "/api/health"):
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_cors_headers()
            self.end_headers()
            self.wfile.write(b'{"status":"ok","service":"native-api-gateway"}')
            return

        if path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_cors_headers()
            self.end_headers()
            self.wfile.write(b'{"service":"smart-education-api-gateway","status":"ok"}')
            return

        upstream_url = self._resolve_upstream(path)
        if not upstream_url:
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.send_cors_headers()
            self.end_headers()
            self.wfile.write(b'{"detail":"Route not found on API gateway"}')
            return

        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length) if content_length > 0 else None

        forward_headers = {}
        for key, val in self.headers.items():
            if key.lower() not in ("host", "connection", "content-length"):
                forward_headers[key] = val

        req = urllib.request.Request(upstream_url, data=body, headers=forward_headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=30.0) as resp:
                self.send_response(resp.status)
                for k, v in resp.headers.items():
                    if k.lower() in ("transfer-encoding", "content-encoding", "access-control-allow-origin", "access-control-allow-credentials", "set-cookie"):
                        continue
                    self.send_header(k, v)
                for cookie in resp.headers.get_all("Set-Cookie") or []:
                    self.send_header("Set-Cookie", cookie)
                self.send_cors_headers()
                self.end_headers()
                self.wfile.write(resp.read())
        except urllib.error.HTTPError as exc:
            self.send_response(exc.code)
            for k, v in exc.headers.items():
                if k.lower() in ("transfer-encoding", "content-encoding", "access-control-allow-origin", "access-control-allow-credentials", "set-cookie"):
                    continue
                self.send_header(k, v)
            for cookie in exc.headers.get_all("Set-Cookie") or []:
                self.send_header("Set-Cookie", cookie)
            self.send_cors_headers()
            self.end_headers()
            self.wfile.write(exc.read())
        except Exception as exc:
            self.send_response(502)
            self.send_header("Content-Type", "application/json")
            self.send_cors_headers()
            self.end_headers()
            err_msg = json.dumps({"detail": f"Upstream service connection failed: {exc}"}).encode("utf-8")
            self.wfile.write(err_msg)

    @staticmethod
    def _resolve_upstream(path: str) -> str | None:
        clean_path = path.split("?", 1)[0]
        query_string = path.split("?", 1)[1] if "?" in path else ""
        if clean_path == "/api/v1/auth/access-status":
            clean_path = "/api/v1/identity/auth/access-status"
        parts = clean_path.lstrip("/").split("/")
        if len(parts) >= 3 and parts[0] == "api" and parts[1] == "v1":
            svc = parts[2]
            if svc in ROUTE_MAP:
                port = ROUTE_MAP[svc]
                rest = "/".join(parts[3:])
                if rest in ("health", "ready"):
                    target = f"http://127.0.0.1:{port}/{rest}"
                else:
                    target = f"http://127.0.0.1:{port}/api/v1/{rest}"
                if query_string:
                    target += f"?{query_string}"
                return target
        return None


def start_native_gateway(port: int = GATEWAY_PORT) -> http.server.ThreadingHTTPServer | None:
    """Start the native Python gateway on port 18080 if not already open."""
    if is_port_open(port):
        print(f"    [+] API Gateway is already listening on port {port}.")
        return None

    try:
        server = http.server.ThreadingHTTPServer(("127.0.0.1", port), SmartEduGatewayHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        print(f"[+] Started Native Python API Gateway on http://localhost:{port}")
        return server
    except Exception as exc:
        print(f"[!] Warning: Could not start native API Gateway on port {port}: {exc}")
        return None


# ==============================================================================
# Banners & Reporting
# ==============================================================================

def print_banner():
    """Print the platform banner."""
    print("=" * 80)
    print("  SMART EDUCATION PLATFORM (SmartEdu) — LOCAL RUNNER")
    print("  12 Microservices | React Frontend | API Gateway")
    print("=" * 80)


def print_credentials(secrets: dict[str, str] | None = None):
    """Print platform demo credentials and quick access URLs."""
    if secrets is None:
        secrets = load_secrets()

    admin_pass = secrets.get("DEMO_PASSWORD") or "Run the local setup to generate credentials"
    teacher_pass = secrets.get("TEACHER_PASSWORD") or "Run the local setup to generate credentials"
    student_pass = secrets.get("STUDENT_PASSWORD") or "Run the local setup to generate credentials"
    checker_pass = secrets.get("CHECKER_PASSWORD") or "Run the local setup to generate credentials"

    print("\n" + "-" * 80)
    print("  ACCESS URLS")
    print("-" * 80)
    print("  * Frontend Web Portal     : http://localhost:5173")
    print(f"  * API Gateway             : http://localhost:{GATEWAY_PORT}")
    print("  * Mailpit (Email Sandbox) : http://localhost:18025")
    print("  * RabbitMQ Management UI  : http://localhost:55673")
    print("  * MinIO S3 Console        : http://localhost:59001")
    print("-" * 80)
    print("  DEMO USER ACCOUNTS & PASSWORDS")
    print("  Quickstart creates the administrator. The manual Seed action creates the other accounts.")
    print("-" * 80)
    print(f"  [1] Administrator : admin@demo.example.edu")
    print(f"      Password      : {admin_pass}")
    print(f"      Dashboard     : http://localhost:5173/app/admin")
    print(f"  [2] Faculty/Staff : teacher@demo.example.edu")
    print(f"      Password      : {teacher_pass}")
    print(f"      Dashboard     : http://localhost:5173/app/teacher")
    print(f"  [3] Student       : student@demo.example.edu")
    print(f"      Password      : {student_pass}")
    print(f"      Dashboard     : http://localhost:5173/app/student")
    print(f"  [4] Finance Check : checker@demo.example.edu")
    print(f"      Password      : {checker_pass}")
    print(f"      Role          : Dual-Control Maker-Checker Approver")
    print("-" * 80 + "\n")


def print_status_table():
    """Query and display health status of all infrastructure and services."""
    print_banner()
    print("\n--- TWELVE MICROSERVICES (FASTAPI) ---")
    for name, port in SERVICES:
        open_state = is_port_open(port)
        if open_state:
            health_ok, code = check_http_health(f"http://127.0.0.1:{port}/ready", timeout=0.5)
            status = "[READY]" if health_ok else f"[HTTP {code}]"
        else:
            status = "[OFFLINE]"
        print(f"  {status:10} {name.capitalize() + ' Service':25} (Port {port}) -> http://localhost:{port}/ready")

    print("\n--- FRONTEND & GATEWAY ---")
    gw_open = is_port_open(GATEWAY_PORT)
    gw_status = "[ONLINE] " if gw_open else "[OFFLINE]"
    print(f"  {gw_status:10} {'API Gateway':25} (Port {GATEWAY_PORT}) -> http://localhost:{GATEWAY_PORT}")

    fe_open = is_port_open(FRONTEND_PORT)
    fe_status = "[ONLINE] " if fe_open else "[OFFLINE]"
    print(f"  {fe_status:10} {'React Frontend Portal':25} (Port {FRONTEND_PORT}) -> http://localhost:{FRONTEND_PORT}")

    print("\n--- LOCAL INFRASTRUCTURE PORTS ---")
    pg_open = is_port_open(15432)
    print(f"  {'[ONLINE]' if pg_open else '[OFFLINE]':10} {'PostgreSQL Database':25} (Port 15432)")
    rmq_open = is_port_open(55672)
    print(f"  {'[ONLINE]' if rmq_open else '[OFFLINE]':10} {'RabbitMQ Message Broker':25} (Port 55672)")
    redis_open = is_port_open(56380)
    print(f"  {'[ONLINE]' if redis_open else '[OFFLINE]':10} {'Redis Durable Store':25} (Port 56380)")
    print()


# ==============================================================================
# Platform Orchestration
# ==============================================================================

def prepare_frontend() -> tuple[list[str], dict[str, str]]:
    npm = "npm.cmd" if os.name == "nt" else "npm"
    if not shutil.which(npm):
        raise RuntimeError("Node.js and npm are required to start the frontend.")
    lockfile = FRONTEND / "package-lock.json"
    fingerprint = hashlib.sha256(lockfile.read_bytes()).hexdigest()
    stamp = FRONTEND / "node_modules" / ".smartedu-lock"
    if not stamp.is_file() or stamp.read_text(encoding="utf-8") != fingerprint:
        subprocess.run([npm, "ci"], cwd=FRONTEND, check=True)
        stamp.write_text(fingerprint, encoding="utf-8")

    env = {**os.environ, "VITE_API_BASE_URL": f"http://localhost:{GATEWAY_PORT}"}
    subprocess.run([npm, "run", "build", "--", "--outDir", "dist"], cwd=FRONTEND, env=env, check=True)
    return [
        npm, "run", "preview", "--", "--host", "127.0.0.1",
        "--port", str(FRONTEND_PORT), "--strictPort", "--outDir", "dist",
    ], env


def start_process(name: str, command: list[str], cwd: Path, env: dict[str, str]):
    with (RUNTIME / f"{name}.log").open("ab") as log:
        return subprocess.Popen(
            command, cwd=cwd, env=env, stdout=log, stderr=subprocess.STDOUT,
            start_new_session=os.name != "nt",
        )


def wait_for_services(processes: dict[str, subprocess.Popen], timeout: float = 90):
    deadline = time.monotonic() + timeout
    pending = dict(SERVICES)
    while pending and time.monotonic() < deadline:
        for name, port in list(pending.items()):
            process = processes.get(f"{name}-api")
            if process is not None and process.poll() is not None:
                raise RuntimeError(f"{name} exited during startup. See {RUNTIME / f'{name}-api.log'}.")
            if check_http_health(f"http://127.0.0.1:{port}/ready", timeout=1)[0]:
                pending.pop(name)
        if pending:
            time.sleep(0.5)
    if pending:
        raise RuntimeError(
            f"Services did not become ready: {', '.join(pending)}. See the API logs in {RUNTIME}."
        )


def wait_for_http(url: str, label: str, process: subprocess.Popen | None = None):
    deadline = time.monotonic() + 20
    while time.monotonic() < deadline:
        if process is not None and process.poll() is not None:
            break
        if check_http_health(url, timeout=1)[0]:
            return
        time.sleep(0.5)
    raise RuntimeError(f"{label} did not respond at {url}. See the logs in {RUNTIME}.")


def run_platform(
    services_only: bool = False,
    frontend_only: bool = False,
    gateway_only: bool = False,
    with_docker: bool = False,
):
    """Bring up local infrastructure and APIs before announcing a ready stack."""
    print_banner()
    full_stack = not (frontend_only or gateway_only)
    if full_stack:
        if with_docker:
            docker = shutil.which("docker")
            if docker is None:
                raise RuntimeError("Install Docker with the Compose plugin and start its engine.")
            subprocess.run([docker, "compose", "version"], check=True)
            subprocess.run([docker, "info", "--format", "{{.ServerVersion}}"], check=True)
        else:
            infra = parse_env_file(RUNTIME / "infrastructure.env")
            postgres_port = int(infra.get("POSTGRES_HOST_PORT", "15432"))
            if not is_port_open(postgres_port):
                raise RuntimeError(
                    f"Local PostgreSQL is unavailable at 127.0.0.1:{postgres_port}. "
                    "Start a fresh stack with python run.py --with-docker."
                )

        python = prepare_python()
        ensure_configuration(python)
        if with_docker:
            local_stack(python, "infrastructure")
        local_stack(python, "migrate")
        local_stack(python, "bootstrap-admin")

    RUNTIME.mkdir(parents=True, exist_ok=True)
    processes: dict[str, subprocess.Popen] = {}
    restartable: dict[str, tuple[list[str], Path, dict[str, str]]] = {}
    gateway_server = None

    try:
        if not (frontend_only or with_docker):
            gateway_server = start_native_gateway(GATEWAY_PORT)
        if not frontend_only:
            wait_for_http(f"http://127.0.0.1:{GATEWAY_PORT}/api/health", "Gateway")

        if full_stack:
            print("[*] Starting the service APIs.", flush=True)
            for name, port in SERVICES:
                if is_port_open(port):
                    status, _ = check_http_health(f"http://127.0.0.1:{port}/ready", timeout=1)
                    if not status:
                        raise RuntimeError(f"Port {port} is occupied and the {name} API is not ready.")
                    continue
                api = f"{name}-api"
                cwd = ROOT / "services" / f"{name}-service"
                command = [
                    python, "-m", "uvicorn", "app.main:app", "--host",
                    "0.0.0.0" if with_docker else "127.0.0.1", "--port", str(port),
                ]
                restartable[api] = (command, cwd, build_service_env(name))
                processes[api] = start_process(api, *restartable[api])

            wait_for_services(processes)
            print("[+] All service APIs passed readiness checks.", flush=True)

            infra = parse_env_file(RUNTIME / "infrastructure.env")
            if with_docker or is_port_open(int(infra.get("RABBITMQ_AMQP_HOST_PORT", "55672"))):
                for name, _ in SERVICES:
                    cwd = ROOT / "services" / f"{name}-service"
                    if (cwd / "app" / "event_worker.py").is_file() and f"{name}-api" in processes:
                        worker = f"{name}-events"
                        processes[worker] = start_process(
                            worker, [python, "-m", "app.event_worker"], cwd, build_service_env(name),
                        )

        if not (services_only or gateway_only):
            if is_port_open(FRONTEND_PORT):
                raise RuntimeError(f"Frontend port {FRONTEND_PORT} is already in use.")
            command, env = prepare_frontend()
            restartable["frontend"] = (command, FRONTEND, env)
            processes["frontend"] = start_process("frontend", *restartable["frontend"])
            wait_for_http(f"http://127.0.0.1:{FRONTEND_PORT}", "Frontend", processes["frontend"])

        print("[+] SmartEdu is ready. Press Ctrl+C to stop the native processes.", flush=True)
        if full_stack:
            print("[*] Run python run.py --credentials to view the local admin login.", flush=True)
        mode = "frontend" if frontend_only else "gateway" if gateway_only else "runner"
        while not (RUNTIME / f"{mode}.stop").exists():
            time.sleep(2)
            for name, launch in restartable.items():
                process = processes[name]
                if process.poll() is not None:
                    print(f"[!] {name} exited with code {process.returncode}. Restarting.", flush=True)
                    processes[name] = start_process(name, *launch)
    finally:
        if gateway_server is not None:
            gateway_server.shutdown()
            gateway_server.server_close()
        for process in processes.values():
            kill_process_tree(process)


def main():
    parser = argparse.ArgumentParser(
        description="SmartEdu local quickstart",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python run.py --with-docker   # Initialize and start a fresh local stack
    python run.py                 # Reuse already provisioned local infrastructure
    python run.py --status        # Check health status of all components
    python run.py --stop          # Stop all running microservices and frontend
    python run.py --credentials   # View active login accounts and passwords
    python run.py --test          # Run the 38-test live regression verification
    python run.py --services-only # Start 12 microservices only
    python run.py --frontend-only # Start frontend preview only
    python run.py --gateway-only  # Start native Python API gateway only
        """,
    )
    parser.add_argument("--status", action="store_true", help="Display health and port status of all components")
    parser.add_argument("--stop", action="store_true", help="Stop running microservices and frontend processes")
    parser.add_argument("--credentials", action="store_true", help="Display active demo login credentials and URLs")
    parser.add_argument("--test", "--verify", dest="test", action="store_true", help="Run the live 38-case regression suite")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--services-only", action="store_true", help="Start 12 microservices only (without frontend)")
    modes.add_argument("--frontend-only", action="store_true", help="Start frontend preview server only")
    modes.add_argument("--gateway-only", action="store_true", help="Start native Python API gateway only")
    parser.add_argument("--with-docker", action="store_true", help="Provision Docker infrastructure before migrating and starting the APIs")

    args = parser.parse_args()

    if args.status:
        print_status_table()
        sys.exit(0)

    if args.credentials:
        print_banner()
        print_credentials()
        sys.exit(0)

    if args.stop:
        print_banner()
        stop_running_services()
        sys.exit(0)

    if args.test:
        print_banner()
        test_script = ROOT / "scripts" / "verify_live_local.py"
        if not test_script.exists():
            print("[!] Error: scripts/verify_live_local.py not found.")
            sys.exit(1)
        print("[*] Running 38-case live system regression suite...\n")
        res = subprocess.run([get_python_executable(), str(test_script)], cwd=ROOT)
        sys.exit(res.returncode)

    if args.with_docker and (args.frontend_only or args.gateway_only):
        parser.error("--with-docker requires service startup.")

    try:
        mode = "frontend" if args.frontend_only else "gateway" if args.gateway_only else "runner"
        with platform_lock(mode):
            run_platform(
                services_only=args.services_only,
                frontend_only=args.frontend_only,
                gateway_only=args.gateway_only,
                with_docker=args.with_docker,
            )
    except KeyboardInterrupt:
        print("\n[*] Stopped the native processes.")
    except (OSError, RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"[!] Local startup failed: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
