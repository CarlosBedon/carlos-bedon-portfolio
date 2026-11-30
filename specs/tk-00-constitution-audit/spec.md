# Feature Specification: Constitution Compliance Audit (TK-00)

**Feature Branch**: `feat/tk-00-constitution-audit`

**Created**: 2026-11-29

**Status**: Draft

**Input**: User description: "Ticket TK-00: Codebase Compliance Audit & Remediation against Project Constitution. Audit the existing codebase (multi-tenant models, middleware, admin, storefront views/templates, and existing tests) against all rules defined in `.specify/memory/constitution.md`, identify any violations or gaps, and prepare targeted remediations without breaking currently deployed functionality. Deliver a compliance report mapping each constitution rule to PASS/GAP/VIOLATION and group remediations into small atomic tasks in tasks.md."

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Produce a constitution compliance map (Priority: P1)

As the platform owner, I need a single compliance report that maps every rule in the project constitution to the current codebase so I can see what already complies, what is missing, and what actively violates the rules—before any further product features are built.

**Why this priority**: Without a shared baseline, later tickets risk compounding isolation, architecture, and quality debt. Governance must be visible before remediating or shipping catalog work.

**Independent Test**: Reviewers can open the compliance report under `specs/tk-00-constitution-audit/` and verify every constitution principle and quality gate appears with a status of PASS, GAP, or VIOLATION and a pointer to the audited areas/files.

**Acceptance Scenarios**:

1. **Given** the ratified constitution, **When** the audit is completed, **Then** the report lists each constitution rule (Principles I–V, stack constraints that affect existing code, and Development Workflow & Quality Gates relevant to the current codebase) with exactly one status: PASS, GAP, or VIOLATION.
2. **Given** a finding marked VIOLATION or GAP, **When** a reviewer reads that row, **Then** they see the affected areas/files, a short evidence note, and whether remediation is in scope for TK-00 or deferred.
3. **Given** production/QA storefront behavior that must stay up, **When** the report proposes remediations, **Then** none of the in-scope remediations require changing live hosting, DNS, or production secrets as part of this ticket.

---

### User Story 2 - Turn findings into atomic remediation tasks (Priority: P1)

As a developer reviewing TK-00, I need remediation work broken into small, independently reviewable tasks so each fix can be approved, tested, and committed without bundling unrelated changes.

**Why this priority**: The constitution mandates ticket-scoped, human-gated, atomic delivery. A monolithic “fix everything” change would violate that workflow and raise regression risk on the deployed QA storefront.

**Independent Test**: Open `tasks.md` for this feature and confirm each remediation task is self-contained, maps to one or more report findings, states expected verification (including tests when applicable), and can be reviewed alone without requiring later tasks to compile or run.

**Acceptance Scenarios**:

1. **Given** the compliance report contains one or more GAP or VIOLATION findings that are in scope, **When** tasks are generated, **Then** each such finding maps to at least one task (or an explicit deferral with rationale).
2. **Given** a remediation task, **When** it is implemented in isolation, **Then** existing publishable-store home behavior and cross-tenant isolation guarantees that already pass remain green.
3. **Given** findings that would require large product work (e.g., full DB-backed branding), **When** tasks are written, **Then** they are either split into a bounded TK-00 slice or explicitly deferred out of this ticket.

---

### User Story 3 - Confirm isolation and storefront quality gates remain trustworthy (Priority: P2)

As the platform owner, I need confidence that tenant isolation tests and storefront responsiveness expectations from the constitution are either already covered or explicitly listed as gaps with a remediation path.

**Why this priority**: Isolation and mobile/tablet storefront quality are non-negotiable for a multi-tenant SaaS, but fixing every visual gap may be larger than TK-00; the audit must make coverage and residual risk clear.

**Independent Test**: From the report alone, a reviewer can answer: (a) which isolation behaviors are already proven by automated tests, (b) which isolation scenarios are missing, and (c) which storefront breakpoints/overflow/touch issues are PASS vs GAP.

**Acceptance Scenarios**:

1. **Given** existing automated tests for store resolution and cross-store data access, **When** the audit reviews Principle IV, **Then** each covered scenario is marked PASS with test references, and each missing isolation scenario relevant to current features is marked GAP.
2. **Given** the current storefront chrome (utility bar, hero, logo, navigation), **When** responsiveness is audited for phone and tablet widths, **Then** the report records PASS or GAP for horizontal overflow and touch-friendly controls, without requiring a full visual redesign in TK-00 unless a clear violation blocks usability.
3. **Given** docstring, typing, and layering standards in the quality gates, **When** audited modules are reviewed, **Then** gaps are enumerated at module or public-API granularity suitable for atomic remediation tasks—not a vague “improve docs everywhere” item.

---

### Edge Cases

- How are intentional platform-admin or webhook uses of unrestricted query paths classified (PASS with constraint note vs VIOLATION)?
- What if a constitution rule targets future domains (payments, catalog, DRF checkout) that do not exist yet—GAP (not yet applicable) vs out of scope?
- What if a remediation would improve compliance but risk breaking the deployed QA storefront—must it be deferred or shipped behind a safe, test-proven change?
- How are third-party/cookiecutter boilerplate and auto-generated migrations treated for docstring and style gates?
- What if Principle III branding-in-database conflicts with the temporary settings-based logo already in production use—bounded interim GAP vs mandatory full migration in TK-00?

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The feature MUST produce a compliance report under `specs/tk-00-constitution-audit/` that maps every Core Principle (I–V) and every applicable Quality Gate / stack constraint from the constitution to a status of PASS, GAP, or VIOLATION.
- **FR-002**: Each report row MUST cite the constitution rule, the audited surface (models, middleware, admin, storefront views/templates, helpers, tests, or settings affecting those surfaces), evidence, and in-scope vs deferred remediation.
- **FR-003**: The audit MUST cover multi-tenant data isolation: tenant-scoped business models inherit the required tenant base type; default query paths use tenant-scoped managers; unrestricted query paths are absent from storefront (and any merchant) views.
- **FR-004**: The audit MUST cover layered architecture expectations: views/templates must not own complex read/write business workflows that belong in selectors/services once such logic exists; missing selector/service modules for currently thin storefront flows may be recorded as GAP only when complexity warrants them (YAGNI-aware).
- **FR-005**: The audit MUST cover storefront mobile and tablet responsiveness for the existing chrome (utility bar, hero carousel, floating logo, navigation), including phone and tablet widths, zero horizontal overflow, and touch-friendly controls.
- **FR-006**: The audit MUST cover code standards for project-owned public functions/methods/views/helpers: style compliance, type annotations on public interfaces, and English NumPy-style docstrings—excluding auto-generated migrations and third-party/boilerplate code.
- **FR-007**: The audit MUST cover automated isolation-test coverage for behaviors that exist today (host→store resolution, inactive/unknown host handling, cross-store row invisibility) and list missing isolation tests as GAP.
- **FR-008**: In-scope remediations MUST be grouped into small atomic tasks in this feature’s `tasks.md`, each reviewable and committable independently, with human review gates respected.
- **FR-009**: Remediations executed under this ticket MUST NOT break currently deployed publishable-store home/storefront behavior; risky or product-sized gaps (full branding schema, catalog, payments) MUST be deferred with explicit rationale rather than forced incomplete implementations.
- **FR-010**: Findings that are “not yet applicable” because the domain feature does not exist (e.g., payment webhook tests, catalog models) MUST be labeled GAP or deferred out-of-scope—not VIOLATION—unless current code actively contradicts the rule.
- **FR-011**: The compliance report and task list MUST be sufficient for a reviewer to approve starting remediations without re-deriving the audit from scratch.

### Key Entities

- **Constitution Rule**: A numbered principle or quality gate from the project constitution used as the audit unit.
- **Compliance Finding**: The audit result for one rule—status (PASS / GAP / VIOLATION), evidence, affected surfaces, severity/priority, and remediation disposition (in-scope / deferred).
- **Remediation Task**: An atomic, independently verifiable fix derived from one or more findings, recorded in `tasks.md` with verification expectations.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: 100% of constitution Core Principles (I–V) appear in the compliance report with a single status and evidence note.
- **SC-002**: 100% of in-scope GAP and VIOLATION findings either map to at least one atomic task in `tasks.md` or carry an explicit deferral rationale visible in the report.
- **SC-003**: A reviewer can complete a primary pass/fail reading of the compliance report (all rules and dispositions) in under 15 minutes.
- **SC-004**: After any in-scope remediation from this ticket is applied and reviewed, existing automated isolation and storefront smoke checks that already pass continue to pass (zero regressions on those suites for the changed areas).
- **SC-005**: At least 90% of remediation tasks are sized so a human can review the diff and verification notes in a single review sitting (no “fix all standards project-wide” mega-tasks).
- **SC-006**: Residual risk for deferred items (branding-in-DB, mobile nav completeness, future payment tests, etc.) is explicitly listed so the next product ticket does not inherit silent debt.

## Assumptions

- Audit scope is the existing multi-tenant platform and storefront surfaces (`tenants`, storefront templates/static CSS tied to home, related settings/context processors, admin usage patterns, and current tests)—not unimplemented catalog, checkout, or payment domains beyond classifying them as not-yet-applicable.
- Auto-generated migrations and third-party/cookiecutter boilerplate are excluded from docstring and style VIOLATION scoring; only project-owned commerce code is scored.
- Temporary settings-based brand logo is acceptable as a documented interim GAP against Principle III (DB-backed branding), not an automatic mandatory full branding migration inside TK-00.
- “Merchant panel” in Principle I is interpreted as any future or residual merchant UI; current architecture uses the platform admin—admin unrestricted queries may PASS when clearly platform-scoped.
- Remediations that only improve docs/types/selectors without behavior change are preferred in TK-00; behavior changes require tests and human approval per constitution workflow.
- Production hosting, apex DNS, secrets, and force-pushes remain out of scope for this ticket.
- Feature artifacts live under `specs/tk-00-constitution-audit/` as requested; planning (`plan.md`) and detailed `tasks.md` follow `/speckit.plan` and `/speckit.tasks` after this specification is accepted.
- Branch naming follows `feat/tk-00-constitution-audit` from `develop` when the human creates the branch; the agent does not perform git branch/commit/push operations.
