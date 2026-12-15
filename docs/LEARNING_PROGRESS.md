# Workly – Learning Progress Tracker

**Developer:** Muhammad Aslah  
**Starting Baseline:** Basic Python, basic FastAPI (`GET`/`POST`), basic Pydantic validation.  

---

## Concepts Learned
- **Git & Repository Setup:** `.gitignore` for `.venv/`, initializing a repository, committing only tracked source files, connecting to GitHub (`origin/main`).
- **Phase 0 – Client Discovery:** Functional requirements vs. non-functional requirements vs. business rules; checking existing requirements before asking client questions; identifying scope boundaries (breaks/OT/biometrics deferred).
- **Phase 1 – Planning & Backlog:** Breaking a PRD into Epics, User Stories, Acceptance Criteria, and ordered Milestones.
- **WORKLY-001 (FastAPI Architecture & Validation):** Layered separation (`routers`, `schemas`, `services`, `exceptions`), Pydantic v2 strict validation (`extra="forbid"`, `str_strip_whitespace=True`), `request_id` middleware, central `@app.exception_handler`, and `pytest` + `TestClient`.
- **WORKLY-002 (Database Foundations):** `.env` & `pydantic-settings`, SQLAlchemy `engine`/`SessionLocal`/`get_db()` (`try...finally: db.close()`), Alembic migrations (`alembic/env.py`), `/ready` readiness check, and FastAPI `dependency_overrides` for testing.

## Currently Learning (Phase 2 & `WORKLY-001`)
- Client-server request-response lifecycle (Flutter -> FastAPI -> Database -> JSON response).
- Layered project structure (`routers`, `schemas`, `services`, later `models`/`repositories`).
- Strict Pydantic v2 input validation (`str_strip_whitespace`, `extra="forbid"`, separate input/output schemas).
- Consistent API error responses and automated testing with `pytest` + `TestClient`.

## Concepts Requiring Revision
- *(None logged yet — will update after code reviews and check-ins.)*

## Technical Debt & Known Bugs
1. `main.py` uses an in-memory `employees` list (lost on restart; addressed in `WORKLY-002`/`003`).
2. `EmployeeCreate` has `is_Active` typo, accepts blank whitespace, and silently ignores unknown fields (addressed in `WORKLY-001`).
3. No automated tests or `pytest` installed yet (addressed in `WORKLY-001`).
