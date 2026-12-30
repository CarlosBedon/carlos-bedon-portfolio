# Modelo de datos: Auditoría de cumplimiento de la constitución TK-00

**Nota**: TK-00 **no introduce cambios de schema Django**. Las entidades siguientes son objetos de documentación/flujo usados por el informe y `tasks.md`.

## ConstitutionRule

Representa una unidad auditable de `.specify/memory/constitution.md`.

| Campo      | Tipo   | Reglas                                                                                   |
| ---------- | ------ | ---------------------------------------------------------------------------------------- |
| id         | string | Clave estable, p. ej. `P-I`, `P-III-responsive`, `QG-docstrings`                         |
| principle  | string | Principio central I–V o quality gate / restricción de stack                              |
| statement  | string | Reformulación breve de la regla auditada                                                 |
| applicable | bool   | False cuando el dominio aún no está construido (igual se lista; no se omite en silencio) |

## ComplianceFinding

Una fila del informe de cumplimiento.

| Campo              | Tipo         | Reglas                                                  |
| ------------------ | ------------ | ------------------------------------------------------- |
| rule_id            | string       | Referencia tipo FK a ConstitutionRule.id                |
| status             | enum         | `PASS` \| `GAP` \| `VIOLATION`                          |
| surfaces           | list[string] | Archivos/módulos/plantillas auditados                   |
| evidence           | string       | Nota factual breve (qué se observó)                     |
| disposition        | enum         | `in_scope` \| `deferred` \| `n/a`                       |
| deferral_rationale | string       | Obligatorio cuando disposition es `deferred`            |
| residual_risk      | string       | Opcional; obligatorio para GAP diferidos de producto/UI |

### Semántica de estado

- **PASS**: El código actual satisface la regla en las superficies aplicables.
- **GAP**: La regla no se cumple del todo, o aún no aplica porque falta el dominio de la feature, sin una contradicción activa en código publicado.
- **VIOLATION**: El código publicado contradice la regla (p. ej. vitrina usando managers de consulta sin filtro).

### Transiciones

Los hallazgos se redactan durante la auditoría (historial inmutable en git). El estado solo cambia en un ticket posterior que remedia y actualiza el informe; las remediaciones de TK-00 que cierran un GAP deben actualizar la misma fila a PASS cuando termina la verificación.

## RemediationTask

Ítem atómico derivado de hallazgos (materializado en `tasks.md` por `/speckit.tasks`).

| Campo             | Tipo         | Reglas                                                          |
| ----------------- | ------------ | --------------------------------------------------------------- |
| id                | string       | Id de tarea de tasks.md                                         |
| finding_ids       | list[string] | Uno o más rule_ids de ComplianceFinding                         |
| kind              | enum         | `docs_report` \| `test` \| `standards` \| `layering` \| `other` |
| in_ticket         | bool         | True solo si las clarificaciones lo permiten                    |
| verification      | string       | Destinos pytest y/o checklist de actualización del informe      |
| commit_suggestion | string       | Plantilla Conventional Commit para el humano                    |

### Tipos permitidos en el ticket (clarificaciones)

- `docs_report` — rellenar/actualizar el informe
- `test` — tests de aislamiento de features actuales
- `standards` — docstrings NumPy/tipos en tenants + entrypoints de vitrina
- `layering` — solo si la auditoría encuentra vista gorda/ORM injustificado (hoy inesperado)

### Tipos prohibidos en el ticket

- Arreglos responsive de UI/CSS/plantilla de vitrina
- Schema o migraciones de branding/banners
- Placeholders de tests de dominios futuros (catálogo/pagos/webhooks)

## Relaciones

```text
ConstitutionRule 1──* ComplianceFinding
ComplianceFinding *──* RemediationTask   (vía finding_ids)
```

## Reglas de validación

1. Cada Principio central I–V aparece como al menos una ConstitutionRule / hallazgo.
2. Cada GAP/VIOLATION `in_scope` mapea a ≥1 RemediationTask o se reclasifica como deferred con motivo.
3. Una `VIOLATION` de aislamiento en vitrina no puede diferirse sin override del dueño de plataforma (ninguno concedido en clarificaciones).
4. El branding y la UI móvil diferidos del Principio III deben aparecer en riesgo residual (CE-006).
