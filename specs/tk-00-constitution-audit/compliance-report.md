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
| PASS            | 6      |
| GAP             | 4      |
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

| Rule ID (`ComplianceFinding.rule_id`) | Constitution reference          | Status (`ComplianceFinding.status`) | Surfaces (`ComplianceFinding.surfaces`)                                                                                 | Evidence (`ComplianceFinding.evidence`)                                                                                                                                  | Disposition (`ComplianceFinding.disposition`) | Deferral / notes                                                          |
| ------------------------------------- | ------------------------------- | ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- | ------------------------------------------------------------------------- |
| `P-I-tenant-aware`                    | Principle I — TenantAwareModel  | PASS                                | `commerce/tenants/models.py`, `commerce/tenants/tests/conftest.py`                                                      | `TenantAwareModel` exists; identity models use `models.Model` by design. No shipped catalog/order models that bypass the base.                                           | `n/a`                                         | Catalog/orders not built — not a VIOLATION                                |
| `P-I-query-managers`                  | Principle I — Query managers    | PASS                                | `commerce/tenants/managers.py`, `context_processors.py`, `config/urls.py`, storefront templates                         | Grep: `.all_objects` only on model definition + tests; no storefront/merchant call sites.                                                                                | `n/a`                                         | Platform `all_objects` remains allowed for admin                          |
| `P-II-layering`                       | Principle II — Thin views       | PASS                                | `config/urls.py`, `commerce/tenants/context_processors.py`, `commerce/templates/pages/home.html`                        | Home is bare `TemplateView`; processors only expose `request.store` + settings logo. No fat ORM in templates.                                                            | `n/a`                                         | Empty selectors/services would violate YAGNI                              |
| `P-III-branding`                      | Principle III — Branding        | GAP                                 | `config/settings/base.py`, `commerce/tenants/context_processors.py`, `commerce/templates/partials/hero_carousel.html`   | Logo via `STOREFRONT_BRAND_LOGO_URL`; carousel hard-coded Unsplash URLs — not per-store DB config.                                                                       | `deferred`                                    | Clarification: no branding schema in TK-00 (detail in T007)               |
| `P-III-responsive`                    | Principle III — Responsive      | GAP                                 | `commerce/templates/partials/store_hero_nav.html`, `commerce/templates/base.html`, `commerce/static/css/storefront.css` | Category menu uses `d-none d-md-flex` (hidden below `md`); no mobile category access.                                                                                    | `deferred`                                    | Clarification: document only, no UI fixes (detail in T007)                |
| `P-IV-isolation-tests`                | Principle IV — Isolation tests  | GAP                                 | `commerce/tenants/tests/test_tenants.py`, `test_middleware.py`, `test_managers.py`, `test_access.py`, `audit-notes.md`  | Strong base (host→store, inactive 404, cross-store ORM, membership matrix). Gaps G1–G2: home soft-delete 404 integration; explicit no-`.all_objects` on storefront path. | `in_scope`                                    | Remediations T017–T019; no future-domain placeholders                     |
| `P-V-yagni`                           | Principle V — YAGNI             | PASS                                | `specs/tk-00-constitution-audit/spec.md`, clarifications, deferred branding/UI                                          | Ticket defers product-sized branding/UI and avoids empty selector modules.                                                                                               | `n/a`                                         | —                                                                         |
| `QG-docstrings`                       | Quality Gate — NumPy docs/types | GAP                                 | `commerce/tenants/middleware.py`, `utils.py`, `managers.py`, `context_processors.py`, `access.py`, `models.py`          | Public entrypoints often lack NumPy `Parameters`/`Returns`/`Raises` sections.                                                                                            | `in_scope`                                    | Fix tenants + storefront entrypoints only (T009–T014); portfolio deferred |
| `QG-pep8`                             | Quality Gate — PEP 8            | PASS                                | `commerce/tenants/**`, pre-commit (black/flake8/isort)                                                                  | Audited surfaces under pre-commit; baseline tenants/portfolio tests green (88 passed). No PEP 8 VIOLATION spotted on skim.                                               | `n/a`                                         | —                                                                         |
| `STACK-orm-auth`                      | Stack — ORM & auth              | PASS                                | `commerce/tenants/middleware.py`, `managers.py`, `commerce/users/`                                                      | Host resolution and tenant queries use Django ORM; auth is Django user model — not Supabase Auth on storefront.                                                          | `n/a`                                         | —                                                                         |

## Residual risk

_Filled in **T007** for every `disposition = deferred` (must include branding + mobile UI)._

## Remediation index

_Filled in **T008** — map `in_scope` findings → `RemediationTask` ids (`kind`, `in_ticket`, verification)._
