# Plan de implementación: Auditoría de cumplimiento de la constitución (TK-00)

**Rama**: `tk-00-constitution-audit` | **Fecha**: 2026-11-29 | **Spec**: [spec.md](./spec.md)

**Entrada**: Especificación de feature en `/specs/tk-00-constitution-audit/spec.md`

## Resumen

Establecer una línea base de la vitrina multi-tenant existente contra `.specify/memory/constitution.md`, publicar un informe PASS/GAP/VIOLATION e implementar solo las remediaciones seguras cerradas en las clarificaciones: huecos de tests de aislamiento de features actuales, y estándares de docstring NumPy/tipado en `tenants` + entrypoints de vitrina. Diferir de forma explícita los arreglos de UI/responsive de vitrina y el branding/banners en DB del Principio III. Sin migraciones de schema ni cambios de deploy/hosting.

## Contexto técnico

**Lenguaje/versión**: Python 3.14

**Dependencias principales**: Django (layout Cookiecutter Django), django-environ, pytest / pytest-django, plantillas de vitrina Bootstrap 5

**Almacenamiento**: PostgreSQL (Supabase) vía ORM de Django — sin cambios de schema en TK-00

**Pruebas**: pytest + pytest-django (`commerce/tenants/tests/`, `commerce/apps/portfolio/tests.py`)

**Plataforma destino**: App web Linux (Docker local + QA en Render); plantillas HTML de vitrina

**Tipo de proyecto**: Aplicación web multi-tenant (vitrina SaaS con DB compartida)

**Objetivos de rendimiento**: N/A para un ticket de auditoría (sin hot paths nuevos); las remediaciones no deben degradar de forma relevante el tiempo de la suite existente

**Restricciones**: Remediaciones con puerta humana, una tarea a la vez; el agente no hace git commit/push; sin arreglos responsive de UI/CSS/plantilla; sin schema de branding; no romper el home de tienda publicable; excluir migraciones y boilerplate de terceros de las VIOLATION de estándares

**Escala/alcance**: Auditar `commerce/tenants/**`, plantillas/CSS de home, settings/context processors relacionados y tests de aislamiento actuales; remediar docs/tipos/tests solo en esa superficie

## Chequeo de constitución

_PUERTA: Debe pasar antes de la investigación de Fase 0. Revisar de nuevo tras el diseño de Fase 1._

| Puerta                                    | Estado                | Notas                                                                                                                          |
| ----------------------------------------- | --------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| I. Aislamiento multi-tenant               | PASS (diseño)         | Sin modelos nuevos acotados a tenant; las remediaciones no deben introducir `.all_objects` en rutas de vitrina                 |
| II. Selectors/services/vistas delgadas    | PASS (diseño)         | YAGNI: el home es `TemplateView`; sin vistas gordas nuevas; selectors/services solo si una remediación añade lógica no trivial |
| III. Branding y desacoplo visual          | PASS con GAP diferido | Documentar logo interino por settings + carousel fijo; sin trabajo de schema (clarificación A)                                 |
| III. Responsive móvil/tablet              | PASS con GAP diferido | Solo auditar + documentar; sin arreglos de UI (clarificación A)                                                                |
| IV. Tests de contrato de aislamiento      | PASS (diseño)         | El plan añade tests faltantes solo de features actuales; sin placeholders de dominios futuros                                  |
| V. YAGNI / incremental                    | PASS                  | Primero auditoría; remediaciones atómicas; trabajo de tamaño producto diferido                                                 |
| Flujo dirigido por spec                   | PASS                  | specify + clarify completos antes de este plan                                                                                 |
| Cambios acotados al ticket                | PASS                  | Solo superficies TK-00; sin refactors de paso                                                                                  |
| Implementación con humano en el bucle     | PASS                  | Una tarea + tests, luego parar para aprobación                                                                                 |
| Cero operaciones git autónomas            | PASS                  | El agente solo sugiere mensajes Conventional Commit                                                                            |
| Estándares de código (docs NumPy / tipos) | PASS (acotado)        | Remediar solo tenants + entrypoints de vitrina                                                                                 |
| Ramas `develop` → `main`                  | PASS                  | Rama de feature desde develop; el humano fusiona                                                                               |

**Revisión post-diseño**: Sin cambios — los artefactos de diseño son solo documentación/contratos; no se introdujeron violaciones injustificadas de la constitución.

## Estructura del proyecto

### Documentación (esta feature)

```text
specs/tk-00-constitution-audit/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── compliance-report.md
│   └── remediation-disposition.md
├── checklists/
│   └── requirements.md
├── spec.md
├── tasks.md
├── audit-notes.md
└── compliance-report.md
```

### Código fuente (raíz del repositorio)

```text
commerce/
├── tenants/
│   ├── models.py              # Store, StoreDomain, StoreMembership, TenantAwareModel
│   ├── managers.py            # TenantManager / TenantQuerySet
│   ├── middleware.py          # TenantResolutionMiddleware
│   ├── context_processors.py  # current_store, storefront
│   ├── utils.py               # helpers de dominio + ContextVar
│   ├── access.py              # membresía / permisos de comercio
│   ├── admin.py               # admin de plataforma
│   └── tests/                 # tests de aislamiento + acceso + middleware
├── templates/
│   ├── pages/home.html
│   └── partials/              # barra de utilidad, hero, nav, carousel
├── static/css/storefront.css
└── apps/portfolio/            # stub; estándares diferidos

config/
├── urls.py                    # home TemplateView
└── settings/base.py           # STOREFRONT_BRAND_LOGO_URL
```

**Decisión de estructura**: Conservar el layout Cookiecutter Django. TK-00 no añade apps nuevas. Los artefactos viven bajo `specs/tk-00-constitution-audit/`. Las remediaciones de código tocan solo `commerce/tenants/**` (y entrypoints delgados de vitrina como context processors / cableado de home), más tests bajo `commerce/tenants/tests/`.

## Seguimiento de complejidad

> No hay violaciones de constitución que justifiquen. Los GAP diferidos son seguimientos de producto intencionales, no excepciones del plan.

| Ítem diferido                               | Por qué se difiere                      | Seguimiento                 |
| ------------------------------------------- | --------------------------------------- | --------------------------- |
| Nav móvil / UI de desbordamiento de vitrina | Clarificación: solo documentar          | Ticket de UI posterior      |
| Branding y carousel en DB                   | Clarificación: GAP interino             | Ticket de branding          |
| Tests de aislamiento de catálogo / pagos    | Dominios no construidos                 | Con esas features           |
| Docstring/tipado de portfolio               | Fuera de tenants+entrypoints de vitrina | Ticket opcional de limpieza |
