# PR11 — Inteligencia artificial para videojuegos

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Inteligencia Artificial · **Clases:** 4 · **Correlativas:** PR05, PR09
>
> **Objetivos de aprendizaje**
> * Entender que la IA de juegos busca **producir una experiencia**, no ser "inteligente"
> * Implementar comportamientos con máquinas de estado, behaviour trees y utility AI
> * Implementar movimiento (steering) y pathfinding (A*, NavMesh)
> * Diseñar percepción (vista, oído) legible para el jugador
>
> **Conocimientos previos:** PR05, PR09. Se recomienda Game Design GD12 (enemigos y encuentros)

## Clase 1 — Qué es la IA de juegos

* La IA de un juego no busca ganar: busca que el enemigo sea **divertido de enfrentar**, **legible** y **creíble**
* Un enemigo "perfecto" (que siempre acierta, que sabe dónde estás) es frustrante. Se le agregan **limitaciones deliberadas**: tiempos de reacción, errores, telegrafiado
* Arquitectura típica: **percepción → decisión → acción** (movimiento, animación, ataque)
* No confundir con la IA generativa o el aprendizaje automático: en la mayoría de los juegos, la IA de los personajes es **código determinista y diseñado**

## Clase 2 — Decisión

| Técnica | Cómo funciona | Cuándo usarla |
|---|---|---|
| **Máquina de estados (FSM)** | Estados y transiciones | Enemigos con pocos comportamientos claros |
| **FSM jerárquica** | Estados que contienen sub-estados | Comportamientos con modos (combate → cubrirse / disparar) |
| **Behaviour tree** | Árbol de nodos (secuencia, selector, condición, acción) evaluado cada tick | Comportamientos complejos y reutilizables; editable por diseñadores |
| **Utility AI** | Cada acción tiene un puntaje según la situación; se elige la mejor | Comportamientos más orgánicos (simulaciones, *The Sims*) |
| **GOAP** (planificación orientada a objetivos) | El agente arma un plan para cumplir un objetivo | Agentes con muchas acciones combinables (popularizado por *F.E.A.R.*) |

* **Unity Behavior** (paquete oficial) ofrece behaviour trees visuales; también se pueden programar a mano (es un buen ejercicio)

## Clase 3 — Movimiento y pathfinding

### Steering behaviours (Craig Reynolds)
* **Seek** (ir hacia), **Flee** (huir), **Arrive** (llegar frenando), **Wander** (deambular), **Pursue / Evade** (anticipando el movimiento del objetivo)
* **Flocking**: separación + alineación + cohesión → bandadas y cardúmenes

### Pathfinding con A*
* A* = Dijkstra + **heurística** h(n) que estima la distancia al objetivo
* f(n) = g(n) (costo real desde el inicio) + h(n) (estimación hasta el objetivo)
* Heurísticas en grilla: **Manhattan** (4 direcciones), **octile/diagonal** (8 direcciones). La heurística **no debe sobrestimar** si se quiere el camino óptimo

```
A*(inicio, objetivo):
    abiertos = cola de prioridad con inicio (prioridad 0)
    g[inicio] = 0 ; vino_de = {}
    mientras abiertos no esté vacía:
        actual = sacar el de menor f
        si actual == objetivo: reconstruir camino
        para cada vecino transitable:
            nuevo_g = g[actual] + costo(actual, vecino)
            si vecino no tiene g o nuevo_g < g[vecino]:
                g[vecino] = nuevo_g
                vino_de[vecino] = actual
                agregar vecino con prioridad nuevo_g + h(vecino, objetivo)
```

### NavMesh en Unity
* Paquete **AI Navigation**: componente `NavMeshSurface` para generar la malla navegable y `NavMeshAgent` para moverse por ella (`agent.SetDestination(...)`)
* `NavMeshObstacle` (obstáculos dinámicos), `NavMeshLink` (saltos, puertas)

## Clase 4 — Percepción y legibilidad

* **Vista**: distancia + cono (producto punto, PR05) + línea de visión (raycast contra paredes)
* **Oído**: eventos de ruido con radio (pasos, disparos)
* **Memoria**: última posición conocida del jugador; volver a patrullar después de un tiempo
* **Legibilidad**: el jugador tiene que entender qué piensa el enemigo: indicadores de alerta (el "¿?" y el "!" de los juegos de sigilo), sonidos, animaciones
* **Coordinación de grupo**: limitar cuántos atacan a la vez ("tokens de ataque"), para que los combates sean justos
* **Depuración**: dibujar con `Gizmos` los conos de visión, el camino y el estado actual

## Ejemplos resueltos

### Ejemplo resuelto: heurística admisible
* Grilla de 4 direcciones, costo mínimo por celda = 1. Desde (2, 3) hasta (7, 9): Manhattan = |7 − 2| + |9 − 3| = **11**. Nunca hay un camino de menos de 11 pasos, así que no sobreestima
* Si el piso más barato costara 0,5, Manhattan × 1 **sobreestimaría**: habría que usar Manhattan × 0,5 para seguir encontrando el óptimo

### Ejemplo en un juego
* En muchos juegos de acción, los enemigos que rodean al jugador se turnan para atacar (tokens de ataque): el combate parece intenso pero el jugador puede reaccionar

### Contraejemplo
* Un francotirador enemigo que acierta siempre en el primer frame que ve al jugador: técnicamente perfecto, injusto para jugar. Mejor: un láser que avisa y un tiempo de apuntado

## Errores frecuentes
* IA "perfecta" que frustra
* Pathfinding recalculado cada frame para cada enemigo (recalcular cada cierto tiempo o cuando cambia el objetivo)
* Estados sin visualización de depuración (imposible saber por qué hace lo que hace)
* Enemigos que ven a través de las paredes
* Todos los enemigos atacando a la vez

## Actividades prácticas
* [Ejercicios de PR11](../ejercicios/consignas/pr11/README.md) · [Resoluciones](../ejercicios/resultados/pr11/README.md)

## Criterios de evaluación
* Técnica de decisión adecuada a la complejidad del comportamiento
* Pathfinding correcto y eficiente
* Percepción creíble y legible
* Herramientas de depuración visual

## Bibliografía y material complementario
* Libro: *AI for Games* — Ian Millington
* Libro: *Game AI Pro* (serie de libros con artículos de profesionales; [gratis en línea](http://www.gameaipro.com/))
* [Red Blob Games — A*](https://www.redblobgames.com/pathfinding/a-star/introduction.html)
* Reynolds, C. — *Steering Behaviors For Autonomous Characters* (1999)
* Orkin, J. — *Three States and a Plan: The AI of F.E.A.R.* (GDC 2006)
* [Unity — AI Navigation](https://docs.unity3d.com/Packages/com.unity.ai.navigation@latest)

## Autoevaluación
1. ¿Por qué un enemigo que nunca falla es un problema de diseño?
2. ¿Cuándo usarías un behaviour tree en lugar de una máquina de estados?
3. ¿Qué es la heurística de A* y qué condición debe cumplir para encontrar el camino óptimo?
4. ¿Cómo detectás si un enemigo puede ver al jugador?
5. ¿Para qué sirven los "tokens de ataque"?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Porque el objetivo de la IA de un juego es generar una experiencia divertida, no ganar: un enemigo perfecto es injusto y frustra. Se le agregan tiempos de reacción, avisos y errores.
2. Cuando el comportamiento tiene muchas condiciones con prioridades y secuencias reutilizables (por ejemplo, cubrirse, recargar, flanquear), donde una máquina de estados tendría demasiadas transiciones.
3. Es una estimación del costo que falta desde un nodo hasta la meta. Para encontrar el camino óptimo debe ser **admisible**: nunca sobreestimar el costo real.
4. Distancia (que esté dentro del rango), ángulo (producto punto contra el coseno de la mitad del cono) y línea de visión (un raycast sin obstáculos en el medio).
5. Para limitar cuántos enemigos atacan al mismo tiempo: los demás esperan o se reposicionan. El combate queda legible y justo aunque haya muchos enemigos.

</details>
