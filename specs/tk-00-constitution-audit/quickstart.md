# Quickstart: Validate TK-00

## Prerequisites

- Repo at feature branch `tk-00-constitution-audit` (or equivalent) based on `develop`
- Python 3.14 env / Docker Compose as used by this Cookiecutter project
- Spec artifacts present under `specs/tk-00-constitution-audit/`

## 1. Spec & plan sanity

```bash
test -f specs/tk-00-constitution-audit/spec.md
test -f specs/tk-00-constitution-audit/plan.md
test -f specs/tk-00-constitution-audit/research.md
test -f specs/tk-00-constitution-audit/contracts/compliance-report.md
```

Expected: all commands exit 0.

## 2. Compliance report contract

After the report is filled (`compliance-report.md` in this feature dir):

- Confirm every minimum Rule ID from [contracts/compliance-report.md](./contracts/compliance-report.md) appears once.
- Confirm `P-III-branding` and `P-III-responsive` are not marked for in-ticket UI/schema work.
- Confirm residual-risk section lists deferred UI + branding.

## 3. Baseline tests (before remediations)

From project root (adjust for your local runner):

```bash
# Example local/docker pytest targeting tenants + home smoke
pytest commerce/tenants/tests commerce/apps/portfolio/tests.py -q
```

Expected: suite green before first code remediation.

## 4. After each in-ticket remediation

Re-run the same pytest selection (or the task’s listed node ids). Expected: still green.

If standards-only change: no behavior assertions required beyond existing tests still passing.

## 5. End-state checklist

- [ ] Filled compliance report committed (human) under this feature directory
- [ ] `tasks.md` maps every `in_scope` GAP/VIOLATION
- [ ] Isolation tests for current-feature gaps added and passing
- [ ] NumPy docstring/typing remediations limited to tenants + storefront entrypoints
- [ ] No storefront responsive UI diff; no branding migrations
- [ ] Residual risk section complete (SC-006)

## References

- [spec.md](./spec.md) — clarifications & FRs
- [data-model.md](./data-model.md) — finding/task entities
- [contracts/remediation-disposition.md](./contracts/remediation-disposition.md) — what may be fixed in TK-00
