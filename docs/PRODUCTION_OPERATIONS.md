# Deployment and operations

## Unified gateway and Vercel

The root [Dockerfile](../Dockerfile) runs the unified FastAPI gateway. [Vercel configuration](../vercel.json) builds the Vite frontend and routes API requests to the same gateway. Use the same-origin API when hosting both together. For a separately hosted gateway, configure `VITE_API_BASE_URL` on the frontend and allow the exact frontend origin through `TRUSTED_FRONTEND_ORIGINS` on the gateway.

Configure `DATABASE_URL` for the gateway's PostgreSQL database, `JWT_PRIVATE_KEY_PEM`, `INTERNAL_SERVICE_PRIVATE_KEY_PEM`, `JWT_KEY_ID`, `JWT_ISSUER`, `SECURITY_TOKEN_PEPPER`, and `SECURITY_NOTIFICATION_ENCRYPTION_KEY` through the hosting platform's private environment settings. Set the hosted HTTPS issuer and configure any additional trusted origins explicitly. Use the [authentication guide](IUB_AUTHENTICATION.md) to provision staff privately. Use `/api/health` to confirm mounted services and schema readiness.

## Production readiness

For distributed Kubernetes deployments, start with the [production manifest instructions](../deploy/kubernetes/production/README.md) and verify the release in [staging](../deploy/staging/README.md). Use the [readiness checklist](../config/readiness/checks.yaml) and record the release decision against the exact digest-pinned images. Assign the release, migration, incident, and support owners before the change window. Verify DNS and TLS, secret injection, telemetry and alert delivery, dependency capacity and health, and an approved backup or point-in-time recovery process with recovery objectives.

## Rollout and validation

Use [deploy-production-k8s.ps1](../scripts/deploy-production-k8s.ps1) with the approved release manifest, its readiness record, the expected cluster context, and `-Confirm PRODUCTION_DEPLOY`. Set `PRODUCTION_BACKUP_SCRIPT` to a provider hook that creates or validates the pre-change recovery point, exits nonzero on failure, and prints the recovery reference on its final line. Verify the recovery reference before migrations. Each migration job targets the owning database and uses the approved image digest. Stop rollout if preflight, recovery-point creation, migrations, or workload readiness fails.

Check public HTTPS and `/api/health`, then exercise read-only Student, Teacher, and Admin workflows using authorized smoke accounts. Verify a safe event from outbox through the broker and consumer, and confirm telemetry and alert targets. The production workflow accepts environment-specific hooks through `PRODUCTION_ROLE_SMOKE_SCRIPT`, `PRODUCTION_EVENT_SMOKE_SCRIPT`, and `PRODUCTION_OBSERVABILITY_CHECK_SCRIPT`. Record the results with the release and recovery references.

## Rollback and stabilization

Use [rollback-production-app.ps1](../scripts/rollback-production-app.ps1) with the current and previous release manifests, the expected context, `-Confirm PRODUCTION_ROLLBACK`, and `-SchemaCompatibility SCHEMA_COMPATIBLE` after the technical owner confirms the previous application can use the current schema. This rolls back application images. For incompatible schema or data incidents, use the approved forward fix, repair, or recovery procedure. Rerun the public, role, event, and observability checks after recovery.

Review HTTP errors and latency, workload health, database connections and locks, Redis, RabbitMQ backlog, event processing, access-control incidents, and support reports during the observation window. Follow the [alert runbooks](../RUNBOOKS.md) and document incident ownership, the release decision, and assigned follow-ups. Use the [stabilization checklist](../config/stabilization/checkpoints.yaml) for sign-off and handover.
