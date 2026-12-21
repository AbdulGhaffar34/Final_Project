# IUB portal authentication

Students register with an email address, a password, and their IUB campus. The resulting session opens the student workspace. Faculty and administrators sign in with accounts provisioned through the staff CLI or the existing administrator-only user management screen. Students see courses after Academic creates their profile and enrolls them. Faculty see classes after Academic assigns them.

## Provision staff

Apply the Identity migrations before provisioning accounts. The full local stack applies migrations and initializes the built-in roles during startup. For standalone Identity, run these commands from `services/identity-service` with the service's intended `DATABASE_URL` configured in its private environment.

~~~powershell
python -m alembic upgrade head
python -m app.scripts.seed_rbac
python -m app.scripts.seed_staff --env-file ../../.env.local
~~~

For the generated local stack, run from the repository root after setup.

~~~powershell
.venv\Scripts\python.exe scripts\local_stack.py seed-staff
~~~

Fill the required fields for each role you want to provision in the gitignored root `.env.local`. The campus must exactly match one of the university's five campus names. The password must meet the portal password policy. Use the staff member's actual email and name.

~~~dotenv
SEED_ADMIN_EMAIL=
SEED_ADMIN_PASSWORD=
SEED_ADMIN_NAME=
SEED_ADMIN_CAMPUS=
SEED_TEACHER_EMAIL=
SEED_TEACHER_PASSWORD=
SEED_TEACHER_NAME=
SEED_TEACHER_CAMPUS=
~~~

For more staff, create a gitignored `seed_staff.local.json` containing an array of objects with `email`, `full_name`, `password`, `campus`, and `role`. Use `admin` and `teacher` for the role values. Supply the file via `--file` to either command. Running the seeder again preserves existing matching accounts and their passwords. An email associated with a different role causes the batch to fail. Output contains only account email, role, and result.

For a local unified gateway, start it once with an explicit disposable SQLite file in `DATABASE_URL` to initialize its schema. Run the same staff module from the Identity directory with that `DATABASE_URL` and `ALLOW_LOCAL_GATEWAY_SQLITE=true` in the CLI process. Hosted deployments require PostgreSQL.

The optional local finance workflow also needs a second privately provisioned administrator. Put that account into the staff JSON and supply its credentials to the fixture runner via `SEED_CHECKER_EMAIL` and `SEED_CHECKER_PASSWORD` in the same ignored environment file.

## Sessions and existing accounts

The browser holds a short-lived signed access token in memory. The server rotates an HttpOnly refresh cookie using SameSite=Lax by default and requires Secure cookies in hosted environments. Signing out revokes the account's sessions and clears private application data. The existing email verification policy applies when explicitly enabled.

Identity migration `0008_user_campus` adds a constrained campus field. Existing accounts without campus information can be assigned their campus through the admin update API. Archive any retired development databases containing previously generated demo accounts before sharing the project. For a hosted installation, run the migration against the configured Identity database and provision staff using its own private environment.
