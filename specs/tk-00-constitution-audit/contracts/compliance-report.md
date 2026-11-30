# Contract: Compliance Report

**Path**: `specs/tk-00-constitution-audit/compliance-report.md` (filled during implement)
**Consumers**: Platform owner review; `/speckit.tasks` / implement remediations
**Format**: Markdown tables + residual-risk section

## Required sections

1. **Metadata** — ticket id `TK-00`, constitution version, audit date, auditor (agent/human), git branch/commit when audited
2. **Summary counts** — totals for PASS / GAP / VIOLATION
3. **Findings table** — one row per ConstitutionRule (see data-model)
4. **Residual risk** — deferred items with suggested follow-up ticket slug
5. **Remediation index** — maps `in_scope` findings → task ids (filled after `tasks.md` exists; updated as tasks complete)

## Findings table schema

| Column                 | Required             | Values                                        |
| ---------------------- | -------------------- | --------------------------------------------- |
| Rule ID                | yes                  | e.g. `P-I`, `P-III-branding`, `QG-docstrings` |
| Constitution reference | yes                  | Principle / Quality Gate title                |
| Status                 | yes                  | `PASS` \| `GAP` \| `VIOLATION`                |
| Surfaces               | yes                  | repo-relative paths                           |
| Evidence               | yes                  | ≤3 sentences factual                          |
| Disposition            | yes                  | `in_scope` \| `deferred` \| `n/a`             |
| Deferral / notes       | when deferred or n/a | rationale                                     |

## Minimum rule IDs (must all appear)

| Rule ID                | Maps to                                                      |
| ---------------------- | ------------------------------------------------------------ |
| `P-I-tenant-aware`     | Principle I — TenantAwareModel for store-owned business data |
| `P-I-query-managers`   | Principle I — TenantManager vs `.all_objects` surfaces       |
| `P-II-layering`        | Principle II — selectors/services/thin views                 |
| `P-III-branding`       | Principle III — per-store branding/banners                   |
| `P-III-responsive`     | Principle III — mobile/tablet responsiveness                 |
| `P-IV-isolation-tests` | Principle IV — cross-tenant isolation tests                  |
| `P-V-yagni`            | Principle V — incremental delivery                           |
| `QG-docstrings`        | Quality gate — NumPy docstrings + types on public APIs       |
| `QG-pep8`              | Quality gate — PEP 8 on audited surfaces                     |
| `STACK-orm-auth`       | Stack — Django ORM + Django auth (not Supabase Auth bypass)  |

Additional rows allowed for finer splits (middleware, admin soft-delete, etc.).

## Acceptance checks

- [ ] 100% of minimum rule IDs present with exactly one status
- [ ] No `VIOLATION` without surfaces + evidence
- [ ] `P-III-branding` and `P-III-responsive` dispositions are `deferred` per clarifications (unless audit proves PASS)
- [ ] Readable primary pass in under 15 minutes (SC-003)
