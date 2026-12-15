# Workly – Product Backlog

**Last Updated:** 2026-12-13  
**Current Sprint / Focus:** Milestone 1 – Stabilize Employee API  

---

## Tracking Summary (Rule 19: Tracked Separately)

### Completed (Verified)
- `SETUP-001` – Initialize Git repository (`main`), add `.gitignore`, and push to GitHub (`aslahkp01/workly-backend`).
- `WORKLY-001` – Stabilize Employee API: refactored into `app/` (`routers`, `schemas`, `services`, `exceptions`), fixed `is_Active` typo & whitespace trimming, added `request_id` middleware + standard error handlers (`404`, `422`), and verified 7/7 `pytest` tests.
- `WORKLY-002` – Database Setup: configured `.env` + `pydantic-settings` (`app/config.py`), PostgreSQL 18 + SQLAlchemy (`app/database.py`), Alembic migrations (`alembic/env.py`), `GET /ready` (`200`/`503`), and verified 9/9 `pytest` tests.

### Unverified / Existing Prototype
- *(None — prototype gaps resolved in `WORKLY-001`.)*

### In Progress
- *(Ready to start `WORKLY-003` – Persist `Employee` & `Department` in PostgreSQL)*

---

## Pending Release 1 Backlog

| ID | Milestone | Story / Scope | Status |
| --- | --- | --- | --- |
| `WORKLY-001` | M1 · Stabilize Employee API | Refactor `main.py` into routers & schemas; fix validation (`422`), lookup (`404`), create (`201`), standard errors, and tests | Done |
| `WORKLY-002` | M2 · Persist Records | Configure settings, PostgreSQL connection, SQLAlchemy, Alembic, and `/ready` | Done |
| `WORKLY-003` | M2 · Persist Records | Implement `EMP-01` persistence (`code`, normalized `email`, `start_date`, `manager_id`), `409` on duplicates, cursor pagination, `/api/v1` prefix | Pending |
| `WORKLY-004` | M3 · Secure Access | Implement `AUTH-01` invitations, password hashing, JWT login/refresh/logout, password reset | Pending |
| `WORKLY-005` | M3 · Secure Access | Implement RBAC, record-level authorization scoping, and `GET /api/v1/me` | Pending |
| `WORKLY-006` | M3 · Secure Access | Implement `EMP-02` search/filter, optimistic locking (`409`), and employee deactivation | Pending |
| `WORKLY-007` | M3 · Secure Access | Implement `AUD-01` immutable audit log service and `GET /api/v1/audit-events` | Pending |
| `WORKLY-008` | M4 · Time & Leave | Implement `TIME-01` & `TIME-02` check-in/out, timezone business dates, HR corrections, and `Idempotency-Key` | Pending |
| `WORKLY-009` | M4 · Time & Leave | Implement `LEAVE-01` & `LEAVE-02` policies, holidays, balances (available/reserved/used), and concurrency-safe submission | Pending |
| `WORKLY-010` | M4 · Time & Leave | Implement `LEAVE-03` atomic decisions, withdrawals, cancellations, and in-app notifications (`GET /me/notifications`) | Pending |
| `WORKLY-011` | M5 · Pilot Review | Docker, GitHub Actions CI, 10k-employee benchmark, backup/restore drill, and E2E UAT | Pending |

---

## Pilot Assumptions & Open Client Decisions
- **Assumed for Pilot:** Single organization, synthetic data only, `Asia/Kolkata` timezone, `Mon–Fri` workweek, 1 open attendance session per employee (no separate break punches or OT calculation in R1), no biometric hardware integration in R1, first `Administrator` seeded via CLI/bootstrap.
- **Still Open (Confirm before Pilot Launch):** Leave carryover policy, holiday calendar specifics, escalation fallback when an employee has no manager or manager is absent, overnight shift reporting rules.
