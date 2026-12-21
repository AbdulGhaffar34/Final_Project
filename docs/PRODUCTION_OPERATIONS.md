# Deployment and operations

## Unified gateway and Vercel

The root [Dockerfile](../Dockerfile) runs the unified FastAPI gateway. The
[Vercel configuration](../vercel.json) builds the Vite frontend and runs the
same gateway at `/api` using the file-based Python function. Import the
repository root with the Vite preset. The build runs `npm run build` and serves
`dist` using Node.js 24 and Python 3.12. Vercel builds the API function separately. Keep its self-contained
`api/requirements.txt` pins aligned with the backend constraints.

Configure the following in the intended Vercel environment before creating a
preview. Use a separate PostgreSQL database or branch for Preview so it cannot
change Production data.

- `DATABASE_URL` must point to reachable PostgreSQL. Use a pooled connection
  URL for the request-serving deployment.
- `JWT_PRIVATE_KEY_PEM` and `INTERNAL_SERVICE_PRIVATE_KEY_PEM` hold the RSA
  and Ed25519 private keys. Set `JWT_KEY_ID` and a stable HTTPS `JWT_ISSUER`.
- Set independent secrets for `SECURITY_TOKEN_PEPPER`,
  `SECURITY_NOTIFICATION_ENCRYPTION_KEY`, and `PAYMENT_WEBHOOK_SECRET`.
  Use a URL-safe Base64-encoded 32-byte key for notification encryption.
- Leave `VITE_API_BASE_URL` empty for the bundled gateway. If the frontend
  uses a separately hosted gateway, point it to that HTTPS API and allow its
  exact frontend origin through the gateway's `TRUSTED_FRONTEND_ORIGINS`.

Gateway startup initializes a fresh unified database and adds the nullable IUB
campus field when upgrading an older unified PostgreSQL instance. Apply any
other required service migrations before switching traffic.
Check `/api/health` for HTTP 200 and test Student registration, staff sign-in,
and logout. Provision staff privately using the
[authentication guide](IUB_AUTHENTICATION.md).

Set `STORAGE_BACKEND=s3` with an HTTPS S3-compatible endpoint, a private bucket,
and authorized `S3_ACCESS_KEY` and `S3_SECRET_KEY` values for persistent files.
The hosted application defaults to a 4 MiB file limit to leave room for
multipart overhead within Vercel's standard request size.
File operations return HTTP 503 until durable storage is configured.

Use external Redis and RabbitMQ and run the existing worker processes on an
always-on host for features that depend on background jobs or event delivery.
Configure a mail provider for email and `GEMINI_API_KEY` for AI-assisted
learning. The Vercel request function does not run persistent worker processes.

## Production readiness

For distributed Kubernetes deployments, start with the [production manifest instructions](../deploy/kubernetes/production/README.md) and verify the release in [staging](../deploy/staging/README.md). Use the [readiness checklist](../config/readiness/checks.yaml) and record the release decision against the exact digest-pinned images. Assign the release, migration, incident, and support owners before the change window. Verify DNS and TLS, secret injection, telemetry and alert delivery, dependency capacity and health, and an approved backup or point-in-time recovery process with recovery objectives.

## Rollout and validation

Use [deploy-production-k8s.ps1](../scripts/deploy-production-k8s.ps1) with the approved release manifest, its readiness record, the expected cluster context, and `-Confirm PRODUCTION_DEPLOY`. Set `PRODUCTION_BACKUP_SCRIPT` to a provider hook that creates or validates the pre-change recovery point, exits nonzero on failure, and prints the recovery reference on its final line. Verify the recovery reference before migrations. Each migration job targets the owning database and uses the approved image digest. Stop rollout if preflight, recovery-point creation, migrations, or workload readiness fails.

Check public HTTPS and `/api/health`, then exercise read-only Student, Teacher, and Admin workflows using authorized smoke accounts. Verify a safe event from outbox through the broker and consumer, and confirm telemetry and alert targets. The production workflow accepts environment-specific hooks through `PRODUCTION_ROLE_SMOKE_SCRIPT`, `PRODUCTION_EVENT_SMOKE_SCRIPT`, and `PRODUCTION_OBSERVABILITY_CHECK_SCRIPT`. Record the results with the release and recovery references.

## Rollback and stabilization

Use [rollback-production-app.ps1](../scripts/rollback-production-app.ps1) with the current and previous release manifests, the expected context, `-Confirm PRODUCTION_ROLLBACK`, and `-SchemaCompatibility SCHEMA_COMPATIBLE` after the technical owner confirms the previous application can use the current schema. This rolls back application images. For incompatible schema or data incidents, use the approved forward fix, repair, or recovery procedure. Rerun the public, role, event, and observability checks after recovery.

Review HTTP errors and latency, workload health, database connections and locks, Redis, RabbitMQ backlog, event processing, access-control incidents, and support reports during the observation window. Follow the [alert runbooks](../RUNBOOKS.md) and document incident ownership, the release decision, and assigned follow-ups. Use the [stabilization checklist](../config/stabilization/checkpoints.yaml) for sign-off and handover.
