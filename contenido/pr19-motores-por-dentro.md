# PR19 — Cómo funciona un motor por dentro

> **Departamento:** Programación y Tecnología · **Profesor responsable:** Profesor de Programación Gráfica (con el Profesor de Optimización y Rendimiento) · **Clases:** 2 · **Correlativas:** PR13, PR15
>
> **Objetivos de aprendizaje**
> * Entender los subsistemas de un motor y cómo se coordinan
> * Comprender la orientación a datos y por qué importa la memoria
> * Construir un motor mínimo para entender lo que los motores comerciales resuelven
>
> **Conocimientos previos:** PR13, PR15

## Clase 1 — Subsistemas y datos

### Subsistemas de un motor
* **Plataforma**: ventana, input, archivos, tiempo
* **Game loop** con paso fijo para la simulación y renderizado variable
* **Renderizado**: API gráfica (Vulkan, DirectX, Metal, OpenGL), escena, materiales
* **Física**, **audio**, **animación**, **scripting**
* **Recursos** (*assets*): carga, caché, liberación
* **Editor**: herramientas para crear contenido
* **Serialización**: guardar y cargar escenas y prefabs

### El game loop completo
```
mientras corre:
    tiempo_actual = reloj()
    acumulador += tiempo_actual - tiempo_anterior
    procesar_input()
    mientras acumulador >= paso_fijo:
        simular(paso_fijo)          # física y lógica deterministas
        acumulador -= paso_fijo
    alfa = acumulador / paso_fijo
    dibujar(interpolar(estado_anterior, estado_actual, alfa))
```

### Orientación a datos
* La CPU es mucho más rápida que la memoria; leer datos **contiguos** es mucho más rápido que saltar por punteros (**caché**)
* **Array of Structs** vs. **Struct of Arrays**
* **ECS** (Entity Component System): entidades como IDs, componentes como datos puros en arreglos, sistemas que los procesan en bloque. Es lo que hace Unity Entities (PR15)

## Clase 2 — Un motor mínimo

* Construir un motor 2D mínimo con una biblioteca de bajo nivel:
  * **MonoGame** (C#) o **raylib** (C, con bindings para muchos lenguajes, incluido C#)
* Alcance del ejercicio: ventana, loop con paso fijo, input, dibujar sprites, colisión AABB, una escena con entidades
* El objetivo no es competir con Unity, sino **entender qué hace por nosotros** y valorar sus decisiones

## Ejemplos resueltos

### Ejemplo resuelto: el acumulador paso a paso
Paso fijo = 0,02 s; frames de 0,033 s (30 fps):
```
frame 1: acumulador 0,033 → 1 paso  → queda 0,013
frame 2: acumulador 0,046 → 2 pasos → queda 0,006
frame 3: acumulador 0,039 → 1 paso  → queda 0,019
```
La física avanza siempre de a 0,02 s; lo que sobra (`acumulador / paso`) se usa para interpolar el dibujo.

### Ejemplo en un juego
* Muchos juegos chicos y exitosos usaron motores propios o frameworks (MonoGame, raylib) porque necesitaban algo muy específico y su alcance era acotado

### Contraejemplo
* Empezar un motor propio para el primer juego "para aprender" y no terminar nunca el juego

## Errores frecuentes
* Querer hacer un motor propio para un juego comercial sin una razón fuerte
* Confundir "entender cómo funciona" con "tener que reimplementarlo"

## Actividades prácticas
* [Ejercicios de PR19](../ejercicios/consignas/pr19/README.md) · [Resoluciones](../ejercicios/resultados/pr19/README.md)

## Criterios de evaluación
* Comprensión de los subsistemas y del loop con paso fijo
* Motor mínimo funcionando con paso fijo e interpolación

## Bibliografía y material complementario
* Gregory, J. — *Game Engine Architecture*
* Nystrom, R. — *Game Programming Patterns* (*Game Loop*, *Data Locality*)
* Fiedler, G. — *Fix Your Timestep!*
* [MonoGame](https://monogame.net/) · [raylib](https://www.raylib.com/)
* Handmade Hero — Casey Muratori (serie de video que construye un juego y su motor desde cero)

## Autoevaluación
1. Nombrá 6 subsistemas de un motor.
2. ¿Para qué sirve el acumulador en el game loop?
3. ¿Por qué los datos contiguos son más rápidos?
4. ¿Qué es un ECS?
5. ¿Cuándo tiene sentido un motor propio?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Por ejemplo: render, física, audio, input, animación, recursos (carga de assets), escenas/entidades, scripting, red, UI y herramientas de editor.
2. Para acumular el tiempo real transcurrido y ejecutar tantos pasos fijos de simulación como correspondan; el resto se usa para interpolar el dibujo.
3. Porque la CPU trae la memoria en bloques (líneas de caché): si los datos que se usan juntos están uno al lado del otro, una sola lectura trae varios, y se evitan esperas a la memoria.
4. Entity Component System: las **entidades** son solo identificadores, los **componentes** son datos puros y los **sistemas** procesan todas las entidades que tienen ciertos componentes, con los datos guardados de forma contigua.
5. Cuando el juego necesita algo que los motores existentes resuelven mal, cuando el alcance es chico y conocido, o cuando el objetivo es aprender; no cuando el objetivo es terminar un juego rápido.

</details>
