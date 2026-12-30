# Contrato: Informe de cumplimiento

**Ruta**: `specs/tk-00-constitution-audit/compliance-report.md` (se rellena en implement)
**Consumidores**: Revisión del dueño de plataforma; remediaciones de `/speckit.tasks` / implement
**Formato**: Tablas Markdown + sección de riesgo residual

## Secciones obligatorias

1. **Metadatos** — id de ticket `TK-00`, versión de constitución, fecha de auditoría, auditor (agente/humano), rama/commit git al auditar
2. **Conteos resumen** — totales de PASS / GAP / VIOLATION
3. **Tabla de hallazgos** — una fila por ConstitutionRule (ver data-model)
4. **Riesgo residual** — ítems diferidos con slug de ticket de seguimiento sugerido
5. **Índice de remediación** — mapea hallazgos `in_scope` → ids de tarea (se rellena cuando existe `tasks.md`; se actualiza al completar tareas)

## Schema de la tabla de hallazgos

| Columna                    | Obligatorio           | Valores                                         |
| -------------------------- | --------------------- | ----------------------------------------------- |
| Rule ID                    | sí                    | p. ej. `P-I`, `P-III-branding`, `QG-docstrings` |
| Referencia de constitución | sí                    | Título de principio / quality gate              |
| Estado                     | sí                    | `PASS` \| `GAP` \| `VIOLATION`                  |
| Superficies                | sí                    | rutas relativas al repo                         |
| Evidencia                  | sí                    | ≤3 frases factuales                             |
| Disposición                | sí                    | `in_scope` \| `deferred` \| `n/a`               |
| Aplazamiento / notas       | cuando deferred o n/a | motivo                                          |

## Rule IDs mínimos (deben aparecer todos)

| Rule ID                | Mapea a                                                           |
| ---------------------- | ----------------------------------------------------------------- |
| `P-I-tenant-aware`     | Principio I — TenantAwareModel para datos de negocio de la tienda |
| `P-I-query-managers`   | Principio I — TenantManager vs superficies `.all_objects`         |
| `P-II-layering`        | Principio II — selectors/services/vistas delgadas                 |
| `P-III-branding`       | Principio III — branding/banners por tienda                       |
| `P-III-responsive`     | Principio III — responsive móvil/tablet                           |
| `P-IV-isolation-tests` | Principio IV — tests de aislamiento entre tenants                 |
| `P-V-yagni`            | Principio V — entrega incremental                                 |
| `QG-docstrings`        | Quality gate — docstrings NumPy + tipos en APIs públicas          |
| `QG-pep8`              | Quality gate — PEP 8 en superficies auditadas                     |
| `STACK-orm-auth`       | Stack — ORM Django + auth Django (sin bypass de Supabase Auth)    |

Se permiten filas extra para cortes más finos (middleware, soft-delete de admin, etc.).

## Chequeos de aceptación

- [ ] 100% de Rule IDs mínimos presentes con exactamente un estado
- [ ] Ninguna `VIOLATION` sin superficies + evidencia
- [ ] Las disposiciones de `P-III-branding` y `P-III-responsive` son `deferred` según clarificaciones (salvo que la auditoría demuestre PASS)
- [ ] Lectura principal posible en menos de 15 minutos (CE-003)
