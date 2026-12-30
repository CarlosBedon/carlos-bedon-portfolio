# Notas de validación TK-00 (T023)

**Fecha**: 2026-12-29
**Rama**: `feat_speckit_spec`
**HEAD al validar**: `8bef9ef` (`docs(specs): translate TK-00 artifacts to Spanish and reconcile remediation index`)
**Guía**: [quickstart.md](./quickstart.md)

Resultado global de T023: **PASS**. T024 (confirmación formal de superficies prohibidas) queda pendiente.

## 1. Sanidad de spec y plan

Comandos `test -f` sobre:

- `specs/tk-00-constitution-audit/spec.md`
- `plan.md`
- `research.md`
- `contracts/compliance-report.md`
- y, por T001, también `data-model.md`, `quickstart.md`, `contracts/remediation-disposition.md`

Resultado: **PASS** — todos existen (`ARTIFACTS_OK`).

## 2. Contrato del informe de cumplimiento

| Chequeo                                                                                        | Resultado                                                                                                                                                                                     |
| ---------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Los 10 Rule IDs mínimos aparecen una vez en la tabla de hallazgos                              | **PASS** — `P-I-tenant-aware`, `P-I-query-managers`, `P-II-layering`, `P-III-branding`, `P-III-responsive`, `P-IV-isolation-tests`, `P-V-yagni`, `QG-docstrings`, `QG-pep8`, `STACK-orm-auth` |
| Estados                                                                                        | **PASS** — 8 PASS / 2 GAP / 0 VIOLATION                                                                                                                                                       |
| `P-III-branding` y `P-III-responsive` no están marcados para trabajo de UI/schema en el ticket | **PASS** — ambos `GAP` + disposición `deferred`; índice `in_ticket` = `false`                                                                                                                 |
| Riesgo residual lista UI + branding diferidos                                                  | **PASS** — filas `P-III-branding` y `P-III-responsive` con `deferral_rationale` y `residual_risk`                                                                                             |

## 3. Tests de línea base (histórico, antes de remediaciones)

T002 registró **88 passed** con:

```bash
docker compose -f docker-compose.local.yml run --rm django pytest commerce/tenants/tests commerce/apps/portfolio/tests.py -q
```

Esa foto se tomó **antes** de las remediaciones de código. No se reescribe.

## 4. Tras las remediaciones del ticket

Re-corrida actual (T023):

```bash
docker compose -f docker-compose.local.yml run --rm --no-deps django pytest commerce/tenants/tests commerce/apps/portfolio/tests.py -q
```

Resultado: **PASS** — **92 passed**, 9 warnings de `staticfiles` (directorio ausente en el contenedor; no fallan tests). El aumento 88 → 92 corresponde a los cuatro tests de `commerce/tenants/tests/test_storefront_isolation.py`.

## 5. Checklist de estado final

| Ítem                                                                    | Resultado                                                                                                                                     |
| ----------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Informe de cumplimiento rellenado                                       | **PASS** — `compliance-report.md` presente; commit humano de T022 ya está en `8bef9ef`                                                        |
| `tasks.md` mapea cada GAP/VIOLATION `in_scope`                          | **PASS** — no queda GAP/VIOLATION `in_scope`; los que lo estuvieron (`QG-docstrings`, `P-IV-isolation-tests`) mapean a T009–T021, todas `[x]` |
| Tests de aislamiento de huecos de features actuales añadidos y en verde | **PASS** — `test_storefront_isolation.py`; suite 92 passed                                                                                    |
| Remediaciones NumPy/tipado limitadas a tenants + entrypoints de vitrina | **PASS** — commits de código del ticket: `9ec3b75`, `28ca4ef` (docs en `commerce/tenants/**`) y `0dc889e` (tests). Sin barrido de portfolio   |
| Sin diff de UI responsive de vitrina; sin migraciones de branding       | **observado en T023**, confirmación formal = **T024**                                                                                         |
| Sección de riesgo residual completa (CE-006)                            | **PASS** — branding + nav móvil/tablet + cortes residuales de docstrings de portfolio y tests futuros de catálogo/pagos                       |

## Observación provisional para T024

Al correr T023, `git diff HEAD` no mostró cambios en `commerce/templates/partials/store_hero_nav.html`, `commerce/static/css/storefront.css` ni `**/migrations/**`. El GAP de nav móvil sigue visible: `d-none d-md-flex` en `store_hero_nav.html`. El logo interino sigue en `STOREFRONT_BRAND_LOGO_URL`. T024 debe anotar la confirmación formal aquí.
