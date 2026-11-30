# Data Model: TK-00 Constitution Compliance Audit

**Note**: TK-00 introduces **no Django schema changes**. Entities below are documentation/workflow objects used by the compliance report and `tasks.md`.

## ConstitutionRule

Represents one auditable unit from `.specify/memory/constitution.md`.

| Field      | Type   | Rules                                                             |
| ---------- | ------ | ----------------------------------------------------------------- |
| id         | string | Stable key, e.g. `P-I`, `P-III-responsive`, `QG-docstrings`       |
| principle  | string | Core Principle I–V or Quality Gate / stack constraint             |
| statement  | string | Short restatement of the rule under audit                         |
| applicable | bool   | False when domain not built yet (still listed; not a silent omit) |

## ComplianceFinding

One row in the compliance report.

| Field              | Type         | Rules                                           |
| ------------------ | ------------ | ----------------------------------------------- |
| rule_id            | string       | FK-like reference to ConstitutionRule.id        |
| status             | enum         | `PASS` \| `GAP` \| `VIOLATION`                  |
| surfaces           | list[string] | Files/modules/templates audited                 |
| evidence           | string       | Short factual note (what was observed)          |
| disposition        | enum         | `in_scope` \| `deferred` \| `n/a`               |
| deferral_rationale | string       | Required when disposition is `deferred`         |
| residual_risk      | string       | Optional; required for deferred product/UI gaps |

### Status semantics

- **PASS**: Current code satisfies the rule for applicable surfaces.
- **GAP**: Rule not fully met, or not yet applicable because the feature domain is absent — without an active contradiction in shipped code.
- **VIOLATION**: Shipped code actively contradicts the rule (e.g. storefront using unrestricted query managers).

### Transitions

Findings are authored during audit (immutable history in git). Status may change only via a later ticket that remediates and updates the report; TK-00 remediations that clear a GAP should update the same report row to PASS when verification completes.

## RemediationTask

Atomic work item derived from findings (materialized in `tasks.md` by `/speckit.tasks`).

| Field             | Type         | Rules                                                           |
| ----------------- | ------------ | --------------------------------------------------------------- |
| id                | string       | Task id from tasks.md                                           |
| finding_ids       | list[string] | One or more ComplianceFinding rule_ids                          |
| kind              | enum         | `docs_report` \| `test` \| `standards` \| `layering` \| `other` |
| in_ticket         | bool         | True only if allowed by clarifications                          |
| verification      | string       | pytest targets and/or report update checklist                   |
| commit_suggestion | string       | Conventional Commit message template for human                  |

### Allowed in-ticket kinds (clarifications)

- `docs_report` — fill/update compliance report
- `test` — isolation tests for current features
- `standards` — NumPy docstrings/types on tenants + storefront entrypoints
- `layering` — only if audit finds unjustified fat view/ORM (unexpected today)

### Forbidden in-ticket kinds

- Storefront UI/CSS/template responsive fixes
- Branding/banner schema or migrations
- Future-domain test placeholders (catalog/payments/webhooks)

## Relationships

```text
ConstitutionRule 1──* ComplianceFinding
ComplianceFinding *──* RemediationTask   (via finding_ids)
```

## Validation rules

1. Every Core Principle I–V appears as at least one ConstitutionRule / finding.
2. Every `in_scope` GAP/VIOLATION maps to ≥1 RemediationTask or is reclassified deferred with rationale.
3. `VIOLATION` on storefront isolation cannot be deferred without platform-owner override (none granted in clarifications).
4. Deferred Principle III branding and mobile UI must appear in residual risk (SC-006).
