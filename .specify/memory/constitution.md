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

### IV. Tenant Isolation & Contract Testing (NON-NEGOTIABLE)

Every new feature MUST include automated `pytest` tests verifying cross-tenant isolation: data created under Store A must never be readable, modifiable, or leaking into Store B's storefront or API responses. Payment webhooks and state-changing actions require integration tests covering signature validation, idempotency, and failure states.

### V. Simplicity & Incremental Delivery (YAGNI)

Build skeleton structures and core domain models cleanly before introducing premature optimizations or complex client-side JavaScript. Favor database-driven configuration (e.g., explicit slide background themes set via merchant forms) over runtime heuristics.

## Technology Stack & Architecture Constraints

- **Backend**: Python, Django (Cookiecutter architecture), Django REST Framework (DRF), PostgreSQL (Supabase).
- **Async & Caching**: Celery + Redis for background tasks (notifications, async order processing).
- **Frontend**: Django Templates, Bootstrap 5, Bootstrap Icons, HTMX.
- **Domain Model Anchors**:
  - `users.User` (custom user model using `name` field instead of `first_name`/`last_name`).
  - `tenants.Store` (supports soft-delete via `deleted_at` and `is_publishable` check).
  - `tenants.StoreMembership` (roles: `admin`, `collaborator`).
  - `tenants.TenantAwareModel` (enforces `store` FK and `assign_active_store()` on `save()`).

## Development Workflow & Quality Gates

- **Spec-Driven Workflow**: No feature code is written before completing `/speckit.specify` (functional requirements) and `/speckit.plan` (models, endpoints, templates).
- **Database Migrations**: Every schema change must include clean migrations with explicit `UniqueConstraint` definitions scoped by `store` (e.g., unique `slug` per `store`, never globally unique across tenants).
- **Code Standards**: Follow PEP 8, type annotations on public interfaces, and Conventional Commits (`feat:`, `fix:`, `refactor:`, `test:`).

## Governance

This Constitution supersedes ad-hoc prompting practices and serves as the mandatory architectural guardrail for AI-assisted code generation in Cursor. Any deviation from Principle I (Multi-Tenant Isolation) or Principle II (Service-Layer Architecture) requires an explicit documented amendment here before implementation.

**Version**: 1.0.0 | **Ratified**: 2026-11-29 | **Last Amended**: 2026-11-29
