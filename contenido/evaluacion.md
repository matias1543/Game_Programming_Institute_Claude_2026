# Evaluación y rúbricas

> **Responsable:** Dirección Académica. Escala de **1 a 10**. Las calificaciones no se otorgan por completar una actividad: se otorgan por la calidad demostrada. **Que el código funcione es el mínimo, no el objetivo.**

## Régimen

| Instancia | Peso |
|---|---|
| Trabajos prácticos (con README de decisiones) | 25 % |
| Proyecto de nivel 1 — Juego de consola | 10 % |
| Proyecto de nivel 2 — Juego de una pantalla en Unity | 20 % |
| Proyecto de nivel 3 — Proyecto técnico | 15 % |
| Proyecto integrador (PR22) | 25 % |
| Revisiones de código entre pares y diario de práctica | 5 % |

* **Aprobación de una materia**: promedio ≥ 6 y todos sus trabajos entregados
* **Paso de nivel**: proyecto de nivel aprobado con ≥ 6
* Cada trabajo puede re-entregarse una vez con las correcciones
* **Suficiencia**: ver la [evaluación diagnóstica](evaluacion-diagnostica.md)

## Escala

| Nota | Significado |
|---|---|
| 1–3 | No funciona o no responde la consigna |
| 4–5 | Funciona parcialmente; errores importantes o no puede explicarse |
| 6 | Funciona; código mejorable; decisiones poco justificadas |
| 7 | Correcto, legible y con decisiones justificadas |
| 8 | Muy bueno; casos límite cubiertos, arquitectura adecuada, medido cuando corresponde |
| 9 | Destacado; criterio propio, alternativas evaluadas, calidad de producción |
| 10 | Excepcional; nivel profesional |

## Formato de toda devolución

1. Qué hiciste correctamente
2. Qué aspectos debés mejorar
3. Qué errores cometiste
4. Por qué representan un problema
5. Cómo corregirlos
6. Qué deberías practicar después

## Rúbrica de código

| Criterio | 1–3 | 4–5 | 6–7 | 8–10 |
|---|---|---|---|---|
| **Corrección** | No funciona | Funciona en el caso feliz | Funciona y maneja errores comunes | Maneja casos límite y entradas inválidas |
| **Legibilidad** | Ilegible | Nombres pobres, funciones largas | Claro | Claro, conciso, comentarios que explican el porqué |
| **Adecuación al contexto** | Muy sobrediseñado o sin estructura | Desproporcionado | Proporcional al problema | Simple donde puede, estructurado donde debe, justificado |
| **Comprensión** | No puede explicarlo (copiado) | Explica partes | Explica todo | Explica alternativas descartadas |
| **Proceso** | Sin control de versiones | Commits enormes | Commits claros | Ramas, PR, revisión |

## Rúbrica de gameplay (PR08, PR10, nivel 2)

| Criterio | 1–3 | 4–5 | 6–7 | 8–10 |
|---|---|---|---|---|
| **Funcionamiento** | Errores bloqueantes | Errores visibles | Funciona | Robusto en casos extremos |
| **Game feel** | Se siente mal | Aceptable | Responsivo | Responsivo, con feedback y ajustado con criterio |
| **Configurabilidad** | Valores en el código | Algunos expuestos | Parámetros expuestos | Datos separados, editables por diseño |
| **Independencia del framerate** | Depende de los fps | Parcial | Correcta | Correcta y verificada |

## Rúbrica de proyecto técnico (nivel 3)

| Criterio | 1–3 | 4–5 | 6–7 | 8–10 |
|---|---|---|---|---|
| **Profundidad técnica** | Superficial | Básica | Sólida | Avanzada y bien resuelta |
| **Medición** | Sin profiling | Mediciones en el editor | Mediciones en build | Antes/después en el dispositivo objetivo |
| **Tests** | Ninguno | Triviales | Cubren la lógica principal | Cubren casos límite y regresiones |
| **Documentación** | Ninguna | README mínimo | README + ADRs | Documentación que permite a otro continuar |

## Rúbrica del proyecto integrador

| Criterio | Peso |
|---|---|
| Arquitectura adecuada al alcance (plan técnico y ADRs) | 20 % |
| Calidad del código y revisiones | 20 % |
| Sistemas de gameplay y game feel | 20 % |
| Rendimiento medido en el dispositivo objetivo | 10 % |
| Tests y robustez (guardado, errores) | 10 % |
| Build, publicación y proceso (Git, CI) | 10 % |
| Defensa oral y postmortem técnico | 10 % |

## Revisión de código entre pares

* Cada estudiante revisa al menos **2 entregas** por materia con la [plantilla de code review](../plantillas/code-review.md)
* Se valora la revisión concreta ("este `GetComponent` en `Update` se puede cachear en `Awake`") por sobre la genérica ("está bien")
