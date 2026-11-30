# Feature Specification: Constitution Compliance Audit (TK-00)

**Feature Branch**: `feat/tk-00-constitution-audit`

**Created**: 2026-11-29

**Status**: Clarified

**Input**: User description: "Ticket TK-00: Codebase Compliance Audit & Remediation against Project Constitution. Audit the existing codebase (multi-tenant models, middleware, admin, storefront views/templates, and existing tests) against all rules defined in `.specify/memory/constitution.md`, identify any violations or gaps, and prepare targeted remediations without breaking currently deployed functionality. Deliver a compliance report mapping each constitution rule to PASS/GAP/VIOLATION and group remediations into small atomic tasks in tasks.md."

## Clarifications

### Session 2026-11-29

- Q: For this ticket, should work stop after the compliance report and atomic task list, or also include implementing the safe in-scope remediations before TK-00 is considered done? → A: Option B — Audit + implement safe in-scope remediations in TK-00 (defer product-sized gaps)
- Q: If the audit finds storefront mobile/tablet gaps (for example missing category navigation on phones, or horizontal overflow), how far should TK-00 remediate those gaps? → A: Option A — Document only: mark responsive gaps in the report; no storefront UI fixes in TK-00
- Q: When the audit finds missing NumPy docstrings or type annotations on project-owned public APIs, how much of that should TK-00 fix in code? → A: Option B — Fix standards on tenants + storefront entrypoints only; defer the rest
- Q: If the audit finds missing cross-tenant isolation tests for behaviors that already exist (for example soft-delete publishability, membership roles, or unrestricted query misuse on the storefront path), should TK-00 add those tests now? → A: Option B — Add missing isolation tests for current features only; defer future-domain tests
- Q: Against Principle III (store branding and banners must live per store in durable store configuration, not temporary global settings), what should TK-00 do about the current settings-based logo and hard-coded carousel images? → A: Option A — Document Principle III as interim GAP; no branding/banner schema work in TK-00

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

### User Story 2 - Turn findings into atomic remediations and apply the safe ones (Priority: P1)

As a developer reviewing TK-00, I need remediation work broken into small, independently reviewable tasks and then implemented for safe in-scope findings so compliance improves in this ticket—without bundling unrelated or product-sized changes.

**Why this priority**: The constitution mandates ticket-scoped, human-gated, atomic delivery. A monolithic “fix everything” change would violate that workflow and raise regression risk on the deployed QA storefront.

**Independent Test**: Open `tasks.md` for this feature and confirm each remediation task is self-contained, maps to one or more report findings, states expected verification (including tests when applicable), and can be reviewed alone without requiring later tasks to compile or run.

**Acceptance Scenarios**:

1. **Given** the compliance report contains one or more GAP or VIOLATION findings that are in scope, **When** tasks are generated, **Then** each such finding maps to at least one task (or an explicit deferral with rationale).
2. **Given** a remediation task, **When** it is implemented in isolation, **Then** existing publishable-store home behavior and cross-tenant isolation guarantees that already pass remain green.
3. **Given** findings that would require large product work (e.g., full DB-backed branding or banner models), **When** tasks are written, **Then** they are explicitly deferred out of this ticket with residual-risk notes (no partial branding schema in TK-00).

---

### User Story 3 - Confirm isolation and storefront quality gates remain trustworthy (Priority: P2)

As the platform owner, I need confidence that tenant isolation tests and storefront responsiveness expectations from the constitution are either already covered or explicitly listed as gaps with a remediation path.

**Why this priority**: Isolation and mobile/tablet storefront quality are non-negotiable for a multi-tenant SaaS, but fixing every visual gap may be larger than TK-00; the audit must make coverage and residual risk clear.

**Independent Test**: From the report alone, a reviewer can answer: (a) which isolation behaviors are already proven by automated tests, (b) which isolation scenarios are missing, and (c) which storefront breakpoints/overflow/touch issues are PASS vs GAP.

**Acceptance Scenarios**:

1. **Given** existing automated tests for store resolution and cross-store data access, **When** the audit reviews Principle IV, **Then** each covered scenario is marked PASS with test references, each missing isolation scenario for current features is marked GAP and scheduled for in-ticket test remediations, and future-domain isolation tests (catalog/payments/webhooks) are deferred.
2. **Given** the current storefront chrome (utility bar, hero, logo, navigation), **When** responsiveness is audited for phone and tablet widths, **Then** the report records PASS or GAP for horizontal overflow and touch-friendly controls, and any UI remediations are deferred to a later ticket (documentation only in TK-00).
3. **Given** docstring, typing, and layering standards in the quality gates, **When** audited modules are reviewed, **Then** gaps are enumerated at module or public-API granularity; in-ticket code remediations for standards are limited to tenants and storefront entrypoints, with remaining modules deferred explicitly.

---

### Edge Cases

- Intentional platform-admin unrestricted query paths are PASS with a constraint note when clearly platform-scoped; the same paths on storefront/merchant surfaces are VIOLATION.
- Constitution rules for domains that do not exist yet (payments, catalog, checkout) are GAP / deferred out-of-scope—not VIOLATION—unless current code contradicts them.
- Remediations that risk breaking the deployed QA storefront must be deferred or limited to safe, test-proven changes with human approval.
- Third-party/cookiecutter boilerplate and auto-generated migrations are excluded from docstring/style VIOLATION scoring.
- Storefront mobile/tablet gaps are documented only in TK-00 (no UI code fixes); deferred UI work must appear as residual risk with a suggested follow-up ticket.
- Principle III branding/banners remain an interim GAP: settings-based logo and hard-coded carousel images are documented; no branding/banner schema work in TK-00.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The feature MUST produce a compliance report under `specs/tk-00-constitution-audit/` that maps every Core Principle (I–V) and every applicable Quality Gate / stack constraint from the constitution to a status of PASS, GAP, or VIOLATION.
- **FR-002**: Each report row MUST cite the constitution rule, the audited surface (models, middleware, admin, storefront views/templates, helpers, tests, or settings affecting those surfaces), evidence, and in-scope vs deferred remediation.
- **FR-003**: The audit MUST cover multi-tenant data isolation: tenant-scoped business models inherit the required tenant base type; default query paths use tenant-scoped managers; unrestricted query paths are absent from storefront (and any merchant) views.
- **FR-004**: The audit MUST cover layered architecture expectations: views/templates must not own complex read/write business workflows that belong in selectors/services once such logic exists; missing selector/service modules for currently thin storefront flows may be recorded as GAP only when complexity warrants them (YAGNI-aware).
- **FR-005**: The audit MUST cover storefront mobile and tablet responsiveness for the existing chrome (utility bar, hero carousel, floating logo, navigation), including phone and tablet widths, zero horizontal overflow, and touch-friendly controls.
- **FR-005a**: Storefront responsive findings MUST be documented as PASS/GAP/VIOLATION with deferred remediation disposition; TK-00 MUST NOT implement storefront UI/CSS/template fixes for mobile or tablet gaps.
- **FR-006**: The audit MUST cover code standards for project-owned public functions/methods/views/helpers: style compliance, type annotations on public interfaces, and English NumPy-style docstrings—excluding auto-generated migrations and third-party/boilerplate code.
- **FR-006a**: In-ticket remediations for docstring and typing standards MUST be limited to the `tenants` package and storefront entrypoints (middleware, context processors, helpers, and thin home/storefront views). Other project-owned modules MAY be reported as GAP and deferred.
- **FR-007**: The audit MUST cover automated isolation-test coverage for behaviors that exist today (host→store resolution, inactive/unknown host handling, cross-store row invisibility) and list missing isolation tests as GAP.
- **FR-007a**: TK-00 MUST add missing isolation tests for current features only. Tests for domains that do not exist yet (catalog, payments, webhooks) MUST be deferred and MUST NOT be added as failing placeholders.
- **FR-008**: In-scope remediations MUST be grouped into small atomic tasks in this feature’s `tasks.md`, each reviewable and committable independently, with human review gates respected.
- **FR-008a**: TK-00 MUST NOT stop at documentation alone: after the compliance report and `tasks.md` exist, safe in-scope remediations MUST be implemented under this ticket (human-gated, one task at a time). Product-sized gaps and all storefront UI responsive fixes remain deferred.
- **FR-009**: Remediations executed under this ticket MUST NOT break currently deployed publishable-store home/storefront behavior; risky or product-sized gaps (full branding schema, catalog, payments) MUST be deferred with explicit rationale rather than forced incomplete implementations.
- **FR-009a**: Principle III (per-store branding, announcements, social links, hero slides, color tokens) MUST be reported as an interim GAP for the current settings-based logo and hard-coded carousel images. TK-00 MUST NOT add branding/banner schema or migrate those assets into per-store durable configuration.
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
- **SC-006**: Residual risk for deferred items (branding-in-DB, all storefront mobile/tablet UI fixes, docstring/typing outside tenants+storefront entrypoints, future payment tests, etc.) is explicitly listed so the next product ticket does not inherit silent debt.

## Assumptions

- Audit scope is the existing multi-tenant platform and storefront surfaces (`tenants`, storefront templates/static CSS tied to home, related settings/context processors, admin usage patterns, and current tests)—not unimplemented catalog, checkout, or payment domains beyond classifying them as not-yet-applicable.
- Auto-generated migrations and third-party/cookiecutter boilerplate are excluded from docstring and style VIOLATION scoring; only project-owned commerce code is scored. Docstring/typing code fixes in TK-00 are limited to tenants + storefront entrypoints; portfolio and other modules are audit-and-defer for standards.
- Principle III is an interim GAP only in TK-00: document settings-based logo and hard-coded carousel images; no logo field, banner models, or branding migration in this ticket.
- Missing isolation tests for already-shipped behaviors are in-scope remediations; future-domain isolation tests are out of scope for TK-00 implementation.
- “Merchant panel” in Principle I is interpreted as any future or residual merchant UI; current architecture uses the platform admin—admin unrestricted queries may PASS when clearly platform-scoped.
- TK-00 delivery mode is audit plus implementation of safe in-scope remediations (not audit-only), excluding storefront UI/responsive template or CSS changes (those are document-and-defer only). Preferred in-ticket remediations: isolation correctness, layering, tests, docstrings/types, and similar non-UI hardening when safe, test-proven, and human-approved.
- Production hosting, apex DNS, secrets, and force-pushes remain out of scope for this ticket.
- Feature artifacts live under `specs/tk-00-constitution-audit/` as requested; planning (`plan.md`) and detailed `tasks.md` follow `/speckit.plan` and `/speckit.tasks` after this specification is accepted.
- Branch naming follows `feat/tk-00-constitution-audit` from `develop` when the human creates the branch; the agent does not perform git branch/commit/push operations.
