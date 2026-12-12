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
