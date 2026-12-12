# PR22 — Proyecto integrador

> **Departamento:** Programación y Tecnología · **Responsable:** Comité de profesores (Technical Lead / Arquitectura de Software, Programación de Videojuegos, Optimización y Rendimiento, Producción, QA) · **Clases:** 6 · **Correlativas:** Nivel 3 completo
>
> **Objetivos**
> * Construir la base técnica de un **vertical slice** con calidad de producción
> * Demostrar criterio técnico: arquitectura adecuada al alcance, rendimiento medido, código testeable y revisado
> * Trabajar en equipo con otras disciplinas
>
> **Modalidad:** en equipo (idealmente con estudiantes de Game Design, Pixel Art o Game Audio) o individual. Cada estudiante documenta su aporte

## Proyectos de nivel previos

| Nivel | Proyecto | Entregables | Aprobación |
|---|---|---|---|
| 1 | **Juego de consola en C#** | Repositorio con historial limpio, README, estructuras de datos justificadas, al menos 3 casos límite manejados | ≥ 6 en la rúbrica de código |
| 2 | **Juego de una pantalla en Unity** | Movimiento con game feel, enemigos con IA (estados + pathfinding o steering), un sistema (inventario o combate), guardado, menús, build jugable | ≥ 6 en las rúbricas de código y de gameplay |
| 3 | **Proyecto técnico** | Un sistema avanzado (multijugador, herramienta de editor, shader complejo o IA avanzada) con tests, [informe de profiling](../plantillas/informe-profiling.md) y [ADR](../plantillas/adr.md) de las decisiones principales | ≥ 6 en la rúbrica de proyecto técnico |

## El proyecto final

### Alcance
* Un core loop con calidad final, un nivel o zona, 10 a 20 minutos de juego
* Producción evalúa el alcance en la etapa 1: **si no se termina en 8 semanas, se recorta**

### Etapas
| Semana | Etapa | Entregable técnico | Revisión |
|---|---|---|---|
| 1 | Concepto y plan técnico | Arquitectura propuesta (diagrama), riesgos técnicos, ADRs iniciales | Technical Lead + Producción |
| 2 | Prototipo | Prototipo del core loop (código descartable) | Programación de Videojuegos |
| 3 | Base técnica | Estructura del proyecto, sistemas base, CI | Arquitectura (code review) |
| 4–5 | Producción | Sistemas de gameplay, IA, guardado, UI | Code reviews semanales |
| 6 | Integración | Arte y sonido integrados, tests | QA |
| 7 | Optimización y pulido | Informe de profiling en el dispositivo objetivo | Optimización y Rendimiento |
| 8 | Cierre | Build de release, documentación, postmortem, defensa | Comité completo |

### Entregables finales
1. **Build** de release en al menos una plataforma (y en itch.io)
2. **Repositorio** con historial, README, documentación de arquitectura y ADRs
3. **Tests** de la lógica principal
4. **Informe de profiling** antes y después de optimizar
5. **Postmortem técnico**
6. **Defensa oral** de 15 minutos: arquitectura, decisiones, qué cambiarías

### Modo Comité de Profesores
Cada profesor presenta su evaluación, los problemas detectados, los riesgos, las alternativas y sus recomendaciones. El Technical Lead y Producción sintetizan considerando la calidad técnica y la viabilidad.

### Checklist
* [ ] La arquitectura es adecuada al alcance (ni sobreingeniería ni código espagueti)
* [ ] Cada patrón usado está justificado
* [ ] Los datos de diseño están separados del código
* [ ] El juego corre al framerate objetivo en el dispositivo objetivo (medido)
* [ ] No hay basura de memoria por frame en el gameplay
* [ ] El guardado está versionado y probado
* [ ] Hay tests de la lógica principal
* [ ] El build de release no tiene logs de debug ni errores en la consola

## Seminarios
1. **Programación en la industria**: charla con programadores de estudios indie y de mayor escala
2. **Code review en vivo**: revisión colectiva de código de los proyectos del curso

## Evaluación
* Ver la [rúbrica del proyecto integrador](evaluacion.md#rúbrica-del-proyecto-integrador)
