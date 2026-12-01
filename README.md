# Warehouse Management System — API

Django REST Framework API for the Warehouse Management System take-home assessment.

## Requirements

Development environment used: Python 3.12.10, Django 5.2.19 and Django REST Framework 3.18.3. Use Python 3.12 or a compatible version supported by the pinned dependencies in `requirements.txt`.

## Local setup

From the API repository root:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create an uncommitted `.env` file in the API repository root:

```dotenv
DJANGO_SECRET_KEY=replace-with-a-long-random-secret
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
SQLITE_PATH=./db.sqlite3
```

`DJANGO_SECRET_KEY` is required. `DJANGO_DEBUG` defaults to false. `DJANGO_ALLOWED_HOSTS` and `CORS_ALLOWED_ORIGINS` are comma-separated lists. `SQLITE_PATH` is the SQLite database file path; when omitted, the project uses `db.sqlite3` in the API repository. Never commit `.env` or real secrets.

Apply migrations:

```powershell
python manage.py migrate --noinput
```

## Seed demo data

The idempotent seed command prepares demo users, warehouse locations, the shuttle record and reproducible dashboard sample history:

```powershell
python manage.py seed_demo
```

Set all six variables before running the command:

| Variable | Account |
|---|---|
| `EVAL_ADMIN_USERNAME` / `EVAL_ADMIN_PASSWORD` | Admin (`demo_admin`) |
| `EVAL_AUDITOR_USERNAME` / `EVAL_AUDITOR_PASSWORD` | Auditor (`demo_auditor`) |
| `EVAL_TECHNICIAN_USERNAME` / `EVAL_TECHNICIAN_PASSWORD` | Technician (`demo_technician`) |

PowerShell example (replace placeholders with local disposable values; do not commit them):

```powershell
$env:EVAL_ADMIN_USERNAME = "demo_admin"
$env:EVAL_ADMIN_PASSWORD = "<LOCAL_DISPOSABLE_ADMIN_PASSWORD>"
$env:EVAL_AUDITOR_USERNAME = "demo_auditor"
$env:EVAL_AUDITOR_PASSWORD = "<LOCAL_DISPOSABLE_AUDITOR_PASSWORD>"
$env:EVAL_TECHNICIAN_USERNAME = "demo_technician"
$env:EVAL_TECHNICIAN_PASSWORD = "<LOCAL_DISPOSABLE_TECHNICIAN_PASSWORD>"
python manage.py seed_demo
```

For hosted evaluation, use the separate credentials supplied to the evaluator. Each hosted password must be different, 12–128 characters and contain no whitespace. Never put hosted passwords in public documentation, source code or test logs. Re-running the seed command should not duplicate demo users or base records.

## Run the API

```powershell
python manage.py runserver 127.0.0.1:8000 --noreload
```

Unauthenticated readiness endpoint:

```text
GET http://127.0.0.1:8000/health/
```

Local frontend API base URL: `http://127.0.0.1:8000/api`.

## Main API routes

| Method | Path | Purpose |
|---|---|---|
| `POST` | `/api/auth/login/` | Obtain authentication tokens |
| `POST` | `/api/auth/refresh/` | Refresh access token |
| `GET` | `/api/auth/me/` | Current authenticated user |
| `GET`, `POST` | `/api/auth/users/` | List/create users (Admin only) |
| `GET`, `PATCH` | `/api/auth/users/<id>/` | Retrieve/update user (Admin only) |
| `GET` | `/api/locations/` | List warehouse locations |
| `GET` | `/api/pallets/<id>/` | Retrieve pallet details |
| `POST` | `/api/operations/load/` | Load a pallet (Admin or Technician) |
| `POST` | `/api/operations/unload/` | Unload a pallet (Admin or Technician) |
| `GET` | `/api/shuttle/` | View shuttle status |
| `GET` | `/api/dashboard/` | Occupancy dashboard (Admin or Auditor) |

Protected endpoints require authentication. The API enforces role restrictions independently of frontend route guards.

## Data behaviour

The 5×5 floor has A1 as the transfer point and 24 storage positions. Each storage position holds at most one pallet. Pallet number and barcode are unique; quantity must be positive. Load validates a free storage destination. Unload removes the pallet from stock and frees the position. One database-backed shuttle record stores identifier, status and battery percentage. Current dashboard counts are derived from current warehouse state; seven-day sample history is illustrative and marked as sample data.

## Database and deployment

Local evaluation uses SQLite and honours `SQLITE_PATH`. Hosted deployment must use persistent relational storage and must not rely on an ephemeral server filesystem for durable data. Apply migrations before starting the service. Exact provider-specific database settings and start commands should be added here once the host is selected.

The assessment runner may supply `DJANGO_ALLOWED_HOSTS`, `CORS_ALLOWED_ORIGINS` and `SQLITE_PATH`; do not override evaluator-provided values.

## Tests and verification

The UI repository contains the Playwright end-to-end suite and should be run with both services running. During local development the UI suite reported 8 passing tests. A separate backend role-permission verification run reported 12/12 expected status checks. Admin/Technician operation checks used intentionally empty payloads and returned 400 after reaching validation; these were not successful stock operations. A separate Playwright test exercised Technician load/unload.

Re-run checks against the final commit and disclose any failures or known gaps.
