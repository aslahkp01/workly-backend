# Workly – Project Roadmap

**Project:** Workly – AI-Powered HR Management System (*Smarter HR. Simpler Work.*)  
**Repository:** `workly-backend`  
**Current Phase:** Phase 2 – System Design & Phase 3/5 Kickoff (`WORKLY-001`)  
**Current Milestone:** Milestone 1 – Stabilize Employee API  

---

## Delivery Milestones (From PRD)

### Release 1 – Pilot Core HR Workflow (Current Target)
1. **Milestone 1 · Stabilize Employee API (`WORKLY-001`)** — *Completed*
   - Separate routers and schemas, fix prototype validation (`is_Active` typo, whitespace trimming, unexpected keys), standardize error format, add `pytest` tests.
2. **Milestone 2 · Persist Records (`WORKLY-002`, `WORKLY-003`)** — *In Progress (`WORKLY-002` Done)*
   - PostgreSQL, SQLAlchemy, Alembic migrations, `/ready` check, unique employee `code` & normalized `email`, cursor pagination.
3. **Milestone 3 · Secure Access (`WORKLY-004` to `WORKLY-007`)** — *Pending*
   - Single-use invitations, password hashing, JWT access/refresh tokens, session revocation, RBAC & record-level scoping, employee search/edit/deactivation (`409` versioning), immutable audit logs.
4. **Milestone 4 · Time & Leave (`WORKLY-008` to `WORKLY-010`)** — *Pending*
   - UTC check-in/out, timezone business dates, HR punch corrections, leave policies/holidays, available/reserved/used balance accounting, atomic manager/HR approvals, notifications, idempotency keys.
5. **Milestone 5 · Pilot Review (`WORKLY-011`)** — *Pending*
   - Docker & GitHub Actions CI, 10k-row performance benchmark, privacy & backup restore drill, end-to-end UAT.

### Later Releases (Deferred)
- **R2 · Documents, Recruitment & Onboarding**
- **R3 · Payroll & HR Analytics**
- **R4 · AI HR Assistant (RAG + Qdrant)**
- **R5 · AI Interview Assistant**

---

## Mentorship Lifecycle Progress

- [x] **Phase 0** – Client Discovery (completed with pilot assumptions logged)
- [x] **Phase 1** – Requirements & Backlog Planning (Release 1 backlog defined)
- [ ] **Phase 2** – System Design *(Current)*
- [ ] **Phase 3** – Project Initialization & Structure
- [ ] **Phase 4** – Database Engineering
- [ ] **Phase 5** – Core Backend Development
- [ ] **Phase 6** – Advanced Backend Engineering
- [ ] **Phase 7** – AI Engineering
- [ ] **Phase 8** – Testing & QA
- [ ] **Phase 9** – Production Deployment
- [ ] **Phase 10** – Client Delivery & Maintenance
