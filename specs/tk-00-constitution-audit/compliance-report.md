# Compliance Report: TK-00 Constitution Audit

## Metadata

| Field                           | Value                                                              |
| ------------------------------- | ------------------------------------------------------------------ |
| Ticket                          | TK-00                                                              |
| Feature                         | Constitution Compliance Audit                                      |
| Constitution version            | 1.0.0 (ratified 2026-11-29)                                        |
| Audit date                      | 2026-11-29                                                         |
| Auditor                         | Cursor agent (human-reviewed)                                      |
| Git branch                      | `feat_speckit_spec`                                                |
| Git commit (at report scaffold) | `8f21d1a`                                                          |
| Evidence source                 | [audit-notes.md](./audit-notes.md), [research.md](./research.md)   |
| Contract                        | [contracts/compliance-report.md](./contracts/compliance-report.md) |

## Summary counts

| Status          | Count  |
| --------------- | ------ |
| PASS            | 7      |
| GAP             | 3      |
| VIOLATION       | 0      |
| **Total rules** | **10** |

## Constitution rules (catalog)

Each row is a `ConstitutionRule` (`data-model.md`: `id`, `principle`, `statement`, `applicable`).

| id (`ConstitutionRule.id`) | principle (`ConstitutionRule.principle`)             | statement (`ConstitutionRule.statement`)                                                                                                                     | applicable (`ConstitutionRule.applicable`)                                                                                     |
| -------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| `P-I-tenant-aware`         | Principle I — Strict Multi-Tenant Data Isolation     | Store-owned business models must inherit `TenantAwareModel`; identity models (`Store` / domain / membership) are the tenancy layer, not business rows.       | `true` (catalog/orders not built yet — still listed; N/A for missing product models is a finding disposition, not silent omit) |
| `P-I-query-managers`       | Principle I — Query managers                         | Default reads/writes use `TenantManager` (`Model.objects`); `.all_objects` only on platform admin / allowed webhook paths — never storefront or merchant UI. | `true`                                                                                                                         |
| `P-II-layering`            | Principle II — Service-Layer, Selectors & Thin Views | Complex reads → selectors; writes/workflows → services; views/templates stay thin (YAGNI if home remains a bare `TemplateView`).                             | `true`                                                                                                                         |
| `P-III-branding`           | Principle III — Tenant Branding & Visual Decoupling  | Per-store logos, announcements, social links, hero slides, and color tokens live in durable store configuration — not global settings / hard-coded banners.  | `true` (interim settings logo + hard-coded carousel exist today)                                                               |
| `P-III-responsive`         | Principle III — Mobile & Tablet Responsiveness       | Storefront chrome must work on phone/tablet breakpoints without horizontal overflow; touch-friendly controls.                                                | `true`                                                                                                                         |
| `P-IV-isolation-tests`     | Principle IV — Tenant Isolation & Contract Testing   | Automated tests prove Store A data never leaks into Store B for shipped behaviors.                                                                           | `true`                                                                                                                         |
| `P-V-yagni`                | Principle V — Simplicity & Incremental Delivery      | Prefer skeletons and deferred product-sized work over premature modules or UI rebuilds inside this ticket.                                                   | `true`                                                                                                                         |
| `QG-docstrings`            | Quality Gate — Code Standards & Documentation        | Public project APIs use English NumPy-style docstrings (`Parameters` / `Returns` / `Raises`) and type annotations; migrations/third-party excluded.          | `true`                                                                                                                         |
| `QG-pep8`                  | Quality Gate — PEP 8                                 | Audited project-owned surfaces follow PEP 8.                                                                                                                 | `true`                                                                                                                         |
| `STACK-orm-auth`           | Stack — ORM & Authentication                         | Data access via Django ORM; auth via Django `users.User` — not Supabase Auth / direct Supabase REST bypass of tenancy.                                       | `true`                                                                                                                         |

## Findings table

Columns follow `ComplianceFinding` (`rule_id`, `status`, `surfaces`, `evidence`, `disposition`). Full `deferral_rationale` / `residual_risk` for deferred rows → **T007**.

| Rule ID (`ComplianceFinding.rule_id`) | Constitution reference          | Status (`ComplianceFinding.status`) | Surfaces (`ComplianceFinding.surfaces`)                                                                                 | Evidence (`ComplianceFinding.evidence`)                                                                                                                                  | Disposition (`ComplianceFinding.disposition`) | Deferral / notes                                            |
| ------------------------------------- | ------------------------------- | ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- | ----------------------------------------------------------- |
| `P-I-tenant-aware`                    | Principle I — TenantAwareModel  | PASS                                | `commerce/tenants/models.py`, `commerce/tenants/tests/conftest.py`                                                      | `TenantAwareModel` exists; identity models use `models.Model` by design. No shipped catalog/order models that bypass the base.                                           | `n/a`                                         | Catalog/orders not built — not a VIOLATION                  |
| `P-I-query-managers`                  | Principle I — Query managers    | PASS                                | `commerce/tenants/managers.py`, `context_processors.py`, `config/urls.py`, storefront templates                         | Grep: `.all_objects` only on model definition + tests; no storefront/merchant call sites.                                                                                | `n/a`                                         | Platform `all_objects` remains allowed for admin            |
| `P-II-layering`                       | Principle II — Thin views       | PASS                                | `config/urls.py`, `commerce/tenants/context_processors.py`, `commerce/templates/pages/home.html`                        | Home is bare `TemplateView`; processors only expose `request.store` + settings logo. No fat ORM in templates. T015 confirmed N/A — no empty selectors/services added.    | `n/a`                                         | YAGNI; no code change                                       |
| `P-III-branding`                      | Principle III — Branding        | GAP                                 | `config/settings/base.py`, `commerce/tenants/context_processors.py`, `commerce/templates/partials/hero_carousel.html`   | Logo via `STOREFRONT_BRAND_LOGO_URL`; carousel hard-coded Unsplash URLs — not per-store DB config.                                                                       | `deferred`                                    | Clarification: no branding schema in TK-00 (detail in T007) |
| `P-III-responsive`                    | Principle III — Responsive      | GAP                                 | `commerce/templates/partials/store_hero_nav.html`, `commerce/templates/base.html`, `commerce/static/css/storefront.css` | Category menu uses `d-none d-md-flex` (hidden below `md`); no mobile category access.                                                                                    | `deferred`                                    | Clarification: document only, no UI fixes (detail in T007)  |
| `P-IV-isolation-tests`                | Principle IV — Isolation tests  | GAP                                 | `commerce/tenants/tests/test_tenants.py`, `test_middleware.py`, `test_managers.py`, `test_access.py`, `audit-notes.md`  | Strong base (host→store, inactive 404, cross-store ORM, membership matrix). Gaps G1–G2: home soft-delete 404 integration; explicit no-`.all_objects` on storefront path. | `in_scope`                                    | Remediations T017–T019; no future-domain placeholders       |
| `P-V-yagni`                           | Principle V — YAGNI             | PASS                                | `specs/tk-00-constitution-audit/spec.md`, clarifications, deferred branding/UI                                          | Ticket defers product-sized branding/UI and avoids empty selector modules.                                                                                               | `n/a`                                         | —                                                           |
| `QG-docstrings`                       | Quality Gate — NumPy docs/types | PASS                                | `commerce/tenants/middleware.py`, `utils.py`, `managers.py`, `context_processors.py`, `access.py`, `models.py`          | Entrypoint public APIs now have English NumPy `Parameters`/`Returns`/`Raises` and type annotations (T009–T014). Portfolio/other modules remain residual.                 | `n/a`                                         | Portfolio docstring sweep deferred (see residual risk)      |
| `QG-pep8`                             | Quality Gate — PEP 8            | PASS                                | `commerce/tenants/**`, pre-commit (black/flake8/isort)                                                                  | Audited surfaces under pre-commit; baseline tenants/portfolio tests green (88 passed). No PEP 8 VIOLATION spotted on skim.                                               | `n/a`                                         | —                                                           |
| `STACK-orm-auth`                      | Stack — ORM & auth              | PASS                                | `commerce/tenants/middleware.py`, `managers.py`, `commerce/users/`                                                      | Host resolution and tenant queries use Django ORM; auth is Django user model — not Supabase Auth on storefront.                                                          | `n/a`                                         | —                                                           |

## Residual risk

Deferred findings use `data-model.md` `ComplianceFinding.deferral_rationale` and `ComplianceFinding.residual_risk` (SC-006). Clarifications: branding schema and storefront UI fixes are out of TK-00.

| Rule ID            | `deferral_rationale`                                                                                                                                            | `residual_risk`                                                                                                                                                                                     | Suggested follow-up ticket                                                                               |
| ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| `P-III-branding`   | Spec clarification Option A: keep settings-based logo and hard-coded carousel as interim GAP; no logo FileField, banner models, or branding migration in TK-00. | Merchants cannot yet manage per-store logos/slides/themes in DB; all stores share `STOREFRONT_BRAND_LOGO_URL` and the same Unsplash placeholders until a branding feature lands.                    | `feat/tk-XX-store-branding` (per-store logo variants, announcements, social links, hero slides + themes) |
| `P-III-responsive` | Spec clarification Option A: audit/document only; no template/CSS/hamburger work in TK-00 after prior desktop mega-menu breakage.                               | On viewports `< md`, category mega-menu is hidden (`d-none d-md-flex`); shoppers lack category navigation on phone; possible utility-bar / overflow polish still unverified in a dedicated UI pass. | `feat/tk-XX-storefront-mobile-nav` (touch-friendly nav without breaking desktop mega-menu)               |

### Related deferred slices (not full-row `deferred`, but residual)

| Related to             | What remains after TK-00                                                                                                             | Suggested follow-up                       |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------- |
| `QG-docstrings`        | Portfolio / non-entrypoint modules stay without NumPy docstring sweep (in-ticket fixes limited to tenants + storefront entrypoints). | Optional `chore/docs-portfolio-standards` |
| `P-IV-isolation-tests` | Catalog, payments, and webhook isolation/idempotency tests wait until those domains exist (no failing placeholders in TK-00).        | With catalog / payments tickets           |

## Remediation index

Maps each `in_scope` finding to `RemediationTask` rows (`data-model.md`: `id`, `finding_ids`, `kind`, `in_ticket`, `verification`, `commit_suggestion`). Only kinds allowed by [contracts/remediation-disposition.md](./contracts/remediation-disposition.md). Status updates as tasks complete (T016 / T021 / T022).

### In-scope findings → tasks

| Finding (`RemediationTask.finding_ids`)                                       | Task (`RemediationTask.id`) | kind          | in_ticket | verification                                                                                               | commit_suggestion                                                           | Progress |
| ----------------------------------------------------------------------------- | --------------------------- | ------------- | --------- | ---------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- | -------- |
| `QG-docstrings`                                                               | T009                        | `standards`   | `true`    | NumPy docs/types on `commerce/tenants/middleware.py`; existing tenants tests still green                   | `docs(tenants): add NumPy docstrings to middleware`                         | **done** |
| `QG-docstrings`                                                               | T010                        | `standards`   | `true`    | `commerce/tenants/utils.py` public APIs                                                                    | `docs(tenants): add NumPy docstrings to utils`                              | **done** |
| `QG-docstrings`                                                               | T011                        | `standards`   | `true`    | `commerce/tenants/managers.py` public APIs                                                                 | `docs(tenants): add NumPy docstrings to managers`                           | **done** |
| `QG-docstrings`                                                               | T012                        | `standards`   | `true`    | `commerce/tenants/context_processors.py`                                                                   | `docs(tenants): add NumPy docstrings to context processors`                 | **done** |
| `QG-docstrings`                                                               | T013                        | `standards`   | `true`    | `commerce/tenants/access.py` exported helpers                                                              | `docs(tenants): add NumPy docstrings to access helpers`                     | **done** |
| `QG-docstrings`                                                               | T014                        | `standards`   | `true`    | Public methods on `commerce/tenants/models.py` (no schema change)                                          | `docs(tenants): add NumPy docstrings to tenant models`                      | **done** |
| `QG-docstrings` (report refresh; also `QG-pep8` / `P-II-layering` if changed) | T016                        | `docs_report` | `true`    | Update findings rows after US2; re-run `pytest commerce/tenants/tests commerce/apps/portfolio/tests.py -q` | `docs(specs): refresh TK-00 findings after standards`                       | **done** |
| `P-IV-isolation-tests`                                                        | T017                        | `test`        | `true`    | New/extended test: soft-deleted store cannot serve home                                                    | `test(tenants): assert soft-deleted store home is 404`                      | pending  |
| `P-IV-isolation-tests`                                                        | T018                        | `test`        | `true`    | Test storefront/home path does not use `.all_objects` for tenant reads                                     | `test(tenants): assert storefront avoids all_objects`                       | pending  |
| `P-IV-isolation-tests`                                                        | T019                        | `test`        | `true`    | Optional membership→home gap only if still warranted after G1/G2; else document skip in report             | `test(tenants): cover remaining current-feature isolation gap` or skip note | pending  |
| `P-IV-isolation-tests`                                                        | T020                        | `other`       | `true`    | Production fix only if T017–T019 fail for real behavior bugs; prefer test-only                             | `fix(tenants): …` only if required                                          | pending  |
| `P-IV-isolation-tests`                                                        | T021                        | `docs_report` | `true`    | Update `P-IV-isolation-tests` status/evidence; keep P-III residual risk                                    | `docs(specs): update P-IV finding after isolation tests`                    | pending  |

### Conditional / not in-scope code

| Finding                | Task | kind       | in_ticket     | Notes                                                                  |
| ---------------------- | ---- | ---------- | ------------- | ---------------------------------------------------------------------- |
| `P-II-layering` (PASS) | T015 | `layering` | `false` (N/A) | **done** — no fat ORM; no empty `selectors.py` / `services.py` created |
| `P-III-branding`       | —    | —          | `false`       | Deferred — residual risk only                                          |
| `P-III-responsive`     | —    | —          | `false`       | Deferred — residual risk only                                          |

### Report delivery tasks (already done this phase)

| Task      | kind          | in_ticket | Progress           |
| --------- | ------------- | --------- | ------------------ |
| T005–T008 | `docs_report` | `true`    | **done** (US1 MVP) |
