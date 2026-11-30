# Implementation Plan: Constitution Compliance Audit (TK-00)

**Branch**: `tk-00-constitution-audit` | **Date**: 2026-11-29 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/tk-00-constitution-audit/spec.md`

## Summary

Baseline the existing multi-tenant storefront against `.specify/memory/constitution.md`, publish a PASS/GAP/VIOLATION compliance report, and implement only the safe remediations locked in clarifications: isolation-test gaps for current features, and NumPy docstring/typing standards on `tenants` + storefront entrypoints. Explicitly defer storefront UI/responsive fixes and Principle III DB-backed branding/banners. No schema migrations and no deploy/hosting changes.

## Technical Context

**Language/Version**: Python 3.14

**Primary Dependencies**: Django (Cookiecutter Django layout), django-environ, pytest / pytest-django, Bootstrap 5 storefront templates

**Storage**: PostgreSQL (Supabase) via Django ORM — no schema changes in TK-00

**Testing**: pytest + pytest-django (`commerce/tenants/tests/`, `commerce/apps/portfolio/tests.py`)

**Target Platform**: Linux web app (local Docker + Render QA); storefront HTML templates

**Project Type**: Multi-tenant web application (shared-DB SaaS storefront)

**Performance Goals**: N/A for audit ticket (no new hot paths); remediations must not regress existing test suite runtime meaningfully

**Constraints**: Human-gated one-task remediations; no git commit/push by agent; no storefront UI/CSS/template responsive fixes; no branding schema; do not break publishable-store home; exclude migrations and third-party boilerplate from standards VIOLATIONs

**Scale/Scope**: Audit `commerce/tenants/**`, storefront templates/CSS tied to home, related settings/context processors, and current isolation tests; remediate docs/types/tests only within that surface

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

| Gate                                | Status                 | Notes                                                                                                                             |
| ----------------------------------- | ---------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| I. Multi-tenant isolation           | PASS (design)          | No new tenant-scoped models; remediations must not introduce `.all_objects` on storefront paths                                   |
| II. Selectors/services/thin views   | PASS (design)          | YAGNI: home is `TemplateView`; no new fat views; selectors/services only if a remediation introduces non-trivial read/write logic |
| III. Branding & visual decoupling   | PASS with deferred GAP | Document interim settings logo + hard-coded carousel; no schema work (clarification A)                                            |
| III. Mobile/tablet responsiveness   | PASS with deferred GAP | Audit + document only; no UI fixes (clarification A)                                                                              |
| IV. Isolation contract tests        | PASS (design)          | Plan adds missing tests for current features only; no future-domain placeholders                                                  |
| V. YAGNI / incremental              | PASS                   | Audit-first; atomic remediations; product-sized work deferred                                                                     |
| Spec-driven workflow                | PASS                   | specify + clarify complete before this plan                                                                                       |
| Ticket-scoped changes               | PASS                   | Only TK-00 surfaces; no drive-by refactors                                                                                        |
| Human-in-the-loop implement         | PASS                   | One task + tests, then stop for approval                                                                                          |
| Zero autonomous git ops             | PASS                   | Agent suggests Conventional Commit messages only                                                                                  |
| Code standards (NumPy docs / types) | PASS (scoped)          | Remediate tenants + storefront entrypoints only                                                                                   |
| Branching `develop` → `main`        | PASS                   | Feature branch from develop; human merges                                                                                         |

**Post-design re-check**: Unchanged — design artifacts are documentation/contracts only; no unjustified constitution violations introduced.

## Project Structure

### Documentation (this feature)

```text
specs/tk-00-constitution-audit/
├── plan.md                 # This file
├── research.md             # Phase 0
├── data-model.md           # Phase 1 (finding/task entities)
├── quickstart.md           # Phase 1 validation guide
├── contracts/              # Phase 1 report & disposition contracts
│   ├── compliance-report.md
│   └── remediation-disposition.md
├── checklists/
│   └── requirements.md
├── spec.md
└── tasks.md                # Created by /speckit.tasks (not this command)
```

### Source Code (repository root)

```text
commerce/
├── tenants/
│   ├── models.py              # Store, StoreDomain, StoreMembership, TenantAwareModel
│   ├── managers.py            # TenantManager / TenantQuerySet
│   ├── middleware.py          # TenantResolutionMiddleware
│   ├── context_processors.py  # current_store, storefront
│   ├── utils.py               # domain + ContextVar helpers
│   ├── access.py              # membership / merchant permission helpers
│   ├── admin.py               # platform admin
│   └── tests/                 # isolation + access + middleware tests
├── templates/
│   ├── pages/home.html
│   └── partials/              # utility bar, hero, nav, carousel
├── static/css/storefront.css
└── apps/portfolio/            # stub; standards deferred

config/
├── urls.py                    # home TemplateView
└── settings/base.py           # STOREFRONT_BRAND_LOGO_URL
```

**Structure Decision**: Keep Cookiecutter Django layout. TK-00 adds no new apps. Artifacts live under `specs/tk-00-constitution-audit/`. Code remediations touch only `commerce/tenants/**` (and thin storefront entrypoints such as context processors / home wiring already owned there or in `config/urls.py` docstrings if treated as entrypoint), plus tests under `commerce/tenants/tests/`.

## Complexity Tracking

> No constitution violations requiring justification. Deferred GAPs are intentional product follow-ups, not plan exceptions.

| Deferred item                       | Why deferred                           | Follow-up               |
| ----------------------------------- | -------------------------------------- | ----------------------- |
| Storefront mobile nav / overflow UI | Clarification: document only           | Later UI ticket         |
| DB-backed branding & carousel       | Clarification: interim GAP             | Branding ticket         |
| Catalog / payments isolation tests  | Domains not built                      | With those features     |
| Portfolio docstring/typing          | Outside tenants+storefront entrypoints | Optional cleanup ticket |
