# Especificación de feature: Auditoría de cumplimiento de la constitución (TK-00)

**Rama de feature**: `feat/tk-00-constitution-audit`

**Creado**: 2026-11-29

**Estado**: Clarificado

**Entrada**: Descripción del usuario: "Ticket TK-00: Auditoría de cumplimiento del código y remediación contra la constitución del proyecto. Auditar el código existente (modelos multi-tenant, middleware, admin, vistas/plantillas de vitrina y tests existentes) contra todas las reglas de `.specify/memory/constitution.md`, identificar violaciones o huecos, y preparar remediaciones puntuales sin romper la funcionalidad ya desplegada. Entregar un informe que mapee cada regla a PASS/GAP/VIOLATION y agrupar remediaciones en tareas pequeñas y atómicas en tasks.md."

## Clarificaciones

### Sesión 2026-11-29

- P: ¿Este ticket debe parar tras el informe y la lista atómica, o también implementar las remediaciones seguras en alcance antes de dar TK-00 por terminado? → R: Opción B — Auditoría + implementar remediaciones seguras en alcance en TK-00 (diferir huecos de tamaño producto)
- P: Si la auditoría encuentra huecos móvil/tablet en la vitrina (navegación de categorías ausente en teléfono, desbordamiento horizontal), ¿hasta dónde debe remediarlos TK-00? → R: Opción A — Solo documentar: marcar huecos responsive en el informe; sin arreglos de UI de vitrina en TK-00
- P: Si faltan docstrings NumPy o anotaciones de tipo en APIs públicas del proyecto, ¿cuánto debe arreglar TK-00 en código? → R: Opción B — Arreglar estándares solo en tenants + entrypoints de vitrina; diferir el resto
- P: Si faltan tests de aislamiento entre tenants para comportamientos que ya existen (soft-delete publicable, roles de membresía, uso de consultas sin filtro en la vitrina), ¿debe TK-00 añadirlos ahora? → R: Opción B — Añadir tests de aislamiento faltantes solo de features actuales; diferir tests de dominios futuros
- P: Frente al Principio III (branding y banners por tienda en configuración durable, no settings globales temporales), ¿qué debe hacer TK-00 con el logo por settings y las imágenes fijas del carousel? → R: Opción A — Documentar el Principio III como GAP interino; sin schema de branding/banners en TK-00

## Escenarios de usuario y pruebas _(obligatorio)_

### Historia 1 - Producir un mapa de cumplimiento de la constitución (Prioridad: P1)

Como dueño de la plataforma, necesito un único informe que mapee cada regla de la constitución al código actual para ver qué ya cumple, qué falta y qué viola las reglas, antes de construir más features de producto.

**Por qué esta prioridad**: Sin una línea base compartida, los tickets siguientes pueden acumular deuda de aislamiento, arquitectura y calidad. La gobernanza debe ser visible antes de remediar o publicar catálogo.

**Prueba independiente**: Un revisor abre el informe en `specs/tk-00-constitution-audit/` y verifica que cada principio y quality gate aparece con estado PASS, GAP o VIOLATION y un puntero a las áreas/archivos auditados.

**Escenarios de aceptación**:

1. **Dado** la constitución ratificada, **Cuando** termina la auditoría, **Entonces** el informe lista cada regla (Principios I–V, restricciones de stack que afectan código existente y quality gates relevantes) con exactamente un estado: PASS, GAP o VIOLATION.
2. **Dado** un hallazgo VIOLATION o GAP, **Cuando** el revisor lee esa fila, **Entonces** ve las áreas/archivos afectados, una nota breve de evidencia y si la remediación está en alcance de TK-00 o diferida.
3. **Dado** el comportamiento de vitrina en producción/QA que debe seguir arriba, **Cuando** el informe propone remediaciones, **Entonces** ninguna remediación en alcance exige cambiar hosting, DNS o secretos de producción en este ticket.

---

### Historia 2 - Convertir hallazgos en remediaciones atómicas y aplicar las seguras (Prioridad: P1)

Como desarrollador que revisa TK-00, necesito el trabajo de remediación partido en tareas pequeñas e independientes, y luego implementado para hallazgos seguros en alcance, de modo que el cumplimiento mejore en este ticket sin mezclar cambios no relacionados o de tamaño producto.

**Por qué esta prioridad**: La constitución exige entrega atómica, con puerta humana y acotada al ticket. Un cambio monolítico de “arreglarlo todo” violaría ese flujo y subiría el riesgo de regresión en la vitrina QA desplegada.

**Prueba independiente**: Abrir `tasks.md` de esta feature y confirmar que cada tarea es autocontenida, mapea a uno o más hallazgos, indica la verificación esperada (incluidos tests cuando aplique) y puede revisarse sola sin depender de tareas posteriores.

**Escenarios de aceptación**:

1. **Dado** que el informe tiene uno o más GAP o VIOLATION en alcance, **Cuando** se generan las tareas, **Entonces** cada hallazgo mapea al menos a una tarea (o a un aplazamiento explícito con motivo).
2. **Dado** una tarea de remediación, **Cuando** se implementa aislada, **Entonces** el home de tienda publicable y las garantías de aislamiento entre tenants que ya pasan siguen en verde.
3. **Dado** hallazgos que exigirían trabajo grande de producto (p. ej. branding completo en DB o modelos de banners), **Cuando** se escriben las tareas, **Entonces** se difieren de este ticket con notas de riesgo residual (sin schema parcial de branding en TK-00).

---

### Historia 3 - Confirmar que aislamiento y quality gates de vitrina siguen siendo confiables (Prioridad: P2)

Como dueño de la plataforma, necesito confianza de que los tests de aislamiento y las expectativas responsive de la constitución están cubiertos o listados como huecos con un camino de remediación.

**Por qué esta prioridad**: El aislamiento y la calidad móvil/tablet no son negociables en un SaaS multi-tenant, pero arreglar cada hueco visual puede ser más grande que TK-00; la auditoría debe dejar clara la cobertura y el riesgo residual.

**Prueba independiente**: Solo con el informe, un revisor puede responder: (a) qué comportamientos de aislamiento ya demuestran los tests, (b) qué escenarios de aislamiento faltan, y (c) qué problemas de breakpoints/desbordamiento/toque son PASS vs GAP.

**Escenarios de aceptación**:

1. **Dado** tests automatizados de resolución de tienda y acceso entre tiendas, **Cuando** la auditoría revisa el Principio IV, **Entonces** cada escenario cubierto se marca PASS con referencias a tests, cada hueco de aislamiento de features actuales se marca GAP y se agenda como remediación de tests en el ticket, y los tests de dominios futuros (catálogo/pagos/webhooks) se difieren.
2. **Dado** el chrome actual de vitrina (barra de utilidad, hero, logo, navegación), **Cuando** se audita responsive en anchos de teléfono y tablet, **Entonces** el informe registra PASS o GAP de desbordamiento horizontal y controles táctiles, y cualquier arreglo de UI se difiere (solo documentación en TK-00).
3. **Dado** los estándares de docstring, tipado y capas, **Cuando** se revisan los módulos auditados, **Entonces** los huecos se enumeran a granularidad de módulo o API pública; las remediaciones de código en el ticket se limitan a tenants y entrypoints de vitrina, y el resto se difiere de forma explícita.

---

### Casos límite

- Las consultas sin filtro del admin de plataforma son PASS con nota de restricción cuando están claramente acotadas a plataforma; las mismas rutas en vitrina/comercio son VIOLATION.
- Las reglas de dominios que aún no existen (pagos, catálogo, checkout) son GAP / diferidas fuera de alcance, no VIOLATION, salvo que el código actual las contradiga.
- Las remediaciones que arriesguen romper la vitrina QA desplegada deben diferirse o limitarse a cambios seguros, demostrados con tests y aprobados por un humano.
- El boilerplate de terceros/cookiecutter y las migraciones autogeneradas quedan fuera de la puntuación de VIOLATION de docstrings/estilo.
- Los huecos móvil/tablet de vitrina solo se documentan en TK-00 (sin arreglos de UI); el trabajo diferido debe aparecer como riesgo residual con un ticket de seguimiento sugerido.
- El branding/banners del Principio III siguen como GAP interino: se documentan el logo por settings y las imágenes fijas del carousel; sin schema de branding/banners en TK-00.

## Requisitos _(obligatorio)_

### Requisitos funcionales

- **RF-001**: La feature DEBE producir un informe de cumplimiento bajo `specs/tk-00-constitution-audit/` que mapee cada Principio central (I–V) y cada quality gate / restricción de stack aplicable a PASS, GAP o VIOLATION.
- **RF-002**: Cada fila del informe DEBE citar la regla, la superficie auditada (modelos, middleware, admin, vistas/plantillas de vitrina, helpers, tests o settings que afecten esas superficies), la evidencia y si la remediación está en alcance o diferida.
- **RF-003**: La auditoría DEBE cubrir el aislamiento multi-tenant: los modelos de negocio por tienda heredan el tipo base de tenant; las consultas por defecto usan managers acotados al tenant; las consultas sin filtro no aparecen en vistas de vitrina (ni de comercio).
- **RF-004**: La auditoría DEBE cubrir la arquitectura en capas: vistas/plantillas no deben poseer flujos complejos de lectura/escritura que correspondan a selectors/services cuando exista esa lógica; la ausencia de esos módulos en flujos delgados de vitrina solo es GAP si la complejidad lo justifica (consciente de YAGNI).
- **RF-005**: La auditoría DEBE cubrir el responsive móvil y tablet del chrome existente (barra de utilidad, carousel, logo flotante, navegación), incluidos anchos de teléfono y tablet, cero desbordamiento horizontal y controles táctiles.
- **RF-005a**: Los hallazgos responsive de vitrina DEBEN documentarse como PASS/GAP/VIOLATION con disposición diferida; TK-00 NO DEBE implementar arreglos de UI/CSS/plantilla para huecos móvil o tablet.
- **RF-006**: La auditoría DEBE cubrir estándares de código de funciones/métodos/vistas/helpers públicos del proyecto: estilo, anotaciones de tipo en interfaces públicas y docstrings NumPy en inglés, excluyendo migraciones autogeneradas y código de terceros/boilerplate.
- **RF-006a**: Las remediaciones de docstring y tipado en el ticket DEBEN limitarse al paquete `tenants` y a los entrypoints de vitrina (middleware, context processors, helpers y vistas delgadas de home/vitrina). Otros módulos propios PUEDEN reportarse como GAP y diferirse.
- **RF-007**: La auditoría DEBE cubrir la cobertura de tests de aislamiento para comportamientos que existen hoy (host→tienda, host desconocido/inactivo, invisibilidad de filas entre tiendas) y listar tests de aislamiento faltantes como GAP.
- **RF-007a**: TK-00 DEBE añadir tests de aislamiento faltantes solo de features actuales. Los tests de dominios que aún no existen (catálogo, pagos, webhooks) DEBEN diferirse y NO DEBEN añadirse como placeholders que fallen.
- **RF-008**: Las remediaciones en alcance DEBEN agruparse en tareas pequeñas y atómicas en el `tasks.md` de esta feature, cada una revisable y commiteable por separado, respetando las puertas de revisión humana.
- **RF-008a**: TK-00 NO DEBE parar solo en documentación: tras existir el informe y `tasks.md`, las remediaciones seguras en alcance DEBEN implementarse en este ticket (puerta humana, una tarea a la vez). Los huecos de tamaño producto y todos los arreglos responsive de UI de vitrina siguen diferidos.
- **RF-009**: Las remediaciones de este ticket NO DEBEN romper el home/vitrina de tienda publicable ya desplegado; los huecos arriesgados o de tamaño producto (schema completo de branding, catálogo, pagos) DEBEN diferirse con motivo explícito en lugar de implementaciones incompletas forzadas.
- **RF-009a**: El Principio III (branding por tienda, anuncios, redes, slides del hero, tokens de color) DEBE reportarse como GAP interino por el logo vía settings y las imágenes fijas del carousel. TK-00 NO DEBE añadir schema de branding/banners ni migrar esos assets a configuración durable por tienda.
- **RF-010**: Los hallazgos “aún no aplicables” porque el dominio no existe (p. ej. tests de webhook de pago, modelos de catálogo) DEBEN etiquetarse GAP o diferidos fuera de alcance, no VIOLATION, salvo que el código actual contradiga la regla.
- **RF-011**: El informe y la lista de tareas DEBEN bastar para que un revisor apruebe el inicio de remediaciones sin rehacer la auditoría desde cero.

### Entidades clave

- **Regla de constitución**: Principio o quality gate numerado de la constitución del proyecto, usado como unidad de auditoría.
- **Hallazgo de cumplimiento**: Resultado de auditoría de una regla — estado (PASS / GAP / VIOLATION), evidencia, superficies afectadas, severidad/prioridad y disposición de remediación (en alcance / diferida).
- **Tarea de remediación**: Arreglo atómico y verificable derivado de uno o más hallazgos, registrado en `tasks.md` con expectativas de verificación.

## Criterios de éxito _(obligatorio)_

### Resultados medibles

- **CE-001**: El 100% de los Principios centrales (I–V) aparecen en el informe con un único estado y nota de evidencia.
- **CE-002**: El 100% de los GAP y VIOLATION en alcance mapean al menos a una tarea atómica en `tasks.md` o llevan un motivo de aplazamiento visible en el informe.
- **CE-003**: Un revisor puede completar una lectura principal de pasa/falla del informe (todas las reglas y disposiciones) en menos de 15 minutos.
- **CE-004**: Tras aplicar y revisar cualquier remediación en alcance de este ticket, los tests automatizados de aislamiento y humo de vitrina que ya pasan siguen pasando (cero regresiones en esas suites para las áreas cambiadas).
- **CE-005**: Al menos el 90% de las tareas de remediación tienen un tamaño tal que un humano puede revisar el diff y las notas de verificación en una sola sesión (sin mega-tareas de “arreglar todos los estándares del proyecto”).
- **CE-006**: El riesgo residual de ítems diferidos (branding en DB, todos los arreglos de UI móvil/tablet, docstrings/tipos fuera de tenants+entrypoints de vitrina, tests futuros de pago, etc.) está listado de forma explícita para que el siguiente ticket de producto no herede deuda silenciosa.

## Supuestos

- El alcance de auditoría es la plataforma multi-tenant y las superficies de vitrina existentes (`tenants`, plantillas/CSS de home, settings/context processors relacionados, patrones de admin y tests actuales), no dominios no implementados de catálogo, checkout o pagos más allá de clasificarlos como aún no aplicables.
- Las migraciones autogeneradas y el boilerplate de terceros/cookiecutter quedan fuera de la puntuación VIOLATION de docstrings y estilo; solo se puntúa código commerce propio. Los arreglos de docstring/tipado en TK-00 se limitan a tenants + entrypoints de vitrina; portfolio y otros módulos se auditan y difieren.
- El Principio III es solo GAP interino en TK-00: documentar logo por settings e imágenes fijas del carousel; sin campo de logo, modelos de banner ni migración de branding en este ticket.
- Los tests de aislamiento faltantes de comportamientos ya publicados son remediaciones en alcance; los tests de aislamiento de dominios futuros quedan fuera de la implementación de TK-00.
- “Panel de comercio” en el Principio I se interpreta como cualquier UI de comercio futura o residual; la arquitectura actual usa el admin de plataforma — las consultas sin filtro del admin pueden ser PASS cuando están claramente acotadas a plataforma.
- El modo de entrega de TK-00 es auditoría más implementación de remediaciones seguras en alcance (no solo auditoría), excluyendo cambios de plantilla o CSS responsive de vitrina (esos solo se documentan y difieren). Remediaciones preferidas en el ticket: corrección de aislamiento, capas, tests, docstrings/tipos y endurecimiento similar no-UI cuando sea seguro, demostrado con tests y aprobado por un humano.
- Hosting de producción, DNS apex, secretos y force-push siguen fuera de alcance de este ticket.
- Los artefactos de la feature viven bajo `specs/tk-00-constitution-audit/` según se pidió; `plan.md` y `tasks.md` siguen a `/speckit.plan` y `/speckit.tasks` tras aceptar esta especificación.
- El nombre de rama sigue `feat/tk-00-constitution-audit` desde `develop` cuando el humano crea la rama; el agente no ejecuta operaciones git de rama/commit/push.
