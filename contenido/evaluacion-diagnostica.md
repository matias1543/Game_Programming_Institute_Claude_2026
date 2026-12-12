# PR00 — Evaluación diagnóstica

> **Departamento:** Programación y Tecnología · **Responsable:** Dirección Académica · **Duración:** 1 clase (3 h) + parte C domiciliaria
>
> **Objetivo:** conocer el punto de partida real para definir la ruta de cada estudiante. No se aprueba ni se desaprueba, salvo la parte C, que funciona como **examen de suficiencia** opcional de PR01–PR04.

## Cómo se usa

* Respondé **sin buscar** información
* Si nunca programaste, hacé las partes A, B y D y salteá la C: tu ruta es el Nivel 1 completo
* Las [respuestas de referencia](../ejercicios/resultados/diagnostico/ej1/README.md) se miran **después**

## Parte A — Autoevaluación (0 a 4)

0 = nunca lo escuché · 1 = me suena · 2 = lo puedo explicar · 3 = lo usé alguna vez · 4 = lo uso con criterio

| Área | Tema | 0–4 |
|---|---|---|
| Programación | Variables, condicionales, ciclos, funciones | |
| Programación | Clases, objetos, herencia, interfaces | |
| Programación | Listas, diccionarios, colas, pilas | |
| Programación | Complejidad (O grande) | |
| Programación | C# en particular | |
| Herramientas | Git: commit, branch, merge, conflictos | |
| Herramientas | Depurador (breakpoints, inspeccionar variables) | |
| Matemática | Vectores: suma, magnitud, normalizar, producto punto | |
| Matemática | Trigonometría (seno, coseno, ángulos) | |
| Matemática | Matrices y rotaciones | |
| Motor | Unity: GameObjects, componentes, prefabs | |
| Motor | Update vs. FixedUpdate, Time.deltaTime | |
| Juegos | Game loop, física, colisiones | |
| Juegos | Máquinas de estado, eventos, object pooling | |
| Juegos | Pathfinding (A*), IA de enemigos | |
| Juegos | Shaders | |
| Juegos | Multijugador | |

## Parte B — Preguntas conceptuales (30 min)

1. ¿Qué es un **game loop**? ¿En qué se diferencia de cómo funciona una aplicación web o de escritorio?
2. Un objeto se mueve sumando 5 a su posición en cada frame. ¿Qué problema tiene? ¿Cómo se corrige?
3. ¿Qué es un **vector**? ¿Para qué sirve normalizarlo?
4. Tenés que guardar 10.000 enemigos y buscar uno por su ID muchas veces por segundo. ¿Qué estructura usarías y por qué?
5. ¿Qué diferencia hay entre una **herencia** profunda (Enemigo → EnemigoVolador → Murciélago) y **componer** comportamientos? ¿Cuál se usa más en motores como Unity?
6. ¿Por qué crear y destruir muchos objetos por segundo puede hacer que un juego se trabe?
7. En un multijugador, ¿por qué no se puede confiar en lo que dice el cliente?

## Parte C — Práctica / examen de suficiencia (domiciliaria, hasta 4 h)

Sin motor, en una aplicación de consola en **C#** (o en el lenguaje que domines, si todavía no sabés C#; en ese caso la suficiencia cubre PR01 y PR03, y C# se aprende en PR02):

1. **Modelo de datos:** un inventario con objetos (nombre, peso, cantidad, tipo). Operaciones: agregar (apilando si ya existe), quitar, listar por tipo y calcular el peso total. Rechazar si se supera un peso máximo
2. **Algoritmo:** en una grilla de 10×10 con paredes (leída de un texto), encontrar el camino más corto entre dos puntos con **BFS** e imprimirlo
3. **Juego mínimo:** un juego de "adiviná el número" o "piedra, papel o tijera" contra la computadora, con un loop de turnos, validación de entrada y puntaje
4. **Git:** subí todo a un repositorio con al menos 5 commits con mensajes claros

**Suficiencia:** nota ≥ 7 en la [rúbrica de código](evaluacion.md#rúbrica-de-código) → se pueden saltear las clases de PR01–PR04 (el proyecto de nivel 1 se entrega igual).

## Parte D — Lectura de código (15 min)

¿Qué hace este código? ¿Tiene algún problema?

```csharp
void Update()
{
    var enemigos = GameObject.FindGameObjectsWithTag("Enemigo");
    foreach (var e in enemigos)
    {
        if (Vector3.Distance(transform.position, e.transform.position) < 5)
            Destroy(e);
    }
}
```

## Interpretación

| Resultado | Ruta |
|---|---|
| Parte A ≤ 1 en programación | Nivel 1 completo, ejercicios extra de PR01, práctica diaria de 30 min |
| Parte C ≥ 7 | Suficiencia de PR01–PR04; empezar por PR05 (matemática) |
| Parte C entre 5 y 6 | Cursar PR01 rápido (solo ejercicios) y PR02–PR04 completas |
| Matemática ≤ 1 | PR05 completa con ejercicios extra; es la base de la física, la cámara, la IA y los shaders |
| Parte B1 respondida como una aplicación ("espera eventos del usuario") | Foco especial en PR06, clase 1 |

* Registrar el resultado en el [registro de progreso](../plantillas/registro-progreso.md)
