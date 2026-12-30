# Commerce Multi-Tenant SaaS Constitution

## Core Principles

### I. Strict Multi-Tenant Data Isolation (NON-NEGOTIABLE)

Every business model belonging to a specific store (catalog, orders, branding, banners, payments) MUST inherit from `commerce.tenants.models.TenantAwareModel`. Direct inheritance from `django.db.models.Model` is strictly forbidden for tenant-scoped data. Default queries MUST rely on `TenantManager` (`Model.objects`) to guarantee automatic filtering by the active request store. Use of `.all_objects` is prohibited in storefront views and merchant panels, restricted exclusively to platform-level admin operations and unauthenticated payment webhooks.

### II. Service-Layer, Selectors & Thin Views Architecture

Follow a pragmatic layered structure (inspired by the HackSoft Django Styleguide) adapted to the complexity of each feature:

- **Models (`models.py`)**: Schema, constraints, intrinsic validation, custom managers/querysets, and simple properties depending only on the model's own state.
- **Selectors (`selectors.py`)**: Complex read queries, filtering, and queryset optimizations (`select_related`, `prefetch_related`) without side effects.
- **Services (`services.py`)**: Write operations, state transitions, `@transaction.atomic` workflows, and external API integrations (payment gateways, storage), kept decoupled from HTTP `request`/`response` objects.
- **Views & APIs (`views.py` / `ViewSets` / `APIView`)**: Thin HTTP layer handling auth/permissions, input validation, calling selectors or services, and returning responses. Client-facing checkout flows use DRF `ViewSets` with `@action`; payment webhooks use standalone `APIView` classes with signature-verification permissions; public storefronts use Django Templates, Bootstrap 5, and HTMX.

### III. Tenant Branding & Visual Decoupling

Store visual identity (logos in light/dark variants, top utility bar announcements, social links, hero carousel slides with per-slide background theme `dark`/`light`, and color tokens) MUST be stored per `Store` in the database and injected via context processors and CSS variables. Corporate logos MUST remain decoupled from promotional banner images so merchants can update campaigns independently.

- **Mobile & Tablet Responsiveness (Bootstrap 5)**: All rendered HTML views and storefront templates MUST be responsive for mobile phones and tablets using Bootstrap 5 grid breakpoints, responsive utilities, and `.table-responsive` containers where applicable, with zero horizontal overflow and touch-friendly interactive controls.

### IV. Tenant Isolation & Contract Testing (NON-NEGOTIABLE)

Every new feature MUST include automated `pytest` tests verifying cross-tenant isolation: data created under Store A must never be readable, modifiable, or leaking into Store B's storefront or API responses. Payment webhooks and state-changing actions require integration tests covering signature validation, idempotency, and failure states.

### V. Simplicity & Incremental Delivery (YAGNI)

Build skeleton structures and core domain models cleanly before introducing premature optimizations or complex client-side JavaScript. Favor database-driven configuration (e.g., explicit slide background themes set via merchant forms) over runtime heuristics.

## Technology Stack & Architecture Constraints

- **Backend & Database**: Python, Django (Cookiecutter architecture), Django REST Framework (DRF), and PostgreSQL hosted on Supabase. All database queries and migrations MUST go strictly through Django's ORM (never bypass `TenantAwareModel` using direct Supabase REST/client calls).
- **Authentication & Media Storage**: Authentication is handled natively via Django (`users.User`), not Supabase Auth. Static/media assets (product images, logos, banners) use S3-compatible storage (Supabase Storage via `django-storages`) rather than ephemeral local disk storage in production.
- **Async & Caching**: Celery + Redis for background tasks (notifications, async order processing).
- **Frontend**: Django Templates, Bootstrap 5, Bootstrap Icons, HTMX.
- **Domain Model Anchors**:
  - `users.User` (custom user model using `name` field instead of `first_name`/`last_name`).
  - `tenants.Store` (supports soft-delete via `deleted_at` and `is_publishable` check).
  - `tenants.StoreMembership` (roles: `admin`, `collaborator`).
  - `tenants.TenantAwareModel` (enforces `store` FK and `assign_active_store()` on `save()`).

## Development Workflow & Quality Gates

- **Spec-Driven Workflow**: No feature code is written before completing `/speckit.specify` (functional requirements) and `/speckit.plan` (models, endpoints, templates).
- **Ticket-Scoped Incremental Delivery**: Work strictly one ticket at a time (`specs/<ticket-id>-<slug>/`). Never refactor or modify existing modules outside the active ticket's scope without explicit prior approval.
- **Human-in-the-Loop Code & Test Gate (NON-NEGOTIABLE)**:
  - During `/speckit.implement`, implement at most ONE logical task or milestone at a time, including its corresponding `pytest` tests, and **STOP** for human review.
  - Present a concise summary of modified files and test execution results, then wait for explicit user approval before proceeding to the next task or marking tasks complete.
- **Zero Autonomous Git Operations & Commit Suggestions (NON-NEGOTIABLE)**:
  - The AI agent MUST NEVER execute `git commit`, `git push`, `git reset`, or branch-switching commands. All commits are executed manually by the human developer after reviewing the diff and passing tests.
  - Because the repository follows atomic commits aligned with `tasks.md` milestones (keeping each commit self-contained with passing migrations and tests), every time the agent stops for human review after completing a task, it MUST suggest a ready-to-copy Conventional Commit message using the format `<type>(<scope>): <imperative description>` (e.g., `feat(models): ...`, `feat(services): ...`, `feat(views): ...`, `refactor(selectors): ...`, `test(tenants): ...`, `docs(specs): ...`).
- **Database Migrations**: Every schema change must include clean migrations with explicit `UniqueConstraint` definitions scoped by `store` (e.g., unique `slug` per `store`, never globally unique across tenants).
- **Code Standards & Documentation**: Follow PEP 8 and type annotations on public interfaces. Every function, method, service, selector, and view MUST include a clear docstring written in English following the NumPy docstring style (`Parameters`, `Returns`, `Raises` when applicable).
- **Branching Strategy (`develop` -> `main`)**: `develop` is the primary integration branch. Every ticket or feature branch MUST be created from `develop` (e.g., `feat/<ticket-id>-<slug>`) and merged back into `develop` first. Direct commits or merges to `main` from feature branches are forbidden; `main` only receives tested, release-ready merges from `develop`.

## Governance

This Constitution supersedes ad-hoc prompting practices and serves as the mandatory architectural guardrail for AI-assisted code generation in Cursor. Any deviation from Principle I (Multi-Tenant Isolation) or Principle II (Service-Layer, Selectors & Thin Views Architecture) requires an explicit documented amendment here before implementation.

**Version**: 1.0.0 | **Ratified**: 2026-11-29 | **Last Amended**: 2026-11-29
