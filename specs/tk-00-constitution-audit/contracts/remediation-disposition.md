# Contract: Remediation Disposition Rules

Defines how findings become (or do not become) in-ticket work under TK-00.

## Disposition matrix

| Finding class                                        | Default disposition | In-ticket code allowed?                       |
| ---------------------------------------------------- | ------------------- | --------------------------------------------- |
| Isolation VIOLATION on storefront/merchant path      | `in_scope`          | Yes — must fix                                |
| Missing isolation test for shipped behavior          | `in_scope`          | Yes — add tests                               |
| NumPy/typing GAP on tenants + storefront entrypoints | `in_scope`          | Yes — standards only                          |
| Fat view / misplaced ORM (if found)                  | `in_scope`          | Yes — extract selector/service if warranted   |
| `P-III-responsive` GAP                               | `deferred`          | **No** UI/CSS/template changes                |
| `P-III-branding` GAP                                 | `deferred`          | **No** schema/migrations                      |
| Future domain (catalog/payments/webhooks)            | `deferred` or `n/a` | **No** failing placeholders                   |
| Portfolio / non-entrypoint standards                 | `deferred`          | No                                            |
| Platform-admin `.all_objects` / unrestricted paths   | `n/a` or PASS note  | No change required if clearly platform-scoped |

## Task atomicity rules

1. One logical remediation per task (report fill, one test module gap, one module’s docstrings, etc.).
2. Each task lists verification: pytest node ids and/or report row updates.
3. Implement stops after each task for human approval (constitution gate).
4. Suggested commit message: Conventional Commits (`docs(specs):`, `test(tenants):`, `docs(tenants):`, `refactor(tenants):`).

## Regression contract

After any in-ticket remediation:

- Existing tenants isolation/home smoke tests that already pass MUST still pass.
- No change to production hosting, DNS, secrets, or `STOREFRONT_BRAND_LOGO_URL` semantics required for remediations (URL may remain; branding migration deferred).
