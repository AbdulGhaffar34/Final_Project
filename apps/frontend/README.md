# IUB web frontend

React and TypeScript application for the public campus explorer and the Student,
Teacher, and Admin workspaces. The browser sends application API requests through
the gateway. Account and session setup is in the
[authentication guide](../../docs/IUB_AUTHENTICATION.md).

From the repository root, start the local stack using the [project README](../../README.md).
To work on the frontend separately, stop its recorded preview process and run
these commands against the running gateway.

~~~powershell
npm --prefix apps/frontend run dev
npm --prefix apps/frontend run typecheck
npm --prefix apps/frontend run lint
npm --prefix apps/frontend run test
npm --prefix apps/frontend run build
~~~

Vite proxies local API requests to `http://localhost:18080` by default. Set
`VITE_API_GATEWAY_URL` to change the development proxy target.
Set `VITE_API_BASE_URL` for a separate public API origin and allow the frontend
origin on the gateway. The production build is written to `dist/` at the
repository root.
