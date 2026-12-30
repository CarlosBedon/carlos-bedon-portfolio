# Contrato: Reglas de disposición de remediación

Define cómo los hallazgos se convierten (o no) en trabajo dentro de TK-00.

## Matriz de disposición

| Clase de hallazgo                                         | Disposición por defecto | ¿Código en el ticket permitido?                    |
| --------------------------------------------------------- | ----------------------- | -------------------------------------------------- |
| VIOLATION de aislamiento en ruta de vitrina/comercio      | `in_scope`              | Sí — hay que arreglar                              |
| Test de aislamiento faltante de comportamiento publicado  | `in_scope`              | Sí — añadir tests                                  |
| GAP de NumPy/tipado en tenants + entrypoints de vitrina   | `in_scope`              | Sí — solo estándares                               |
| Vista gorda / ORM mal ubicado (si se encuentra)           | `in_scope`              | Sí — extraer selector/service si se justifica      |
| GAP `P-III-responsive`                                    | `deferred`              | **No** cambios de UI/CSS/plantilla                 |
| GAP `P-III-branding`                                      | `deferred`              | **No** schema/migraciones                          |
| Dominio futuro (catálogo/pagos/webhooks)                  | `deferred` o `n/a`      | **No** placeholders que fallen                     |
| Estándares de portfolio / fuera de entrypoints            | `deferred`              | No                                                 |
| `.all_objects` / rutas sin filtro del admin de plataforma | `n/a` o nota PASS       | Sin cambio si está claramente acotado a plataforma |

## Reglas de atomicidad de tareas

1. Una remediación lógica por tarea (relleno de informe, un hueco de módulo de tests, docstrings de un módulo, etc.).
2. Cada tarea lista verificación: node ids de pytest y/o actualización de filas del informe.
3. Implement para tras cada tarea para aprobación humana (puerta de la constitución).
4. Mensaje de commit sugerido: Conventional Commits (`docs(specs):`, `test(tenants):`, `docs(tenants):`, `refactor(tenants):`).

## Contrato de regresión

Tras cualquier remediación en el ticket:

- Los tests de aislamiento/humo de home de tenants que ya pasan DEBEN seguir pasando.
- Ninguna remediación exige cambiar hosting de producción, DNS, secretos o la semántica de `STOREFRONT_BRAND_LOGO_URL` (la URL puede permanecer; la migración de branding está diferida).
