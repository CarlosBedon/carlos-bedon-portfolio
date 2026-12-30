# Tareas: Auditoría de cumplimiento de la constitución (TK-00)

**Entrada**: Documentos de diseño en `/specs/tk-00-constitution-audit/`

**Prerrequisitos**: plan.md (obligatorio), spec.md (obligatorio para historias), research.md, data-model.md, contracts/, quickstart.md

**Tests**: Incluidos donde la spec exige remediaciones de tests de aislamiento (RF-007a / US3). Sin placeholders de dominios futuros.

**Organización**: Las tareas se agrupan por historia de usuario. Puerta de constitución: implementar **una tarea a la vez**, correr verificación, parar para aprobación humana, sugerir un mensaje Conventional Commit (no hacer `git commit`/`push`).

**Cierres de clarificación**: Sin arreglos responsive de UI/CSS/plantilla de vitrina; sin schema de branding/banners; estándares solo en tenants + entrypoints de vitrina; tests de aislamiento solo de features actuales.

## Formato: `[ID] [P?] [Historia] Descripción`

- **[P]**: Puede correr en paralelo (archivos distintos, sin dependencias de tareas hermanas incompletas)
- **[Historia]**: US1 / US2 / US3
- Incluir rutas exactas de archivo en las descripciones

## Convenciones de rutas

- Specs: `specs/tk-00-constitution-audit/`
- Código: `commerce/tenants/`, `commerce/templates/`, `config/`

---

## Fase 1: Setup (infraestructura compartida)

**Propósito**: Confirmar artefactos de la feature y línea base en verde antes de escribir la auditoría

- [x] T001 Verificar que existen los artefactos Speckit según el plan (`specs/tk-00-constitution-audit/spec.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/compliance-report.md`, `contracts/remediation-disposition.md`)
- [x] T002 Correr pytest de línea base de tenants + humo de home (`commerce/tenants/tests`, `commerce/apps/portfolio/tests.py`) y registrar pasa/falla en las notas de sesión antes de cualquier remediación

---

## Fase 2: Fundacional (prerrequisitos bloqueantes)

**Propósito**: Recoger evidencia de auditoría que consumirá cada historia; ninguna historia puede reportar o remediar antes de completar esto

**⚠️ CRÍTICO**: Ningún trabajo de historia puede empezar hasta completar esta fase

- [x] T003 Crear hoja de evidencia `specs/tk-00-constitution-audit/audit-notes.md` listando superficies de Principios I–V y quality gates (rutas bajo `commerce/tenants/`, `commerce/templates/partials/`, `commerce/static/css/storefront.css`, `config/settings/base.py`, `config/urls.py`) con notas de grep de `TenantAwareModel`, `.all_objects`, ausencia de selectors/services, `STOREFRONT_BRAND_LOGO_URL`, URLs fijas del carousel y menú móvil `d-none d-md-flex`
- [x] T004 Enumerar tests de aislamiento existentes por archivo en `specs/tk-00-constitution-audit/audit-notes.md` (`commerce/tenants/tests/test_tenants.py`, `test_access.py`, `test_managers.py`, `test_middleware.py`, `test_models.py`, relacionados) y listar huecos candidatos de features actuales (sin placeholders de catálogo/pagos)

**Checkpoint**: Base lista — US1 puede redactar el informe desde `audit-notes.md`

---

## Fase 3: Historia 1 - Producir mapa de cumplimiento de la constitución (Prioridad: P1) 🎯 MVP

**Objetivo**: Publicar un informe rellenado que mapee cada regla requerida a PASS/GAP/VIOLATION con disposiciones

**Prueba independiente**: Abrir `specs/tk-00-constitution-audit/compliance-report.md` y verificar que todos los Rule IDs mínimos de `contracts/compliance-report.md` aparecen una vez con estado, superficies, evidencia y disposición; branding + responsive diferidos

### Implementación de la Historia 1

- [x] T005 [US1] Crear `specs/tk-00-constitution-audit/compliance-report.md` con secciones de Metadatos + Conteos resumen según `contracts/compliance-report.md`, definiendo cada fila `ConstitutionRule` con `data-model.md` `ConstitutionRule.id`, `ConstitutionRule.principle`, `ConstitutionRule.statement` y `ConstitutionRule.applicable` para todos los Rule IDs mínimos (`P-I-tenant-aware`, `P-I-query-managers`, `P-II-layering`, `P-III-branding`, `P-III-responsive`, `P-IV-isolation-tests`, `P-V-yagni`, `QG-docstrings`, `QG-pep8`, `STACK-orm-auth`)
- [x] T006 [US1] Rellenar la tabla de hallazgos en `specs/tk-00-constitution-audit/compliance-report.md` para cada regla usando `data-model.md` `ComplianceFinding.rule_id`, `ComplianceFinding.status` (`PASS`|`GAP`|`VIOLATION`), `ComplianceFinding.surfaces`, `ComplianceFinding.evidence` y `ComplianceFinding.disposition` (`in_scope`|`deferred`|`n/a`), a partir de `audit-notes.md` y `research.md`
- [x] T007 [US1] Para cada hallazgo con `ComplianceFinding.disposition` = `deferred`, fijar `data-model.md` `ComplianceFinding.deferral_rationale` y `ComplianceFinding.residual_risk` en la sección Riesgo residual de `specs/tk-00-constitution-audit/compliance-report.md` (debe incluir branding del Principio III + UI móvil/tablet; citar clarificaciones)
- [x] T008 [US1] Añadir sección Índice de remediación a `specs/tk-00-constitution-audit/compliance-report.md` mapeando cada hallazgo `in_scope` a ids de tarea planificados, usando `data-model.md` `RemediationTask.id`, `RemediationTask.finding_ids`, `RemediationTask.kind` (`docs_report`|`test`|`standards`|`layering`|`other`) y `RemediationTask.in_ticket` = true solo donde `contracts/remediation-disposition.md` lo permite

**Checkpoint**: MVP de US1 completo — el informe solo satisface RF-001/RF-002/CE-001/CE-003 sin cambios de código

**Commit sugerido**: `docs(specs): add TK-00 constitution compliance report`

---

## Fase 4: Historia 2 - Aplicar remediaciones seguras en alcance (Prioridad: P1)

**Objetivo**: Implementar remediaciones seguras no-UI de GAP en alcance (estándares en tenants + entrypoints de vitrina); actualizar filas del informe al cerrarlas

**Prueba independiente**: Diff limitado a módulos permitidos; hallazgos `QG-docstrings` / relacionados actualizados; `pytest commerce/tenants/tests commerce/apps/portfolio/tests.py` sigue en verde; sin diffs de plantilla/CSS responsive ni migraciones de branding

### Implementación de la Historia 2

- [x] T009 [P] [US2] Llevar las APIs públicas de `commerce/tenants/middleware.py` a docstrings NumPy en inglés (`Parameters`/`Returns`/`Raises` cuando aplique) y anotaciones de tipo en interfaces públicas (`TenantResolutionMiddleware`, `_is_admin_request`, `_store_for_request`)
- [x] T010 [P] [US2] Llevar las APIs públicas de `commerce/tenants/utils.py` a docstrings NumPy + anotaciones completas en `normalize_domain`, `get_current_store`, `set_current_store`, `reset_current_store`
- [x] T011 [P] [US2] Llevar las APIs públicas de `commerce/tenants/managers.py` a docstrings NumPy + anotaciones en `assign_active_store`, `TenantQuerySet`, métodos públicos de `TenantManager`
- [x] T012 [P] [US2] Llevar las APIs públicas de `commerce/tenants/context_processors.py` a docstrings NumPy + anotaciones en `current_store` y `storefront`
- [x] T013 [US2] Llevar las APIs públicas de `commerce/tenants/access.py` a docstrings NumPy + anotaciones en helpers exportados (`stores_for_member`, `get_store_for_member`, `active_membership`, `can_enter_merchant`, `merchant_allows`, `user_can_manage_store` y callables públicos relacionados)
- [x] T014 [US2] Llevar métodos públicos de modelos de tenant en `commerce/tenants/models.py` (`Store`, `StoreDomain`, `StoreMembership`, métodos públicos de `TenantAwareModel` como `delete`/`soft_delete`/`is_publishable`/`save`/`clean`) a secciones NumPy donde falten, sin cambios de schema
- [x] T015 [US2] Si `audit-notes.md` / el informe marca `P-II-layering` como ORM gordo injustificado en un entrypoint, extraer el selector/service mínimo a `commerce/tenants/selectors.py` o `commerce/tenants/services.py` según Principio II; si no, documentar N/A en el informe y omitir código (YAGNI) — no crear módulos vacíos
- [x] T016 [US2] Actualizar hallazgos de `specs/tk-00-constitution-audit/compliance-report.md` para `QG-docstrings` / `QG-pep8` / `P-II-layering` tras el trabajo de estándares: poner `ComplianceFinding.status` en `PASS` o `GAP` restante, mantener `ComplianceFinding.disposition` preciso y refrescar el Índice de remediación (`RemediationTask.verification`, `RemediationTask.commit_suggestion`)

**Checkpoint**: Remediaciones seguras de estándares hechas; UI/branding intactos

**Commits sugeridos** (por tarea o grupo pequeño): `docs(tenants): add NumPy docstrings to middleware` / `docs(tenants): ...`

---

## Fase 5: Historia 3 - Confianza en aislamiento y calidad de vitrina (Prioridad: P2)

**Objetivo**: Cerrar huecos de tests de aislamiento de comportamientos publicados; dejar explícito el riesgo residual de responsive/branding (sin código de UI)

**Prueba independiente**: Los tests nuevos pasan; el informe actualiza `P-IV-isolation-tests`; `P-III-responsive` / `P-III-branding` siguen diferidos con riesgo residual; sin cambios bajo `commerce/templates/` o `commerce/static/css/storefront.css` por arreglos responsive

### Tests de la Historia 3 (exigidos por RF-007a)

> Escribir tests primero; confirmar cobertura; luego implementar solo lo necesario para features actuales.

- [x] T017 [P] [US3] Añadir regresión de aislamiento en `commerce/tenants/tests/test_tenants.py` (o nuevo `commerce/tenants/tests/test_storefront_isolation.py`) afirmando que tiendas soft-deleted / no publicables no pueden servir home (extender más allá de solo inactiva si el hueco está en `audit-notes.md`)
- [x] T018 [P] [US3] Añadir test que demuestre que la ruta vitrina/home no depende de `.all_objects` para lecturas de tenant (sonda o aserción estática/contrato documentada en el docstring del módulo) en `commerce/tenants/tests/test_storefront_isolation.py` o `test_managers.py`
- [x] T019 [US3] Añadir cualquier hueco restante de aislamiento de features actuales citado en `audit-notes.md` para filtración membresía vs home público (solo si la evidencia muestra un hueco real); colocar tests en `commerce/tenants/tests/`; **no** añadir esqueletos de catálogo/pagos/webhooks

### Implementación de la Historia 3

- [x] T020 [US3] Implementar solo los arreglos de producción necesarios para que pasen T017–T019 (si hay); preferir remediación solo de tests cuando el comportamiento ya es correcto; **prohibido** editar UI responsive de vitrina y schema de branding
- [x] T021 [US3] Actualizar la fila `P-IV-isolation-tests` de `specs/tk-00-constitution-audit/compliance-report.md` (`ComplianceFinding.status`, `ComplianceFinding.evidence`, `ComplianceFinding.disposition`) y confirmar que el Riesgo residual sigue documentando `P-III-responsive` + `P-III-branding` diferidos con slugs de ticket de seguimiento

**Checkpoint**: Confianza de aislamiento mejorada; riesgos diferidos de UI/branding explícitos

**Commit sugerido**: `test(tenants): close current-feature isolation gaps for TK-00`

---

## Fase 6: Pulido y preocupaciones transversales

**Propósito**: Validación de estado final entre historias

- [x] T022 Reconciliar el Índice de remediación en `specs/tk-00-constitution-audit/compliance-report.md` para que cada GAP/VIOLATION `in_scope` mapee a una tarea completada o re-diferida de forma explícita (reglas de validación 2–4 de `data-model.md`)
- [x] T023 [P] Correr los pasos de validación de `specs/tk-00-constitution-audit/quickstart.md` y adjuntar resultados al Metadatos del informe o a un breve `specs/tk-00-constitution-audit/validation-notes.md`
- [ ] T024 Confirmar cero diffs en superficies prohibidas (sin ediciones responsive en `commerce/templates/partials/store_hero_nav.html` / `commerce/static/css/storefront.css` para nav móvil; sin migraciones de branding) y anotar la confirmación en `validation-notes.md`

---

## Dependencias y orden de ejecución

### Dependencias de fase

- **Setup (Fase 1)**: Empezar de inmediato
- **Fundacional (Fase 2)**: Tras Setup — **BLOQUEA** todas las historias
- **US1 (Fase 3)**: Tras Fundacional — informe MVP
- **US2 (Fase 4)**: Tras existir el informe US1 (necesita hallazgos `in_scope`); las tareas de estándares T009–T012 pueden ir en paralelo tras T008
- **US3 (Fase 5)**: Tras US1 (necesita hallazgo `P-IV`); puede ir en paralelo con US2 si hay gente, pero se prefiere secuencial por puertas humanas de un solo agente
- **Pulido (Fase 6)**: Tras completar las remediaciones deseadas de US2/US3

### Dependencias de historias

- **US1 (P1)**: Solo Fundacional — MVP
- **US2 (P1)**: Depende de las disposiciones del informe US1
- **US3 (P2)**: Depende de las filas `P-IV` / riesgo residual de US1; los tests pueden aterrizar sin US2

### Dentro de cada historia

- US1: Metadatos/reglas → hallazgos → riesgo residual → índice de remediación
- US2: Tareas paralelas de docstring por módulo → access/models → capas opcionales → actualizar informe
- US3: Tests primero → arreglos mínimos → actualizar informe

### Oportunidades en paralelo

- T009–T012 tras US1 (archivos distintos)
- T017–T018 tras US1 (módulos/casos de test distintos)
- T023 en paralelo con T022 solo si son archivos distintos

---

## Ejemplo paralelo: Historia 2

```bash
# Tras T008 (índice de remediación):
Tarea: "Docs/tipos NumPy en commerce/tenants/middleware.py"
Tarea: "Docs/tipos NumPy en commerce/tenants/utils.py"
Tarea: "Docs/tipos NumPy en commerce/tenants/managers.py"
Tarea: "Docs/tipos NumPy en commerce/tenants/context_processors.py"
```

## Ejemplo paralelo: Historia 3

```bash
# Tras existir el informe:
Tarea: "Test de aislamiento home con soft-delete/publicabilidad"
Tarea: "Test de que la ruta de vitrina no use all_objects"
```

---

## Estrategia de implementación

### MVP primero (solo Historia 1)

1. Completar Fases 1–2
2. Completar Fase 3 (informe de cumplimiento US1)
3. **PARAR** para revisión humana — línea base de gobernanza entregada

### Entrega incremental

1. Informe US1 → revisión
2. Remediaciones de estándares US2 (una tarea / puerta humana) → revisión
3. Tests de aislamiento US3 → revisión
4. Pulido / quickstart → ticket completo

### Puerta de constitución con un solo agente

Tras cada tarea: resumir archivos + resultados pytest + Conventional Commit sugerido; esperar aprobación explícita antes de la siguiente.

---

## Notas

- No implementar hamburguesa móvil de vitrina ni FileFields de branding en ninguna tarea
- Citar nombres de campo de `data-model.md` al escribir/actualizar filas del informe
- El agente nunca debe `git commit` / `git push` / cambiar de rama según la constitución
- Los commits sugeridos son solo para el humano
- Documentación de esta feature pedida en español (2026-12-29)
