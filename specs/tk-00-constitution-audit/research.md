# Research: TK-00 Constitution Compliance Audit

**Date**: 2026-11-29
**Spec**: [spec.md](./spec.md)

## Decision: Artifact-first audit, then scoped remediations

- **Decision**: Produce a formal compliance report (contract schema in `contracts/`) during implementation Task 1, then remediate only: (1) missing isolation tests for current features, (2) NumPy docstring + typing on tenants/storefront entrypoints.
- **Rationale**: Clarifications lock audit+safe remediations while excluding UI and branding schema. Report-first preserves human review of dispositions before code churn.
- **Alternatives considered**: Audit-only ticket (rejected — clarification B); fix UI+branding in TK-00 (rejected — clarifications A/A).

## Decision: Tenant identity models are not TenantAwareModel subclasses

- **Decision**: Classify `Store`, `StoreDomain`, and `StoreMembership` as platform/tenant-identity models inheriting `models.Model` → **PASS** for Principle I (they define tenancy; they are not store-owned business rows). `TenantAwareModel` remains the required base for future catalog/orders/branding/banner/payment rows.
- **Rationale**: Constitution requires tenant-scoped _business_ models to inherit `TenantAwareModel`. Identity tables cannot FK to themselves as “belonging to a store” in the same way without circular design.
- **Alternatives considered**: Force `Store` to inherit `TenantAwareModel` (rejected — nonsensical); mark as VIOLATION (rejected — false positive).

## Decision: `.all_objects` usage today is test/platform-safe

- **Decision**: Current production/runtime code under storefront paths does not call `.all_objects`. Uses appear in tests (`item_model.all_objects.create`) and the manager API definition. Platform admin operating without request store is expected. Status for storefront exposure: **PASS**; keep watching in remediations.
- **Rationale**: Grep shows no storefront view/context processor using `all_objects`.
- **Alternatives considered**: Ban `all_objects` entirely (rejected — constitution allows platform admin + webhooks).

## Decision: Selectors/services are YAGNI for current home

- **Decision**: Missing `selectors.py` / `services.py` for the thin home `TemplateView` is **PASS / not applicable** under Principle II + V, not a VIOLATION. Introduce selectors/services only when a remediation adds non-trivial query or write workflows.
- **Rationale**: Home is `TemplateView.as_view(template_name="pages/home.html")`; context processors only expose `request.store` and settings logo URL.
- **Alternatives considered**: Create empty selector/service modules now (rejected — YAGNI noise).

## Decision: Principle III branding = interim GAP (documented)

- **Decision**: `STOREFRONT_BRAND_LOGO_URL` + hard-coded Unsplash carousel slides → **GAP** (interim), remediation **deferred**. No models/migrations in TK-00.
- **Rationale**: Clarification Option A; constitution wants per-store durable branding, but product-sized schema is out of ticket scope.
- **Alternatives considered**: Minimal logo FileField now (rejected); full branding+slides (rejected).

## Decision: Mobile/tablet storefront = GAP, document only

- **Decision**: Category mega-menu uses `d-none d-md-flex` (hidden below `md`) → **GAP** for Principle III responsiveness. Overflow/touch to be noted in report from template/CSS review. No template/CSS fixes in TK-00.
- **Rationale**: Clarification Option A after prior desktop breakage from Bootstrap navbar collapse attempt.
- **Alternatives considered**: Minimal hamburger in TK-00 (rejected by clarification).

## Decision: Docstring/typing remediation scope

- **Decision**: Treat NumPy `Parameters` / `Returns` / `Raises` + annotations as required on public APIs in: `middleware.py`, `context_processors.py`, `utils.py`, `managers.py`, `access.py`, and public methods on tenant models used by storefront/middleware. Many existing docstrings are prose-only → **GAP**, remediate in ticket. Portfolio and users APIs → audit mention + **defer**.
- **Rationale**: Clarification Option B; constitution quality gate is explicit.
- **Alternatives considered**: Repo-wide sweep (rejected); docs-only report (rejected — clarification wants code fixes in scope).

## Decision: Isolation test remediations for current features

- **Decision**: Existing coverage includes host→store home, unknown/inactive 404, TenantAwareModel cross-store invisibility probe, rich `test_access.py` membership matrix, manager/middleware/admin tests. Likely **GAP**s to add if missing after formal audit: storefront path never uses `all_objects`; soft-deleted store already 404 via middleware (confirm dedicated assertion); publishability vs membership not leaking into public home context. Do **not** add catalog/payment webhook skeletons.
- **Rationale**: Clarification Option B; Principle IV non-negotiable for shipped behavior.
- **Alternatives considered**: Document-only tests (rejected); failing future-domain placeholders (rejected).

## Preliminary compliance map (planning snapshot)

| Rule                           | Preliminary          | Notes                                                                 |
| ------------------------------ | -------------------- | --------------------------------------------------------------------- |
| I Isolation / TenantAwareModel | PASS (+ N/A catalog) | Identity models OK; no business TenantAware rows yet beyond test Item |
| I `.all_objects` on storefront | PASS                 | Not used in storefront code paths                                     |
| II Layering                    | PASS (YAGNI)         | Thin TemplateView + processors                                        |
| III Branding in DB             | GAP                  | Settings logo + hard-coded slides; deferred                           |
| III Responsive mobile/tablet   | GAP                  | Menu hidden `<md`; UI deferred                                        |
| IV Isolation tests             | PASS with GAP        | Strong base; fill current-feature holes                               |
| V YAGNI                        | PASS                 | Matches deferred product work                                         |
| Quality: NumPy docs/types      | GAP                  | Entrypoints need NumPy sections                                       |
| Stack: ORM-only / Django auth  | PASS                 | No Supabase Auth; ORM used                                            |
| Workflow gates                 | PASS                 | Speckit + human gate assumed                                          |

Formal filled report is produced in implement against [contracts/compliance-report.md](./contracts/compliance-report.md).
