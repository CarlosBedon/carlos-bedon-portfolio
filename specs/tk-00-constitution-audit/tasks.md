# Tasks: Constitution Compliance Audit (TK-00)

**Input**: Design documents from `/specs/tk-00-constitution-audit/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/, quickstart.md

**Tests**: Included where the spec requires isolation-test remediations (FR-007a / US3). No future-domain placeholder tests.

**Organization**: Tasks are grouped by user story. Constitution gate: implement **one task at a time**, run verification, stop for human approval, suggest a Conventional Commit message (do not `git commit`/`push`).

**Clarification locks**: No storefront UI/CSS/template responsive fixes; no branding/banner schema; standards fixes only on tenants + storefront entrypoints; isolation tests only for current features.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete sibling tasks)
- **[Story]**: US1 / US2 / US3
- Include exact file paths in descriptions

## Path Conventions

- Specs: `specs/tk-00-constitution-audit/`
- Code: `commerce/tenants/`, `commerce/templates/`, `config/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Confirm feature artifacts and green baseline before audit writes

- [x] T001 Verify Speckit feature artifacts exist per plan (`specs/tk-00-constitution-audit/spec.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/compliance-report.md`, `contracts/remediation-disposition.md`)
- [x] T002 Run baseline pytest for tenants + home smoke (`commerce/tenants/tests`, `commerce/apps/portfolio/tests.py`) and record pass/fail in the session notes before any remediation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Collect audit evidence that every user story will consume; no story report or remediation before this completes

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T003 Create evidence worksheet `specs/tk-00-constitution-audit/audit-notes.md` listing surfaces for Principle I–V and quality gates (paths under `commerce/tenants/`, `commerce/templates/partials/`, `commerce/static/css/storefront.css`, `config/settings/base.py`, `config/urls.py`) with grep notes for `TenantAwareModel`, `.all_objects`, selectors/services absence, `STOREFRONT_BRAND_LOGO_URL`, hard-coded carousel URLs, and `d-none d-md-flex` mobile menu
- [x] T004 Enumerate existing isolation tests by file in `specs/tk-00-constitution-audit/audit-notes.md` (`commerce/tenants/tests/test_tenants.py`, `test_access.py`, `test_managers.py`, `test_middleware.py`, `test_models.py`, related) and list candidate current-feature gaps (no catalog/payment placeholders)

**Checkpoint**: Foundation ready — US1 can author the compliance report from `audit-notes.md`

---

## Phase 3: User Story 1 - Produce constitution compliance map (Priority: P1) 🎯 MVP

**Goal**: Publish a filled compliance report mapping every required constitution rule to PASS/GAP/VIOLATION with dispositions

**Independent Test**: Open `specs/tk-00-constitution-audit/compliance-report.md` and verify all minimum Rule IDs from `contracts/compliance-report.md` appear once with status, surfaces, evidence, and disposition; branding + responsive are deferred

### Implementation for User Story 1

- [x] T005 [US1] Create `specs/tk-00-constitution-audit/compliance-report.md` with Metadata + Summary counts sections per `contracts/compliance-report.md`, defining each `ConstitutionRule` row using `data-model.md` `ConstitutionRule.id`, `ConstitutionRule.principle`, `ConstitutionRule.statement`, and `ConstitutionRule.applicable` for all minimum Rule IDs (`P-I-tenant-aware`, `P-I-query-managers`, `P-II-layering`, `P-III-branding`, `P-III-responsive`, `P-IV-isolation-tests`, `P-V-yagni`, `QG-docstrings`, `QG-pep8`, `STACK-orm-auth`)
- [x] T006 [US1] Fill the Findings table in `specs/tk-00-constitution-audit/compliance-report.md` for each rule using `data-model.md` `ComplianceFinding.rule_id`, `ComplianceFinding.status` (`PASS`|`GAP`|`VIOLATION`), `ComplianceFinding.surfaces`, `ComplianceFinding.evidence`, and `ComplianceFinding.disposition` (`in_scope`|`deferred`|`n/a`), sourced from `audit-notes.md` and `research.md`
- [x] T007 [US1] For every finding with `ComplianceFinding.disposition` = `deferred`, set `data-model.md` `ComplianceFinding.deferral_rationale` and `ComplianceFinding.residual_risk` in `specs/tk-00-constitution-audit/compliance-report.md` Residual risk section (must include Principle III branding + mobile/tablet UI; cite clarifications)
- [x] T008 [US1] Add Remediation index section to `specs/tk-00-constitution-audit/compliance-report.md` mapping each `in_scope` finding to planned task ids, using `data-model.md` `RemediationTask.id`, `RemediationTask.finding_ids`, `RemediationTask.kind` (`docs_report`|`test`|`standards`|`layering`|`other`), and `RemediationTask.in_ticket` = true only where `contracts/remediation-disposition.md` allows

**Checkpoint**: US1 MVP complete — report alone satisfies FR-001/FR-002/SC-001/SC-003 without code changes

**Suggested commit**: `docs(specs): add TK-00 constitution compliance report`

---

## Phase 4: User Story 2 - Apply safe in-scope remediations (Priority: P1)

**Goal**: Implement safe non-UI remediations for in-scope GAPs (standards on tenants + storefront entrypoints); update report rows when cleared

**Independent Test**: Diff limited to allowed modules; `QG-docstrings` / related findings updated; `pytest commerce/tenants/tests commerce/apps/portfolio/tests.py` still green; no template/CSS responsive or branding migration diffs

### Implementation for User Story 2

- [x] T009 [P] [US2] Bring public APIs in `commerce/tenants/middleware.py` to English NumPy docstrings (`Parameters`/`Returns`/`Raises` where applicable) and type annotations on public interfaces (`TenantResolutionMiddleware`, `_is_admin_request`, `_store_for_request`)
- [x] T010 [P] [US2] Bring public APIs in `commerce/tenants/utils.py` to NumPy docstrings + complete annotations on `normalize_domain`, `get_current_store`, `set_current_store`, `reset_current_store`
- [x] T011 [P] [US2] Bring public APIs in `commerce/tenants/managers.py` to NumPy docstrings + annotations on `assign_active_store`, `TenantQuerySet`, `TenantManager` public methods
- [x] T012 [P] [US2] Bring public APIs in `commerce/tenants/context_processors.py` to NumPy docstrings + annotations on `current_store` and `storefront`
- [x] T013 [US2] Bring public APIs in `commerce/tenants/access.py` to NumPy docstrings + annotations on exported helpers (`stores_for_member`, `get_store_for_member`, `active_membership`, `can_enter_merchant`, `merchant_allows`, `user_can_manage_store`, and related public callables)
- [x] T014 [US2] Bring public methods on tenant models in `commerce/tenants/models.py` (`Store`, `StoreDomain`, `StoreMembership`, `TenantAwareModel` public methods such as `delete`/`soft_delete`/`is_publishable`/`save`/`clean`) to NumPy docstring sections where missing, without schema changes
- [x] T015 [US2] If `audit-notes.md` / report marks `P-II-layering` as unjustified fat ORM in an entrypoint, extract the minimal selector/service into `commerce/tenants/selectors.py` or `commerce/tenants/services.py` per Principle II; otherwise document N/A in report and skip code (YAGNI) — do not create empty modules
- [x] T016 [US2] Update `specs/tk-00-constitution-audit/compliance-report.md` findings for `QG-docstrings` / `QG-pep8` / `P-II-layering` after standards work: set `ComplianceFinding.status` to `PASS` or remaining `GAP`, keep `ComplianceFinding.disposition` accurate, and refresh Remediation index (`RemediationTask.verification`, `RemediationTask.commit_suggestion`)

**Checkpoint**: Safe standards remediations done; UI/branding untouched

**Suggested commits** (per task or small group): `docs(tenants): add NumPy docstrings to middleware` / `docs(tenants): ...`

---

## Phase 5: User Story 3 - Isolation & storefront quality trust (Priority: P2)

**Goal**: Close isolation-test gaps for shipped behaviors; ensure responsive/branding residual risk remains explicit (no UI code)

**Independent Test**: New tests fail before implementation then pass; report `P-IV-isolation-tests` updated; `P-III-responsive` / `P-III-branding` remain deferred with residual risk; no changes under `commerce/templates/` or `commerce/static/css/storefront.css` for responsive fixes

### Tests for User Story 3 (required by FR-007a)

> Write tests first; confirm they fail for missing coverage; then implement only what is needed for current features.

- [x] T017 [P] [US3] Add isolation regression in `commerce/tenants/tests/test_tenants.py` (or new `commerce/tenants/tests/test_storefront_isolation.py`) asserting soft-deleted / non-publishable stores cannot serve home (extend beyond inactive-only if gap in `audit-notes.md`)
- [x] T018 [P] [US3] Add test proving storefront/home request path does not rely on `.all_objects` for tenant reads (probe or static/contract assertion documented in test module docstring) in `commerce/tenants/tests/test_storefront_isolation.py` or `test_managers.py`
- [x] T019 [US3] Add any remaining current-feature isolation gap called out in `audit-notes.md` for membership vs public home leakage (only if evidence shows a real gap); place tests in `commerce/tenants/tests/`; do **not** add catalog/payment/webhook skeletons

### Implementation for User Story 3

- [ ] T020 [US3] Implement only the production fixes required to make T017–T019 pass (if any); prefer test-only remediations when behavior already correct; **forbid** storefront responsive UI edits and branding schema
- [ ] T021 [US3] Update `specs/tk-00-constitution-audit/compliance-report.md` row `P-IV-isolation-tests` (`ComplianceFinding.status`, `ComplianceFinding.evidence`, `ComplianceFinding.disposition`) and confirm Residual risk still documents deferred `P-III-responsive` + `P-III-branding` with follow-up ticket slugs

**Checkpoint**: Isolation trust improved; deferred UI/branding risks explicit

**Suggested commit**: `test(tenants): close current-feature isolation gaps for TK-00`

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: End-state validation across stories

- [ ] T022 Reconcile Remediation index in `specs/tk-00-constitution-audit/compliance-report.md` so every `in_scope` GAP/VIOLATION maps to a completed or explicitly re-deferred task (`data-model.md` validation rules 2–4)
- [ ] T023 [P] Run `specs/tk-00-constitution-audit/quickstart.md` validation steps and attach command outcomes to the report Metadata or a short `specs/tk-00-constitution-audit/validation-notes.md`
- [ ] T024 Confirm zero diffs for forbidden surfaces (no responsive edits in `commerce/templates/partials/store_hero_nav.html` / `commerce/static/css/storefront.css` for mobile nav; no branding migrations) and note confirmation in `validation-notes.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Start immediately
- **Foundational (Phase 2)**: After Setup — **BLOCKS** all user stories
- **US1 (Phase 3)**: After Foundational — MVP report
- **US2 (Phase 4)**: After US1 report exists (needs `in_scope` findings); standards tasks T009–T012 may run in parallel after T008
- **US3 (Phase 5)**: After US1 (needs `P-IV` finding); can proceed in parallel with US2 if staffed, but prefer sequential for single-agent human gates
- **Polish (Phase 6)**: After desired US2/US3 remediations complete

### User Story Dependencies

- **US1 (P1)**: Foundational only — MVP
- **US2 (P1)**: Depends on US1 report dispositions
- **US3 (P2)**: Depends on US1 `P-IV` / residual-risk rows; tests may land without US2

### Within Each User Story

- US1: Metadata/rules → findings → residual risk → remediation index
- US2: Parallel module docstring tasks → access/models → optional layering → report update
- US3: Failing tests first → minimal fixes → report update

### Parallel Opportunities

- T009–T012 after US1 (different files)
- T017–T018 after US1 (different test modules/cases)
- T023 parallel with T022 only if different files

---

## Parallel Example: User Story 2

```bash
# After T008 (remediation index) is done:
Task: "NumPy docs/types in commerce/tenants/middleware.py"
Task: "NumPy docs/types in commerce/tenants/utils.py"
Task: "NumPy docs/types in commerce/tenants/managers.py"
Task: "NumPy docs/types in commerce/tenants/context_processors.py"
```

## Parallel Example: User Story 3

```bash
# After compliance report exists:
Task: "Soft-delete/publishability home isolation test"
Task: "Storefront path must not use all_objects test"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1–2
2. Complete Phase 3 (US1 compliance report)
3. **STOP** for human review — governance baseline delivered

### Incremental Delivery

1. US1 report → review
2. US2 standards remediations (one task / human gate) → review
3. US3 isolation tests → review
4. Polish / quickstart → ticket complete

### Single-agent constitution gate

After each task: summarize files + pytest results + suggested Conventional Commit; wait for explicit approval before the next task.

---

## Notes

- Do not implement storefront mobile hamburger or branding FileFields in any task
- Cite `data-model.md` field names when writing/updating report rows
- Agent must never `git commit` / `git push` / branch-switch per constitution
- Suggested commits are for the human only
