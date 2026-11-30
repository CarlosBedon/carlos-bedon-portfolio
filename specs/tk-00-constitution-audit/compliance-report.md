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

_Pending T006 (findings fill). Placeholders until each rule has `ComplianceFinding.status`._

| Status          | Count                |
| --------------- | -------------------- |
| PASS            | TBD                  |
| GAP             | TBD                  |
| VIOLATION       | TBD                  |
| **Total rules** | **10** (minimum set) |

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

_Filled in **T006**. Columns follow `ComplianceFinding` (`rule_id`, `status`, `surfaces`, `evidence`, `disposition`, plus deferral fields in T007)._

| Rule ID          | Constitution reference | Status | Surfaces | Evidence | Disposition | Deferral / notes |
| ---------------- | ---------------------- | ------ | -------- | -------- | ----------- | ---------------- |
| _(pending T006)_ |                        |        |          |          |             |                  |

## Residual risk

_Filled in **T007** for every `disposition = deferred` (must include branding + mobile UI)._

## Remediation index

_Filled in **T008** — map `in_scope` findings → `RemediationTask` ids (`kind`, `in_ticket`, verification)._
