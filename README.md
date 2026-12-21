# Smart Education Platform

An integrated enterprise educational platform with twelve independent Python/FastAPI microservices, a React/TypeScript frontend, and Student, Teacher, and Admin workspaces. Each service owns its private database. HTTP contracts and durable RabbitMQ domain events connect services.

The local demonstration uses PostgreSQL, two authenticated Redis instances, RabbitMQ, private MinIO storage, Mailpit, and an Nginx API Gateway.

---

## Quickstart

Install Python 3.12, Node.js 24 with npm, and Docker with the Compose plugin.
Start Docker's Linux engine and run the following command from the repository root.

```bash
python run.py --with-docker
```

The first run installs the host dependencies, generates private local configuration,
starts the Compose infrastructure and gateway, and migrates all 12 PostgreSQL
databases. It creates the local administrator, checks every API's readiness,
and starts the workers and frontend. Later runs reuse the databases and credentials
and apply any pending migrations.

Open [the frontend](http://localhost:5173) after the runner reports readiness.
The initial account is `admin@demo.example.edu`. Run `python run.py --credentials`
to read its generated password locally. The manual Seed step below adds the
Student and Teacher demonstration accounts and fixtures.

### Common commands

```bash
python run.py --with-docker                  # Initialize and start the full local stack
python run.py                                # Use already provisioned local infrastructure
python run.py --with-docker --services-only  # Initialize infrastructure and start APIs and workers
python run.py --frontend-only                # Build and start the frontend against the local gateway
python run.py --gateway-only                 # Start the native gateway on port 18080
python run.py --status                       # Check service and port status
python run.py --test                         # Run the live regression suite
```

Without `--with-docker`, the runner expects PostgreSQL and the other local
dependencies to be running with the generated configuration. It still runs
migrations before starting the APIs.

Use `Ctrl+C` to stop the native processes. The following command stops the
Compose infrastructure and keeps its data volumes.

```bash
docker compose --project-name smartedu-local --env-file .integration/runtime/infrastructure.env -f docker-compose.local.yml down
```

---

## Deploy to Vercel

The platform is pre-configured for one-click deployment to [Vercel](https://vercel.com):

```bash
# Deploy with Vercel CLI
npx vercel

# Deploy to production
npx vercel --prod
```

For complete instructions and environment variable setup (`VITE_API_BASE_URL`), see [VERCEL_DEPLOYMENT_GUIDE.md](VERCEL_DEPLOYMENT_GUIDE.md).

---

## Windows PowerShell (Manual Multi-Step / Legacy Runner)

Prerequisites: Python 3.12 (`py -3.12`), Node.js 24/npm, Git, Docker Desktop with the Linux engine running, and Google Chrome for the local browser runner. Run from this repository. Initial dependency and source-image downloads require network access.

```powershell
# 1. Install dependencies and generate isolated local configuration
.\scripts\local.ps1 -Action Configure
# 2. Start this project's infrastructure, gateway and private storage
.\scripts\local.ps1 -Action Infrastructure
# 3. Apply migrations to each service's own database
.\scripts\local.ps1 -Action Migrate
# 4. Start the 12 APIs, verify readiness, then start their owned event workers
.\scripts\local.ps1 -Action Services
# 5. Seed labelled demonstration records through the owner APIs
.\scripts\local.ps1 -Action Seed
# 6. Build and start the production frontend preview
.\scripts\local.ps1 -Action Frontend
# 7. Open the application
Start-Process 'http://localhost:5173'
# 8. Run suites, frontend lint/build, live workflows and browser/accessibility checks
.\scripts\local.ps1 -Action Test
# 9. Stop only recorded local processes and this Docker project; retain volumes
.\scripts\local.ps1 -Action Stop
```

If PowerShell blocks local scripts, invoke them with `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\local.ps1 -Action Configure` (and the desired action). This does not change the machine execution policy. Seeding requires responding APIs, so Services precedes Seed.

Demo emails: `admin@demo.example.edu`, `teacher@demo.example.edu`, `student@demo.example.edu`. Inspect the ignored `.integration/runtime/secrets.json` locally: `DEMO_PASSWORD` is Admin's password; the other roles use `TEACHER_PASSWORD` and `STUDENT_PASSWORD`. Do not commit or distribute that file. Configure preserves existing credentials and service `.env` files.

Frontend is at `http://localhost:5173`, the gateway is at `http://localhost:18080`,
and the local email viewer is at `http://localhost:18025`. The APIs listen on
ports 8001–8012 in order from Identity through Payroll. Infrastructure host ports
include PostgreSQL 15432, cache Redis 56379, durable Redis 56380, RabbitMQ
55672/55673, MinIO 59000/59001, and SMTP 11025.

## Verification and development

```powershell
.venv\Scripts\python.exe scripts\local_stack.py status
.venv\Scripts\python.exe scripts\verify_local.py
.venv\Scripts\python.exe scripts\verify_live_local.py
.venv\Scripts\python.exe scripts\run_local_e2e.py
.venv\Scripts\python.exe scripts\run_local_performance.py --profile smoke
.venv\Scripts\python.exe scripts\run_local_performance.py --profile srs-500
.venv\Scripts\python.exe scripts\inspect_local_query_plans.py
.venv\Scripts\python.exe scripts\secret_scan.py --strict
.venv\Scripts\python.exe scripts\container_security_audit.py --strict
# Optional: build all ten Linux service images using the verified wheel cache
.venv\Scripts\python.exe scripts\build_local_images.py --prepare
# Start disposable containers and verify health, owned migrations and authenticated APIs
.venv\Scripts\python.exe scripts\verify_local_images.py
Push-Location apps\frontend
npm run lint
npm run test -- --run
npm run build
Pop-Location
```

Run load tests separately from browser timing checks. The local load runner uses three demo identities and leaves edge security limits enabled. Its result does not establish institutional acceptance or production capacity. For development, stop the recorded frontend and run `npm run dev -- --host 127.0.0.1 --port 5173 --strictPort` in `apps/frontend`.

Python dependency versions are constrained to the locally tested set in `requirements.constraints.txt`. The optional image helper downloads Linux wheels on the host with package hash validation, then builds the normal service recipes using that cache. Normal root-context Dockerfiles can also install directly from the package index. Container verification removes only its randomly named temporary containers and preserves all volumes. Browser checks create fresh labelled assessment fixtures, including a real one-minute expiry case, so repeated runs do not exhaust a Student's demonstration attempt quota.

Logs/private PID records: `.integration/runtime`. Test evidence/screenshots/load reports: `artifacts`. These directories are ignored. Original sprint archives are retained locally; imports are recorded in [the inventory](docs/integration/SPRINT_INVENTORY.md). Do not rerun archive overlays over the repaired integration.

See [the delivery report](docs/integration/FINAL_DELIVERY_REPORT.md) for actual PASS/FAIL/SKIPPED/NOT RUN results and remaining external gates. Staging, production, institutional UAT, accepted disaster-recovery objectives, sustained availability, and release approval require their real environments and owners.
