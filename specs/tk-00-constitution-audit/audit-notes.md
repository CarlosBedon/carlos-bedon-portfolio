# Notas de auditoría TK-00 (hoja de evidencia)

**Fecha**: 2026-11-29
**Rama**: `feat_speckit_spec`
**Tareas**: T003 (superficies + grep) ✓; T004 (inventario de tests de aislamiento) ✓
**Pytest de línea base (T002)**: ver registro de sesión abajo

## Superficies en alcance

| Área                  | Rutas                                                                                                                                                                              |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Núcleo de tenant      | `commerce/tenants/models.py`, `managers.py`, `middleware.py`, `utils.py`, `access.py`, `admin.py`, `context_processors.py`, `apps.py`, `mixins.py`                                 |
| Tests de tenant       | `commerce/tenants/tests/*.py`                                                                                                                                                      |
| Plantillas de vitrina | `commerce/templates/pages/home.html`, `commerce/templates/partials/utility_*.html`, `store_hero.html`, `store_hero_nav.html`, `hero_carousel.html`, `commerce/templates/base.html` |
| CSS de vitrina        | `commerce/static/css/storefront.css`                                                                                                                                               |
| Settings / URLs       | `config/settings/base.py` (`STOREFRONT_BRAND_LOGO_URL`), `config/urls.py` (home `TemplateView`)                                                                                    |
| Estándares diferidos  | `commerce/apps/portfolio/` (solo mención de auditoría)                                                                                                                             |

## Evidencia de grep

### Principio I — TenantAwareModel / managers de consulta

- `TenantAwareModel` definido en `commerce/tenants/models.py` (abstracto). Subclase concreta en apps de producción: **ninguna aún** (solo el `Item` de test en `commerce/tenants/tests/conftest.py`).
- Los modelos de identidad `Store`, `StoreDomain`, `StoreMembership` heredan `models.Model` (esperado — identidad de tenant, no filas de negocio de la tienda).
- `.all_objects` aparece en `TenantAwareModel` y en **tests** (`test_tenants.py`, `test_managers.py`) más docs del manager. **Sin** llamadas en vistas/context processors de vitrina.
- No existen archivos `commerce/tenants/selectors.py` ni `services.py`.

### Principio II — Capas

- Home: `config/urls.py` → `TemplateView` → `pages/home.html` (delgado).
- Context processors: `current_store` / `storefront` solo exponen `request.store` y la URL del logo de settings — sin ORM complejo.
- Preliminar: **PASS / YAGNI** (no hay vistas gordas que extraer).

### Principio III — Branding

- Logo: `STOREFRONT_BRAND_LOGO_URL` en `config/settings/base.py`; inyectado vía `commerce/tenants/context_processors.py` → `brand_logo_url`.
- Carousel: URLs fijas de Unsplash en `commerce/templates/partials/hero_carousel.html` (3 slides).
- Preliminar: **GAP** (interino) — diferido por clarificación (sin schema en TK-00).

### Principio III — Responsive

- Menú de categorías: `commerce/templates/partials/store_hero_nav.html` usa `d-none d-md-flex` → oculto bajo Bootstrap `md` (~768px).
- La barra de utilidad también usa `d-none d-md-flex` en `commerce/templates/base.html` (columna central).
- Preliminar: **GAP** — solo documentar; sin arreglos de UI en TK-00.

### Quality gates — docstrings / tipos

- Varios helpers públicos tenían docstrings cortos en prosa sin secciones NumPy `Parameters` / `Returns` / `Raises` (`context_processors.py`, helpers de `middleware.py`, `access.py`, etc.).
- Preliminar: **GAP** — remediaciones en alcance limitadas a tenants + entrypoints de vitrina (US2). Tras T009–T014: PASS en esas superficies.

### Stack

- Auth: patrón Django `users.User` (no se observó Supabase Auth en la ruta de vitrina).
- Acceso a datos: ORM de Django vía managers/middleware de tenants.

## Registro de sesión

| Tarea     | Resultado                                                                                                                                                                                                                                                                  |
| --------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| T001      | PASS — todos los artefactos Speckit listados están bajo `specs/tk-00-constitution-audit/`                                                                                                                                                                                  |
| T002      | PASS — `docker compose -f docker-compose.local.yml run --rm django pytest commerce/tenants/tests commerce/apps/portfolio/tests.py -q` → **88 passed** (6 warnings de staticfiles)                                                                                          |
| T003      | PASS — hoja de evidencia creada                                                                                                                                                                                                                                            |
| T004      | PASS — inventario de tests de aislamiento + huecos de features actuales listados abajo                                                                                                                                                                                     |
| T017–T019 | PASS — se añadió `commerce/tenants/tests/test_storefront_isolation.py`; suite **92 passed**                                                                                                                                                                                |
| T020      | PASS — no hizo falta arreglo de producción; tests de aislamiento en verde (`4 passed` en `test_storefront_isolation.py`). El 404 de home con soft-delete, el contrato de managers sin filtro y el aislamiento host-vs-membresía ya se cumplen. Sin cambios de UI/branding. |
| T021      | PASS — `P-IV-isolation-tests` marcado PASS en `compliance-report.md`; el riesgo residual sigue listando `P-III-branding` y `P-III-responsive` diferidos. Conteos: 8 PASS / 2 GAP / 0 VIOLATION.                                                                            |
| T022      | PASS — índice reconciliado: no queda GAP/VIOLATION `in_scope`; tareas T009–T021 hechas; P-III sigue diferido.                                                                                                                                                              |
| T023      | PASS — quickstart en [validation-notes.md](./validation-notes.md): artefactos OK; contrato del informe OK; suite actual **92 passed**.                                                                                                                                     |
| T024      | PASS — vs `develop` (`dad1dc9`): cero diffs en `commerce/templates/`, `storefront.css` y migraciones; sin schema de branding. GAP P-III sigue documentado (`d-none d-md-flex`, `STOREFRONT_BRAND_LOGO_URL`). Suite **92 passed**.                                          |

## Inventario de tests de aislamiento (T004)

Cobertura solo de comportamiento de tenencia/vitrina **ya publicado**. Sin placeholders de catálogo/pagos/webhooks.

### `commerce/tenants/tests/test_tenants.py` (home / integración de host)

| Test                                         | Comportamiento cubierto                                      |
| -------------------------------------------- | ------------------------------------------------------------ |
| `test_registered_domain_resolves_the_store`  | Host → tienda en home; marcadores de chrome/carousel         |
| `test_unknown_domain_is_a_404`               | Host desconocido → 404                                       |
| `test_inactive_store_is_a_404`               | Tienda inactiva → 404 en home                                |
| `test_store_a_cannot_read_rows_from_store_b` | Aislamiento ORM entre tiendas vía sonda + `TenantAwareModel` |

### `commerce/tenants/tests/test_middleware.py`

| Test                                                 | Comportamiento cubierto                |
| ---------------------------------------------------- | -------------------------------------- |
| `test_host_with_port_resolves_the_active_store`      | Resolución host+puerto                 |
| `test_unknown_host_is_a_bare_404_and_clears_context` | Host desconocido + ContextVar limpiado |
| `test_inactive_store_is_a_404`                       | Inactiva vía middleware                |
| `test_deleted_store_is_a_404`                        | Tienda soft-deleted vía middleware     |
| `test_admin_is_reachable_without_a_store_domain`     | Admin exento del host de tenant        |

### `commerce/tenants/tests/test_managers.py`

| Test                                                     | Comportamiento cubierto                 |
| -------------------------------------------------------- | --------------------------------------- |
| `test_default_manager_is_empty_without_a_request_store`  | Sin tienda de request → `objects` vacío |
| `test_default_manager_returns_only_the_request_store`    | Lecturas acotadas                       |
| `test_save_uses_the_request_store_when_none_was_set`     | Asigna tienda al guardar                |
| `test_save_and_bulk_create_refuse_a_row_without_a_store` | Rechaza escrituras sin tienda           |
| `test_bulk_create_assigns_the_request_store`             | bulk_create asigna tienda               |

### `commerce/tenants/tests/test_access.py` (matriz membresía / comercio)

Cubre admin vs collaborator, membresía inactiva, tienda inactiva/borrada al gestionar/publicar, cruce de tienda por id, superuser/staff sin membresía, matriz de roles, `merchant_allows`, lista vacía para anónimo. **Fuerte** para aislamiento de membresía; no es un contrato HTML del home público.

### `commerce/tenants/tests/test_models.py`

Restricciones de tienda/dominio/membresía, soft-delete conserva filas relacionadas, delete lógico de queryset, hard-delete del collector en cascada. Soporta integridad de identidad del Principio I.

### `commerce/tenants/tests/test_mixins.py`

Vistas con rol: tienda ausente/inactiva/borrada 404, redirección a login, rol incorrecto 404, cruce de tienda 404, superuser sin membresía abierto, staff sin membresía 404.

### `commerce/tenants/tests/test_admin.py`

Registro en admin, soft-delete vía admin conserva dominios/membresías.

### `commerce/tenants/tests/test_context_processors.py`

`current_store` None sin atributo; las plantillas reciben `request.store`.

### `commerce/tenants/tests/test_domains.py`

`normalize_domain` acepta/rechaza.

### Relacionado (fuera del paquete tenants)

| Archivo                            | Nota                                                                    |
| ---------------------------------- | ----------------------------------------------------------------------- |
| `commerce/apps/portfolio/tests.py` | Humo del logo del home (`STOREFRONT_BRAND_LOGO_URL`); no es aislamiento |

## Huecos candidatos de features actuales (en alcance de US3 / RF-007a)

| ID  | Hueco                                                                                                                         | Por qué importa                                                                                                | Tarea de remediación sugerida                 |
| --- | ----------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | --------------------------------------------- |
| G1  | No había test de integración de **home** de que el dominio de una tienda **soft-deleted** devuelve 404                        | El middleware lo cubre (`test_deleted_store_is_a_404`); el home solo afirmaba inactiva, no borrada             | T017 — **cerrado**                            |
| G2  | No había test explícito de que la ruta vitrina/home no usa `.all_objects` para lecturas                                       | Principio I: managers sin filtro prohibidos en vitrina; antes solo implícito (sin llamadas + tests de manager) | T018 — **cerrado**                            |
| G3  | No había aserción a nivel home de que helpers de membresía/comercio no filtren la Tienda B al contexto público de la Tienda A | La matriz de acceso es fuerte; el home público solo usa `request.store` — riesgo bajo                          | T019 — **cerrado** con test host-vs-membresía |

**Fuera de alcance (no añadir en TK-00):** aislamiento de productos de catálogo, firma/idempotencia de webhooks de pago, checkout DRF, placeholders que fallen de dominios futuros.

**Diferido (no son huecos de test):** UI de nav móvil (P-III-responsive), branding en DB (P-III-branding). Docstrings NumPy de US2 ya remediados en entrypoints.
