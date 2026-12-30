# TK-00 Audit Notes (evidence worksheet)

**Date**: 2026-11-29
**Branch**: `feat_speckit_spec`
**Tasks**: T003 (surfaces + grep) ✓; T004 (isolation test inventory) ✓
**Baseline pytest (T002)**: see Session log below

## Surfaces in scope

| Area                 | Paths                                                                                                                                                                              |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tenant core          | `commerce/tenants/models.py`, `managers.py`, `middleware.py`, `utils.py`, `access.py`, `admin.py`, `context_processors.py`, `apps.py`, `mixins.py`                                 |
| Tenant tests         | `commerce/tenants/tests/*.py`                                                                                                                                                      |
| Storefront templates | `commerce/templates/pages/home.html`, `commerce/templates/partials/utility_*.html`, `store_hero.html`, `store_hero_nav.html`, `hero_carousel.html`, `commerce/templates/base.html` |
| Storefront CSS       | `commerce/static/css/storefront.css`                                                                                                                                               |
| Settings / URLs      | `config/settings/base.py` (`STOREFRONT_BRAND_LOGO_URL`), `config/urls.py` (home `TemplateView`)                                                                                    |
| Deferred standards   | `commerce/apps/portfolio/` (audit mention only)                                                                                                                                    |

## Grep evidence

### Principle I — TenantAwareModel / query managers

- `TenantAwareModel` defined in `commerce/tenants/models.py` (abstract). Concrete subclass in production apps: **none yet** (only test `Item` in `commerce/tenants/tests/conftest.py`).
- Identity models `Store`, `StoreDomain`, `StoreMembership` inherit `models.Model` (expected — tenant identity, not store-owned business rows).
- `.all_objects` appears on `TenantAwareModel` and in **tests** (`test_tenants.py`, `test_managers.py`) plus manager docs. **No** storefront view/context processor call sites.
- No `commerce/tenants/selectors.py` or `services.py` files present.

### Principle II — Layering

- Home: `config/urls.py` → `TemplateView` → `pages/home.html` (thin).
- Context processors: `current_store` / `storefront` only expose `request.store` and settings logo URL — no complex ORM.
- Preliminary: **PASS / YAGNI** (no fat views to extract).

### Principle III — Branding

- Logo: `STOREFRONT_BRAND_LOGO_URL` in `config/settings/base.py`; injected via `commerce/tenants/context_processors.py` → `brand_logo_url`.
- Carousel: hard-coded Unsplash URLs in `commerce/templates/partials/hero_carousel.html` (3 slides).
- Preliminary: **GAP** (interim) — deferred per clarification (no schema in TK-00).

### Principle III — Responsive

- Category menu: `commerce/templates/partials/store_hero_nav.html` uses `d-none d-md-flex` → hidden below Bootstrap `md` (~768px).
- Utility bar also uses `d-none d-md-flex` in `commerce/templates/base.html` (center column).
- Preliminary: **GAP** — document only; no UI fixes in TK-00.

### Quality gates — docstrings / types

- Several public helpers have short prose docstrings without NumPy `Parameters` / `Returns` / `Raises` sections (`context_processors.py`, parts of `middleware.py` helpers, `access.py`, etc.).
- Preliminary: **GAP** — in-scope remediations limited to tenants + storefront entrypoints (US2).

### Stack

- Auth: Django `users.User` pattern (no Supabase Auth in storefront path observed).
- Data access: Django ORM via tenants managers/middleware.

## Session log

| Task      | Result                                                                                                                                                                                                                           |
| --------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| T001      | PASS — all listed Speckit artifacts present under `specs/tk-00-constitution-audit/`                                                                                                                                              |
| T002      | PASS — `docker compose -f docker-compose.local.yml run --rm django pytest commerce/tenants/tests commerce/apps/portfolio/tests.py -q` → **88 passed** (6 staticfiles warnings)                                                   |
| T003      | PASS — this evidence worksheet created                                                                                                                                                                                           |
| T004      | PASS — isolation test inventory + current-feature gaps listed below                                                                                                                                                              |
| T017–T019 | PASS — `commerce/tenants/tests/test_storefront_isolation.py` added; suite **92 passed**                                                                                                                                          |
| T020      | PASS — no production fix required; isolation tests green (`4 passed` on `test_storefront_isolation.py`). Soft-delete home 404, unscoped-manager contract, and host-vs-membership isolation already hold. No UI/branding changes. |
| T021      | PASS — `P-IV-isolation-tests` marked PASS in `compliance-report.md`; residual risk still lists deferred `P-III-branding` and `P-III-responsive`. Counts: 8 PASS / 2 GAP / 0 VIOLATION.                                           |

## Isolation test inventory (T004)

Coverage for **shipped** tenancy/storefront behavior only. No catalog/payment/webhook placeholders.

### `commerce/tenants/tests/test_tenants.py` (home / host integration)

| Test                                         | Behavior covered                                         |
| -------------------------------------------- | -------------------------------------------------------- |
| `test_registered_domain_resolves_the_store`  | Host → store on home; chrome/carousel markers            |
| `test_unknown_domain_is_a_404`               | Unknown host → 404                                       |
| `test_inactive_store_is_a_404`               | Inactive store → 404 on home                             |
| `test_store_a_cannot_read_rows_from_store_b` | Cross-store ORM isolation via probe + `TenantAwareModel` |

### `commerce/tenants/tests/test_middleware.py`

| Test                                                 | Behavior covered                  |
| ---------------------------------------------------- | --------------------------------- |
| `test_host_with_port_resolves_the_active_store`      | Host+port resolution              |
| `test_unknown_host_is_a_bare_404_and_clears_context` | Unknown host + ContextVar cleared |
| `test_inactive_store_is_a_404`                       | Inactive via middleware           |
| `test_deleted_store_is_a_404`                        | Soft-deleted store via middleware |
| `test_admin_is_reachable_without_a_store_domain`     | Admin exempt from tenant host     |

### `commerce/tenants/tests/test_managers.py`

| Test                                                     | Behavior covered                   |
| -------------------------------------------------------- | ---------------------------------- |
| `test_default_manager_is_empty_without_a_request_store`  | No request store → empty `objects` |
| `test_default_manager_returns_only_the_request_store`    | Scoped reads                       |
| `test_save_uses_the_request_store_when_none_was_set`     | Auto-assign store on save          |
| `test_save_and_bulk_create_refuse_a_row_without_a_store` | Refuse unscoped writes             |
| `test_bulk_create_assigns_the_request_store`             | bulk_create assigns store          |

### `commerce/tenants/tests/test_access.py` (membership / merchant matrix)

Covers admin vs collaborator, inactive membership, inactive/deleted store manage/publish, cross-store by id, superuser/staff without membership, role matrix, `merchant_allows`, anonymous empty store list. **Strong** for membership isolation; not a public-home HTML contract.

### `commerce/tenants/tests/test_models.py`

Store/domain/membership constraints, soft-delete keeps related rows, queryset logical delete, collector hard-delete cascades. Supports Principle I identity integrity.

### `commerce/tenants/tests/test_mixins.py`

Role-gated views: missing/inactive/deleted store 404, login redirect, wrong role 404, cross-store 404, superuser-without-membership open, staff-without-membership 404.

### `commerce/tenants/tests/test_admin.py`

Admin registration, soft-delete via admin keeps domains/memberships.

### `commerce/tenants/tests/test_context_processors.py`

`current_store` None without attribute; templates receive `request.store`.

### `commerce/tenants/tests/test_domains.py`

`normalize_domain` accept/reject.

### Related (outside tenants package)

| File                               | Note                                                         |
| ---------------------------------- | ------------------------------------------------------------ |
| `commerce/apps/portfolio/tests.py` | Home logo smoke (`STOREFRONT_BRAND_LOGO_URL`); not isolation |

## Candidate current-feature gaps (in-scope for US3 / FR-007a)

| ID  | Gap                                                                                                          | Why it matters                                                                                                         | Suggested remediation task       |
| --- | ------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------- | -------------------------------- |
| G1  | No **home** integration test that a **soft-deleted** store’s domain returns 404                              | Middleware covers it (`test_deleted_store_is_a_404`); home path only asserts inactive, not deleted                     | T017                             |
| G2  | No explicit test that storefront/home path does not use `.all_objects` for reads                             | Principle I: unrestricted managers banned on storefront; today only implicit (no call sites + manager tests)           | T018                             |
| G3  | No home-level assert that membership/merchant helpers cannot leak Store B into Store A’s public home context | Access matrix is strong; public home only uses `request.store` — low risk; add only if audit wants belt-and-suspenders | T019 (optional if evidence weak) |

**Out of scope (do not add in TK-00):** catalog product isolation, payment webhook signature/idempotency, DRF checkout, failing placeholders for future domains.

**Deferred (not test gaps):** mobile nav UI (P-III-responsive), DB branding (P-III-branding), NumPy docs (US2 / `QG-docstrings`).
