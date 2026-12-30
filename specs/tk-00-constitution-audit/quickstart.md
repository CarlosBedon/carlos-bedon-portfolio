# Guía rápida: Validar TK-00

## Prerrequisitos

- Repo en la rama de feature `tk-00-constitution-audit` (o equivalente) basada en `develop`
- Entorno Python 3.14 / Docker Compose como usa este proyecto Cookiecutter
- Artefactos de spec presentes bajo `specs/tk-00-constitution-audit/`

## 1. Sanidad de spec y plan

```bash
test -f specs/tk-00-constitution-audit/spec.md
test -f specs/tk-00-constitution-audit/plan.md
test -f specs/tk-00-constitution-audit/research.md
test -f specs/tk-00-constitution-audit/contracts/compliance-report.md
```

Esperado: todos los comandos salen con 0.

## 2. Contrato del informe de cumplimiento

Tras rellenar el informe (`compliance-report.md` en este directorio):

- Confirmar que cada Rule ID mínimo de [contracts/compliance-report.md](./contracts/compliance-report.md) aparece una vez.
- Confirmar que `P-III-branding` y `P-III-responsive` no están marcados para trabajo de UI/schema en el ticket.
- Confirmar que la sección de riesgo residual lista UI + branding diferidos.

## 3. Tests de línea base (antes de remediaciones)

Desde la raíz del proyecto (ajustar al runner local):

```bash
# pytest local/docker apuntando a tenants + humo de home
pytest commerce/tenants/tests commerce/apps/portfolio/tests.py -q
```

Esperado: suite en verde antes de la primera remediación de código.

## 4. Tras cada remediación en el ticket

Volver a correr la misma selección de pytest (o los node ids listados por la tarea). Esperado: sigue en verde.

Si el cambio es solo de estándares: no se exigen aserciones de comportamiento más allá de que los tests existentes sigan pasando.

## 5. Checklist de estado final

- [x] Informe de cumplimiento rellenado y commiteado (humano) en este directorio
- [x] `tasks.md` mapea cada GAP/VIOLATION `in_scope`
- [x] Tests de aislamiento de huecos de features actuales añadidos y en verde
- [x] Remediaciones de docstring NumPy/tipado limitadas a tenants + entrypoints de vitrina
- [ ] Sin diff de UI responsive de vitrina; sin migraciones de branding
- [x] Sección de riesgo residual completa (CE-006)

Detalle de T023: [validation-notes.md](./validation-notes.md). El ítem de UI/branding queda para T024.

## Referencias

- [spec.md](./spec.md) — clarificaciones y RFs
- [data-model.md](./data-model.md) — entidades de hallazgo/tarea
- [contracts/remediation-disposition.md](./contracts/remediation-disposition.md) — qué se puede arreglar en TK-00
