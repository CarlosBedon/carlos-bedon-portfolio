# TK-00 Audit Notes (evidence worksheet)

**Date**: 2026-11-29
**Branch**: `feat_speckit_spec`
**Tasks**: T003 (surfaces + grep); T004 inventory deferred until next approved task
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

| Task | Result                                                                                                                                                                         |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| T001 | PASS — all listed Speckit artifacts present under `specs/tk-00-constitution-audit/`                                                                                            |
| T002 | PASS — `docker compose -f docker-compose.local.yml run --rm django pytest commerce/tenants/tests commerce/apps/portfolio/tests.py -q` → **88 passed** (6 staticfiles warnings) |
| T003 | PASS — this evidence worksheet created                                                                                                                                         |

## Candidate gaps for later tasks (preview; formalize in T004)

1. Explicit home test that soft-deleted store is 404 (middleware unit test exists: `test_deleted_store_is_a_404`; confirm home integration coverage).
2. Explicit assertion that storefront path never uses `.all_objects`.
3. NumPy docstring coverage on entrypoints (US2).
4. Mobile nav / branding — deferred residual risk only.
