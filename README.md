# IUB Academic Portal

The Islamia University of Bahawalpur portal provides Student, Teacher, and Admin workspaces. The React and TypeScript frontend connects through a gateway to twelve FastAPI services with separate PostgreSQL databases in the local stack.

## Run locally

Install Python 3.12, Node.js 24 with npm, and Docker with Compose. Start Docker's Linux engine and run from the repository root.

~~~powershell
python run.py --with-docker
~~~

The first run installs dependencies, generates private configuration, starts the infrastructure, applies service migrations, and starts the APIs, workers, and frontend. Open [the portal](http://localhost:5173) after startup. The gateway listens on port 18080 and the local email viewer on port 18025.

Students register using their email and one of the five IUB campuses. Faculty and administrators use provisioned accounts. See the [authentication guide](docs/IUB_AUTHENTICATION.md) for private staff provisioning and campus migration. The Academic service manages enrollments and teaching assignments.

~~~powershell
python run.py --status
python run.py --with-docker --services-only
python run.py --frontend-only
python run.py --gateway-only
~~~

For a manual Windows startup, run [local.ps1](scripts/local.ps1) with the actions Configure, Infrastructure, Migrate, Services, and Frontend in order. The optional Seed action requires running APIs and privately provisioned QA accounts. Stop the local stack with `.\scripts\local.ps1 -Action Stop` to preserve database volumes.

## Develop and test

~~~powershell
npm --prefix apps/frontend run typecheck
npm run lint
npm test
npm run build
.venv\Scripts\python.exe scripts\verify_local.py
~~~

Use `.\scripts\local.ps1 -Action Test` for local live API and browser verification against the running stack. Test output and diagnostic reports are written under the ignored `artifacts/` directory. Private local configuration stays under `.integration/runtime/` and ignored environment files.

## Deploy and operate

See the [deployment and operations guide](docs/PRODUCTION_OPERATIONS.md), [production Kubernetes manifests](deploy/kubernetes/production/README.md), and [alert runbooks](RUNBOOKS.md). Campus directory, transport, facilities, and event examples are demonstration data.
