# Investigación: Auditoría de cumplimiento de la constitución TK-00

**Fecha**: 2026-11-29
**Spec**: [spec.md](./spec.md)

## Decisión: Auditoría primero en artefactos, luego remediaciones acotadas

- **Decisión**: Producir un informe formal de cumplimiento (schema del contrato en `contracts/`) durante la implementación, y remediar solo: (1) tests de aislamiento faltantes de features actuales, (2) docstring NumPy + tipado en tenants/entrypoints de vitrina.
- **Motivo**: Las clarificaciones fijan auditoría + remediaciones seguras y excluyen UI y schema de branding. Informe primero preserva la revisión humana de disposiciones antes de cambiar código.
- **Alternativas consideradas**: Ticket solo de auditoría (rechazado — clarificación B); arreglar UI+branding en TK-00 (rechazado — clarificaciones A/A).

## Decisión: Los modelos de identidad de tenant no son subclases de TenantAwareModel

- **Decisión**: Clasificar `Store`, `StoreDomain` y `StoreMembership` como modelos de plataforma/identidad de tenant que heredan `models.Model` → **PASS** del Principio I (definen la tenencia; no son filas de negocio de una tienda). `TenantAwareModel` sigue siendo la base obligatoria para futuras filas de catálogo/pedidos/branding/banners/pagos.
- **Motivo**: La constitución exige que los modelos de _negocio_ acotados a tenant hereden `TenantAwareModel`. Las tablas de identidad no pueden referenciarse a sí mismas como “pertenecientes a una tienda” de la misma forma sin un diseño circular.
- **Alternativas consideradas**: Forzar que `Store` herede `TenantAwareModel` (rechazado — no tiene sentido); marcarlo VIOLATION (rechazado — falso positivo).

## Decisión: El uso actual de `.all_objects` es seguro en tests/plataforma

- **Decisión**: El código de producción/runtime en rutas de vitrina no llama `.all_objects`. Los usos aparecen en tests (`item_model.all_objects.create`) y en la definición de la API del manager. El admin de plataforma operando sin tienda de request es esperado. Estado de exposición en vitrina: **PASS**; seguir vigilando en remediaciones.
- **Motivo**: El grep no muestra vistas/context processors de vitrina usando `all_objects`.
- **Alternativas consideradas**: Prohibir `all_objects` por completo (rechazado — la constitución lo permite en admin de plataforma + webhooks).

## Decisión: Selectors/services son YAGNI para el home actual

- **Decisión**: La ausencia de `selectors.py` / `services.py` para el `TemplateView` delgado del home es **PASS / no aplicable** bajo Principio II + V, no VIOLATION. Introducir selectors/services solo cuando una remediación añada flujos de consulta o escritura no triviales.
- **Motivo**: El home es `TemplateView.as_view(template_name="pages/home.html")`; los context processors solo exponen `request.store` y la URL del logo en settings.
- **Alternativas consideradas**: Crear módulos vacíos de selector/service ahora (rechazado — ruido YAGNI).

## Decisión: Branding del Principio III = GAP interino (documentado)

- **Decisión**: `STOREFRONT_BRAND_LOGO_URL` + slides fijos de Unsplash → **GAP** (interino), remediación **diferida**. Sin modelos/migraciones en TK-00.
- **Motivo**: Clarificación Opción A; la constitución pide branding durable por tienda, pero un schema de tamaño producto queda fuera de alcance.
- **Alternativas consideradas**: FileField mínimo de logo ahora (rechazado); branding+slides completo (rechazado).

## Decisión: Vitrina móvil/tablet = GAP, solo documentar

- **Decisión**: El mega-menú de categorías usa `d-none d-md-flex` (oculto bajo `md`) → **GAP** de responsive del Principio III. Desbordamiento/toque se anotan en el informe a partir de plantillas/CSS. Sin arreglos de plantilla/CSS en TK-00.
- **Motivo**: Clarificación Opción A tras la rotura previa del desktop al intentar el collapse de navbar de Bootstrap.
- **Alternativas consideradas**: Hamburguesa mínima en TK-00 (rechazado por clarificación).

## Decisión: Alcance de remediación de docstring/tipado

- **Decisión**: Tratar NumPy `Parameters` / `Returns` / `Raises` + anotaciones como obligatorios en APIs públicas de: `middleware.py`, `context_processors.py`, `utils.py`, `managers.py`, `access.py`, y métodos públicos de modelos de tenant usados por vitrina/middleware. Muchos docstrings existentes son solo prosa → **GAP**, remediar en el ticket. APIs de portfolio y users → mención en auditoría + **diferir**.
- **Motivo**: Clarificación Opción B; el quality gate de la constitución es explícito.
- **Alternativas consideradas**: Barrido de todo el repo (rechazado); informe solo documental (rechazado — la clarificación pide arreglos de código en alcance).

## Decisión: Remediaciones de tests de aislamiento para features actuales

- **Decisión**: La cobertura existente incluye home host→tienda, 404 de host desconocido/inactivo, sonda de invisibilidad entre tiendas con TenantAwareModel, matriz rica de membresía en `test_access.py`, tests de manager/middleware/admin. Huecos **GAP** probables si faltan tras la auditoría formal: la ruta de vitrina nunca usa `all_objects`; tienda soft-deleted ya es 404 vía middleware (confirmar aserción dedicada); publicabilidad vs membresía sin filtrar al contexto público del home. **No** añadir esqueletos de catálogo/pagos/webhooks.
- **Motivo**: Clarificación Opción B; el Principio IV no es negociable para comportamiento ya publicado.
- **Alternativas consideradas**: Tests solo documentales (rechazado); placeholders que fallen de dominios futuros (rechazado).

## Mapa preliminar de cumplimiento (foto del plan)

| Regla                            | Preliminar            | Notas                                                                               |
| -------------------------------- | --------------------- | ----------------------------------------------------------------------------------- |
| I Aislamiento / TenantAwareModel | PASS (+ N/A catálogo) | Modelos de identidad OK; aún no hay filas TenantAware de negocio salvo Item de test |
| I `.all_objects` en vitrina      | PASS                  | No se usa en rutas de código de vitrina                                             |
| II Capas                         | PASS (YAGNI)          | TemplateView delgado + processors                                                   |
| III Branding en DB               | GAP                   | Logo por settings + slides fijos; diferido                                          |
| III Responsive móvil/tablet      | GAP                   | Menú oculto `<md`; UI diferida                                                      |
| IV Tests de aislamiento          | PASS con GAP          | Base sólida; cerrar huecos de features actuales                                     |
| V YAGNI                          | PASS                  | Encaja con trabajo de producto diferido                                             |
| Calidad: docs NumPy/tipos        | GAP                   | Los entrypoints necesitan secciones NumPy                                           |
| Stack: solo ORM / auth Django    | PASS                  | Sin Supabase Auth; se usa ORM                                                       |
| Puertas de flujo                 | PASS                  | Se asume Speckit + puerta humana                                                    |

El informe formal se produce en implement contra [contracts/compliance-report.md](./contracts/compliance-report.md).
